"""The phone console: see what's on the wall, check the music sync, steer the set list, ask Claude for changes.

It runs inside `tools.night` (the only process that may hold the laser's Bluetooth link), on a thread:

  .venv/bin/python -u -m tools.night --send --address <id> --spotify --console      # port 8027
  .venv/bin/python -u -m tools.night --simulate --speed 1 --play run --at 21:00 --console   # try it on a fake laser

The night prints the console's address with a key on it (http://<this-mac>.local:8027/?k=...). Open it once in Safari
on the phone: the key is kept in a cookie, so afterwards the bare address works (Share > Add to Home Screen gives it
its own icon). Anyone on the Wi-Fi without the key gets nothing. The key lives in logs/console-token (delete it for a
new one).

Every button sends an operator line to the night (the same keys the terminal takes), so a phone can never break the
rule that nothing cuts into a hard cue or the countdown's lock window.

The Claude box runs `claude -p` in this repo. Claude can change the wall at once (through `tools.console send`) and
edit code; code changes reach the wall when "Apply changes" is tapped: the shows are rebuilt in a separate process
first, and only if they still build does the night restart itself in place (same process, same Bluetooth permission,
same midnight, operator settings kept). Refused near and inside the countdown.

Command line, for Claude and for scripts on this Mac (reads the key from logs/):
  .venv/bin/python -m tools.console status          # what's playing now, as JSON
  .venv/bin/python -m tools.console send "e 4"      # an operator line
  .venv/bin/python -m tools.console scenes          # scene names for "s NAME"
  .venv/bin/python -m tools.console check           # do the plan and the song shows still build? (exit 1 if not)
"""

from __future__ import annotations

import argparse
import asyncio
import concurrent.futures
import hmac
import io
import json
import os
import secrets
import shutil
import signal
import socket
import subprocess
import sys
import threading
import time
from http import cookies
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

ROOT = Path(__file__).resolve().parent.parent
LOG_DIR = ROOT / "logs"
TOKEN_FILE = LOG_DIR / "console-token"
INFO_FILE = LOG_DIR / "console.json"
PAGE = Path(__file__).with_name("console.html")
DEFAULT_PORT = 8027
COOKIE = "laser_k"
SETTING_KEYS = ("e", "f", "sig", "music", "lat")   # remembered across an Apply-changes restart
APPLY_CLEAR = 300.0      # no restart this close to the countdown's lock window (seconds)
PREVIEW_SIZE = 480

# Writes only where a show lives: song shows, the set list, the library and their tests. Run in "default" permission
# mode, so in -p anything not allowed here is refused (acceptEdits would let Edit/Write reach every file in the repo).
# What stays possible by design: shows/ code runs in the night process and tests run Python, so whoever holds the
# console key can change what the laser does; that is what the console is for.
WRITABLE = ("shows/**", "tests/**")
CLAUDE_TOOLS = [
    "Read", "Grep", "Glob",
    *[f"{tool}({path})" for tool in ("Edit", "Write", "MultiEdit") for path in WRITABLE],
    "Bash(.venv/bin/python -m unittest:*)",
    "Bash(.venv/bin/python -m tools.console:*)",
    "Bash(git status:*)", "Bash(git diff:*)", "Bash(git log:*)",
]
# Never editable from the phone: the console itself (its key check, these permissions) and Claude Code's settings,
# so a prompt can't widen what the next prompt, or Apply changes, may do.
CLAUDE_DENIED = [f"{tool}({path})" for tool in ("Edit", "Write")
                 for path in ("tools/console.py", "tools/console.html", ".claude/**", "logs/**")]
CLAUDE_CONTEXT = """\
You are being driven from the laser console web page on the host's phone, live at their party. Keep every reply to a
few short sentences in plain words: they're read on a phone in a dark room.

The night runner (tools.night) is running in another process and owns the laser's Bluetooth link. Never run anything
that connects to the laser (anything with --send or --address: tools.program, tools.effects, tools.draw, tools.logo,
tools.music...): a second connection would knock the show off the projector.

To change what's on the wall right now, send operator lines to the running night:
  .venv/bin/python -m tools.console send "LINE"
Lines: n next look · h hold/unhold · b go big · m TEXT put a message on the wall · p pause (dark) · r resume ·
e 1-5|auto energy · f haze|shapes|logo|auto focus · s SCENE play a scene now (names: tools.console scenes) ·
sig on|off signage · music on|off follow Spotify · lat SECONDS audio latency. Never send "!" (panic): it's the
host's alone. What's playing now: .venv/bin/python -m tools.console status

Code changes (new looks, a fix to a song show, the set list in shows/night.py) don't reach the wall until the host
taps "Apply changes" on the console, which checks the shows still build and restarts the night in a few seconds. So
after editing, run the tests for what you touched (.venv/bin/python -m unittest tests.test_X), then tell the host to
tap Apply changes. Don't commit. You can only edit files under shows/ and tests/: if a change needs another file,
say so and leave it for the host to do at the Mac.
"""


# --- the key -------------------------------------------------------------------------------

def load_token() -> str:
    try:
        token = TOKEN_FILE.read_text().strip()
        if len(token) >= 20:          # (older, shorter keys are replaced)
            return token
    except OSError:
        pass
    LOG_DIR.mkdir(exist_ok=True)
    token = secrets.token_urlsafe(16)      # 128 bits
    TOKEN_FILE.write_text(token + "\n")
    TOKEN_FILE.chmod(0o600)
    return token


def lan_names() -> list[str]:
    """How the phone can reach this Mac: its Bonjour name, then its Wi-Fi address."""
    names = []
    try:
        local = subprocess.run(["scutil", "--get", "LocalHostName"], capture_output=True, text=True,
                               timeout=3).stdout.strip()
        if local:
            names.append(f"{local}.local")
    except (OSError, subprocess.SubprocessError):
        pass
    for iface in ("en0", "en1"):
        try:
            ip = subprocess.run(["ipconfig", "getifaddr", iface], capture_output=True, text=True,
                                timeout=3).stdout.strip()
        except (OSError, subprocess.SubprocessError):
            continue
        if ip:
            names.append(ip)
            break
    return names or [socket.gethostname()]


# --- previews --------------------------------------------------------------------------------

def render_preview(cue) -> tuple[bytes, str | None]:
    """The cue as a PNG, and the colour its beams are mostly drawn in ("#rrggbb"; None for darkness)."""
    from lightelf import sheet

    img = sheet.tile_for(cue, PREVIEW_SIZE, captions=False).convert("RGB")
    buf = io.BytesIO()
    img.save(buf, "PNG")
    return buf.getvalue(), beam_colour(img)


def beam_colour(img) -> str | None:
    """Mean colour of the lit pixels at full size (beams are thin: shrinking first would average them away)."""
    import numpy as np

    px = np.asarray(img, dtype=np.float32).reshape(-1, 3)
    lit = px[px.max(axis=1) > 110]
    if len(lit) < 20:
        return None
    mean = lit.mean(axis=0)
    r, g, b = (int(c) for c in mean / mean.max() * 255)
    return f"#{r:02x}{g:02x}{b:02x}"


# --- Claude ------------------------------------------------------------------------------------

SIGN_IN = "Claude Code isn't signed in on this Mac. Run `claude auth login` once in a Terminal, then try again."


def claude_env() -> dict:
    """This process's environment minus a parent Claude Code session's own variables. Started from a terminal inside
    the Claude app, those would hand `claude -p` the app's session (whose sign-in runs out) instead of the CLI's
    own login."""
    keep = {"CLAUDE_CODE_OAUTH_TOKEN", "CLAUDE_CONFIG_DIR"}
    inside = "CLAUDECODE" in os.environ
    return {k: v for k, v in os.environ.items()
            if k in keep or not (k.startswith(("CLAUDE_", "CLAUDECODE")) or (inside and k == "ANTHROPIC_BASE_URL"))}


def claude_signed_in(binary: str) -> bool | None:
    """True / False from `claude auth status`; None if that couldn't be asked."""
    if os.environ.get("CLAUDE_CODE_OAUTH_TOKEN") or os.environ.get("ANTHROPIC_API_KEY"):
        return True
    try:
        done = subprocess.run([binary, "auth", "status"], env=claude_env(), capture_output=True, text=True, timeout=20)
        return bool(json.loads(done.stdout).get("loggedIn"))
    except (OSError, ValueError, subprocess.SubprocessError):
        return None

class ClaudeChat:
    """One conversation with Claude Code, run headless in this repo; each prompt continues it until "New chat"."""

    def __init__(self, log) -> None:
        self.log = log
        self.events: list[dict] = []
        self.proc: subprocess.Popen | None = None
        self.session: str | None = None
        self.lock = threading.Lock()
        self.binary = os.environ.get("CLAUDE_BIN") or shutil.which("claude") or str(Path.home() / ".local/bin/claude")

    @property
    def running(self) -> bool:
        return self.proc is not None and self.proc.poll() is None

    def _add(self, kind: str, text: str) -> None:
        with self.lock:
            self.events.append({"kind": kind, "text": text, "at": time.time()})

    def ask(self, prompt: str, fresh: bool = False) -> None:
        prompt = prompt.strip()
        if self.running:
            raise ValueError("Claude is still working on the last request. Wait, or tap Stop.")
        if fresh:
            with self.lock:
                self.session, self.events = None, []
        if not prompt:
            if fresh:
                return            # just a new chat
            raise ValueError("Type what you want Claude to do.")
        if not Path(self.binary).exists():
            raise ValueError(f"Claude Code isn't installed where the console looked ({self.binary}).")
        cmd = [self.binary, "-p", "--output-format", "stream-json", "--verbose", "--permission-mode", "default",
               "--append-system-prompt", CLAUDE_CONTEXT, "--disallowedTools", *CLAUDE_DENIED,
               "--allowedTools", *CLAUDE_TOOLS]
        if self.session:
            cmd += ["--resume", self.session]
        if os.environ.get("LASER_CONSOLE_MODEL"):
            cmd += ["--model", os.environ["LASER_CONSOLE_MODEL"]]
        self._add("you", prompt)
        LOG_DIR.mkdir(exist_ok=True)
        stderr = (LOG_DIR / "console-claude.log").open("a")
        self.proc = subprocess.Popen(cmd, cwd=ROOT, env=claude_env(), stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                     stderr=stderr, text=True, start_new_session=True)
        self.proc.stdin.write(prompt)
        self.proc.stdin.close()
        self.log(f"console  Claude asked: {prompt[:80]}")
        threading.Thread(target=self._read, args=(self.proc,), daemon=True).start()

    def _read(self, proc: subprocess.Popen) -> None:
        finished = False
        for raw in proc.stdout:
            try:
                msg = json.loads(raw)
            except json.JSONDecodeError:
                continue
            kind = msg.get("type")
            if kind == "system" and msg.get("subtype") == "init":
                self.session = msg.get("session_id") or self.session
            elif kind == "assistant":
                for block in msg.get("message", {}).get("content", []):
                    if block.get("type") == "text" and block.get("text", "").strip():
                        text = block["text"].strip()
                        self._add("error" if "Failed to authenticate" in text else "claude",
                                  SIGN_IN if "Failed to authenticate" in text else text)
                    elif block.get("type") == "tool_use":
                        self._add("tool", describe_tool(block.get("name", "?"), block.get("input") or {}))
            elif kind == "result":
                finished = True
                self.session = msg.get("session_id") or self.session
                for denied in msg.get("permission_denials") or []:
                    self._add("error", "Not allowed from the console: "
                              + describe_tool(denied.get("tool_name", "?"), denied.get("tool_input") or {}))
                seconds = (msg.get("duration_ms") or 0) / 1000
                if msg.get("is_error"):
                    if "Failed to authenticate" not in str(msg.get("result", "")):
                        self._add("error", "Claude stopped with an error: "
                                  + str(msg.get("result") or msg.get("subtype") or "see logs/console-claude.log")[:200])
                else:
                    self._add("done", f"Finished in {seconds:.0f} s.")
        proc.wait()
        if not finished:
            self._add("error", "Claude stopped before finishing (see logs/console-claude.log).")

    def stop(self) -> None:
        if self.running:
            try:
                os.killpg(self.proc.pid, signal.SIGTERM)
            except OSError:
                pass
            self._add("error", "Stopped.")

    def since(self, n: int) -> dict:
        with self.lock:
            return {"running": self.running, "events": self.events[n:], "count": len(self.events),
                    "conversation": self.session is not None}


def describe_tool(name: str, data: dict) -> str:
    target = data.get("file_path") or data.get("command") or data.get("pattern") or data.get("path") or ""
    target = str(target).replace(str(ROOT) + "/", "")
    verbs = {"Read": "Reading", "Edit": "Editing", "MultiEdit": "Editing", "Write": "Writing", "Grep": "Searching for",
             "Glob": "Looking for", "Bash": "Running"}
    return f"{verbs.get(name, name)} {target}".strip()[:160]


# --- the server ----------------------------------------------------------------------------------

class Console:
    """The phone console for a running LiveRunner. restart: coroutine function(settings) that restarts the night in
    place (tools.night supplies it); plan: the plan module's name, for the pre-restart check."""

    def __init__(self, runner, loop: asyncio.AbstractEventLoop, *, port: int = DEFAULT_PORT, log=print,
                 restart=None, plan: str = "shows.night", settings: dict | None = None) -> None:
        self.runner = runner
        self.loop = loop
        self.port = port
        self.log = log
        self.restart = restart
        self.plan = plan
        self.token = load_token()
        self.settings: dict[str, str] = dict(settings or {})
        self.claude = ClaudeChat(log)
        self.apply_state: dict = {"stage": "idle"}
        self._preview: tuple[int, bytes, str | None] = (-1, b"", None)
        self._preview_lock = threading.Lock()
        self.server: ThreadingHTTPServer | None = None

    # -- life ---------------------------------------------------------------------------------

    def start(self) -> bool:
        try:
            self.server = ThreadingHTTPServer(("0.0.0.0", self.port), self._handler())
        except OSError as error:
            self.log(f"WARNING: the phone console could not start on port {self.port} ({error}); the night runs on")
            return False
        self.server.daemon_threads = True
        self.port = self.server.server_address[1]       # port 0 (tests): the one the system picked
        threading.Thread(target=self.server.serve_forever, name="console", daemon=True).start()
        INFO_FILE.parent.mkdir(exist_ok=True)
        INFO_FILE.write_text(json.dumps({"port": self.port, "pid": os.getpid()}))
        urls = [f"http://{name}:{self.port}/?k={self.token}" for name in lan_names()]
        self.log("console  on your phone (same Wi-Fi), open once: " + "  or  ".join(urls))
        threading.Thread(target=self._check_claude, daemon=True).start()
        return True

    def _check_claude(self) -> None:
        if not Path(self.claude.binary).exists():
            self.log("console  NOTE: Claude Code isn't installed, so the console's Claude box won't work")
        elif claude_signed_in(self.claude.binary) is False:
            self.log("console  NOTE: " + SIGN_IN)

    # -- talking to the night (always on its event loop) ------------------------------------------

    def _on_loop(self, fn, timeout: float = 3.0):
        async def call():
            return fn()
        return asyncio.run_coroutine_threadsafe(call(), self.loop).result(timeout)

    def status(self) -> dict:
        def snap():
            st = self.runner.status()
            st["log"] = list(self.runner.log_lines)[-60:]
            return st, (self.runner.timeline[-1].cue if self.runner.timeline else None)
        st, cue = self._on_loop(snap)
        st["beam"] = self.preview(st["now"]["n"], cue)[1] if cue is not None else None
        st["claude"] = {"running": self.claude.running, "count": len(self.claude.events)}
        st["apply"] = self.apply_state
        st["server_time"] = time.time()
        return st

    def preview(self, n: int, cue) -> tuple[bytes, str | None]:
        with self._preview_lock:
            if self._preview[0] != n:
                png, colour = render_preview(cue)
                self._preview = (n, png, colour)
            return self._preview[1], self._preview[2]

    def command(self, line: str) -> list[str]:
        """Send an operator line; returns what the night said back (e.g. why it refused)."""
        line = " ".join(line.split())
        if not line:
            raise ValueError("empty command")
        reply: concurrent.futures.Future = concurrent.futures.Future()
        self.loop.call_soon_threadsafe(self.runner.submit, (line, reply))
        try:
            answer = reply.result(timeout=8)
        except concurrent.futures.TimeoutError:
            answer = ["queued: the night is busy sending a look"]
        key = line.split(" ", 1)[0].lower()
        if key in SETTING_KEYS and not any(a.startswith(("refused", "unknown")) for a in answer):
            self.settings[key] = line
        return answer

    def scenes(self) -> list[dict]:
        menu = getattr(self.runner.plan, "scene_menu", None)
        return self._on_loop(menu) if menu else []

    # -- apply changes ------------------------------------------------------------------------------

    def apply(self) -> None:
        if self.restart is None:
            raise ValueError("This night can't restart itself.")
        if self.apply_state["stage"] in ("checking", "restarting"):
            raise ValueError("Already applying changes.")
        if self.claude.running:
            raise ValueError("Claude is still working. Wait for it to finish first.")
        self._refuse_now(self._on_loop(self.runner.status))
        self.apply_state = {"stage": "checking"}
        threading.Thread(target=self._apply, daemon=True).start()

    @staticmethod
    def _refuse_now(st: dict) -> None:
        """Raise ValueError if the night is in no state to restart now."""
        if st.get("panicked") or st.get("held"):
            raise ValueError("Not while the laser is panicked, paused or held: press Resume first.")
        if (st.get("govee") or {}).get("busy"):
            raise ValueError("Not while the Govee lights are switching: wait for them to finish.")
        if st["lock"] or (st.get("next_lock") is not None and st["next_lock"] - st["t"] < APPLY_CLEAR):
            raise ValueError("Not now: the countdown is too close. Changes can be applied after it.")

    def _apply(self) -> None:
        cmd = [sys.executable, "-m", "tools.console", "check", "--plan", self.plan]
        music = self.runner.music
        library = getattr(getattr(music, "find_show", None), "__self__", None)
        if library is not None:
            cmd += ["--songs", ",".join(sorted(library.shows))]
        self.log("console  Apply changes: checking that the shows still build")
        try:
            done = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=180)
        except subprocess.TimeoutExpired:
            self.apply_state = {"stage": "failed", "detail": "The check took over 3 minutes, so nothing changed."}
            return
        if done.returncode != 0:
            detail = (done.stdout + done.stderr).strip().splitlines()[-12:]
            self.apply_state = {"stage": "failed", "detail": "\n".join(detail)}
            self.log("console  Apply changes REFUSED: the shows don't build. The night carries on unchanged.")
            return
        try:     # the check took a while: is it still a good moment?
            self._refuse_now(self._on_loop(self.runner.status))
        except ValueError as why:
            self.apply_state = {"stage": "failed", "detail": f"The checks passed, but: {why}"}
            self.log(f"console  Apply changes held back: {why}")
            return
        self.apply_state = {"stage": "restarting"}
        self.log("console  checks passed: restarting the night with the changes")
        done = asyncio.run_coroutine_threadsafe(self.restart(dict(self.settings)), self.loop)
        done.add_done_callback(self._restart_failed)

    def _restart_failed(self, done) -> None:
        """Only reached if the restart didn't happen (a restart replaces this process): say so, and let Apply run again."""
        error = done.exception() if not done.cancelled() else None
        self.apply_state = {"stage": "failed", "detail": f"The restart failed, so the night carries on unchanged: {error!r}"}
        self.log(f"console  restart failed: {error!r}")

    # -- HTTP ----------------------------------------------------------------------------------------

    def _handler(self):
        console = self

        class Handler(BaseHTTPRequestHandler):
            server_version = "LaserConsole"

            def log_message(self, *args):  # the night's terminal is for the night
                pass

            def _authed(self) -> bool:
                jar = cookies.SimpleCookie(self.headers.get("Cookie", ""))
                given = jar[COOKIE].value if COOKIE in jar else self.headers.get("X-Laser-Key", "")
                return hmac.compare_digest(given.encode(), console.token.encode())

            def _send(self, code: int, body: bytes, ctype: str, extra: dict | None = None) -> None:
                self.send_response(code)
                self.send_header("Content-Type", ctype)
                self.send_header("Content-Length", str(len(body)))
                self.send_header("Cache-Control", "no-store")
                for k, v in (extra or {}).items():
                    self.send_header(k, v)
                self.end_headers()
                self.wfile.write(body)

            def _json(self, data, code: int = 200) -> None:
                self._send(code, json.dumps(data).encode(), "application/json")

            def _body(self) -> dict:
                length = int(self.headers.get("Content-Length") or 0)
                return json.loads(self.rfile.read(length) or b"{}") if 0 < length < 100_000 else {}

            def do_GET(self):
                url = urlparse(self.path)
                key = parse_qs(url.query).get("k", [""])[0]
                if key and hmac.compare_digest(key.encode(), console.token.encode()):
                    self._send(303, b"", "text/plain", {
                        "Location": "/",
                        "Set-Cookie": f"{COOKIE}={key}; Max-Age=2592000; Path=/; HttpOnly; SameSite=Strict"})
                    return
                if not self._authed():
                    self._send(403, b"This console needs its key: open the address the night printed, with ?k=...",
                               "text/plain; charset=utf-8")
                    return
                try:
                    if url.path == "/":
                        self._send(200, PAGE.read_bytes(), "text/html; charset=utf-8")
                    elif url.path == "/api/status":
                        self._json(console.status())
                    elif url.path == "/api/preview.png":
                        st_cue = console._on_loop(lambda: (len(console.runner.timeline),
                                                           console.runner.timeline[-1].cue
                                                           if console.runner.timeline else None))
                        if st_cue[1] is None:
                            self._send(204, b"", "image/png")
                        else:
                            self._send(200, console.preview(*st_cue)[0], "image/png")
                    elif url.path == "/api/scenes":
                        self._json(console.scenes())
                    elif url.path == "/api/claude":
                        since = int(parse_qs(url.query).get("since", ["0"])[0])
                        self._json(console.claude.since(since))
                    else:
                        self._send(404, b"not found", "text/plain")
                except Exception as error:  # never let a page request hurt the night
                    self._json({"error": f"{type(error).__name__}: {error}"}, 500)

            def do_POST(self):
                if not self._authed():
                    self._json({"error": "no key"}, 403)
                    return
                path = urlparse(self.path).path
                try:
                    body = self._body()
                    if path == "/api/command":
                        self._json({"reply": console.command(str(body.get("line", "")))})
                    elif path == "/api/claude":
                        console.claude.ask(str(body.get("prompt", "")), fresh=bool(body.get("fresh")))
                        self._json({"ok": True})
                    elif path == "/api/claude/stop":
                        console.claude.stop()
                        self._json({"ok": True})
                    elif path == "/api/apply":
                        console.apply()
                        self._json({"ok": True})
                    else:
                        self._json({"error": "not found"}, 404)
                except ValueError as error:
                    self._json({"error": str(error)}, 400)
                except Exception as error:
                    self._json({"error": f"{type(error).__name__}: {error}"}, 500)

        return Handler


# --- command line --------------------------------------------------------------------------------

def _call(method: str, path: str, body: dict | None = None):
    import urllib.request

    try:
        port = json.loads(INFO_FILE.read_text())["port"]
    except (OSError, ValueError, KeyError):
        raise SystemExit("No console is running (start the night with --console).")
    request = urllib.request.Request(f"http://127.0.0.1:{port}{path}", method=method,
                                     data=None if body is None else json.dumps(body).encode(),
                                     headers={"X-Laser-Key": load_token(), "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            return json.loads(response.read())
    except OSError as error:
        raise SystemExit(f"The console didn't answer on port {port}: {error}")


def check(plan_module: str, songs: list[str]) -> int:
    """Build what the restarted night will build, in this (separate) process: every file compiles, every module the
    night imports loads, the plan, its hard cues and lock windows, an hour of set list in every phase, and every
    song show (songs: the ones playing tonight, which must still build). 0 = all good."""
    import compileall
    import importlib
    import io
    from contextlib import redirect_stdout

    problems = []
    with redirect_stdout(io.StringIO()) as noise:
        compiled = all(compileall.compile_dir(str(ROOT / folder), quiet=1) for folder in ("lightelf", "tools", "shows"))
    if not compiled:
        print(noise.getvalue().strip()[-2000:])
        problems.append("some files don't compile (above)")
    for name in ("tools.night", "tools.countdown", "lightelf.live", "lightelf.music", "lightelf.spotify",
                 "lightelf.govee", "lightelf.client", "shows.songs"):
        try:
            importlib.import_module(name)
        except Exception as error:
            problems.append(f"{name} does not load: {error!r}")
    if problems:
        for p in problems:
            print("PROBLEM: " + p)
        return 1
    from lightelf import live, show

    module = importlib.import_module(plan_module)
    plan_class = getattr(module, "NightPlan", None) or getattr(module, "StubPlan")
    plan = plan_class()
    show.build(plan.hard_cues(), assume_builtin_before=True)
    plan.lock_windows()
    for phase in getattr(module, "PHASES", []):
        t = phase.start
        while t < min(phase.end, phase.start + 3600):
            cue = plan.next_soft(t, live.SoftContext(3600, 0, []))
            if cue is not None:
                show.encode(cue)
            t += (cue.hold if cue and cue.hold else 20)
    print(f"plan {plan_module}: builds, and plays an hour of every phase")
    from shows import songs as song_shows

    built = song_shows.Library(log=lambda m: problems.append(m) if "does not build" in m else None)
    missing = sorted(set(songs) - set(built.shows))
    if missing:
        problems.append(f"these song shows no longer build: {', '.join(missing)}")
    print(f"songs: {len(built.shows)} build")
    for p in problems:
        print("PROBLEM: " + p)
    return 1 if problems else 0


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status", help="what's playing now")
    send = sub.add_parser("send", help="send an operator line to the night")
    send.add_argument("line", nargs="+")
    sub.add_parser("scenes", help="scene names for 's NAME'")
    c = sub.add_parser("check", help="do the plan and song shows still build?")
    c.add_argument("--plan", default="shows.night")
    c.add_argument("--songs", default="", help="comma-separated song shows that must build")
    args = p.parse_args()
    if args.cmd == "status":
        st = _call("GET", "/api/status")
        st.pop("log", None)
        print(json.dumps(st, indent=1))
    elif args.cmd == "send":
        line = " ".join(args.line)
        if line.strip().startswith("!"):
            raise SystemExit("Panic is the host's alone: use the console or the terminal.")
        print("\n".join(_call("POST", "/api/command", {"line": line}).get("reply") or ["ok"]))
    elif args.cmd == "scenes":
        for s in _call("GET", "/api/scenes"):
            print(f"{s['name']:28} {s['kind']:9} energy {s['energy']}" + ("  (after midnight)" if s["after_midnight"] else ""))
    else:
        raise SystemExit(check(args.plan, [s for s in args.songs.split(",") if s]))


if __name__ == "__main__":
    main()
