"""Play a music-synced laser show: the Mac plays the song and the laser follows it on one clock.

  .venv/bin/python -u -m tools.music                                    # dry run: the cue timeline (Delilah)
  .venv/bin/python -u -m tools.music --song run                         # another song (see shows/songs.py)
  .venv/bin/python -u -m tools.music --simulate                         # play the song, fake laser
  .venv/bin/python -u -m tools.music --send --address <id>              # the real thing
  .venv/bin/python -u -m tools.music --send --address <id> --audio-delay 0.2   # Bluetooth speaker lag

The song (music/<song>.mp3) is yours and stays out of git. It starts --lead seconds after launch; the laser
connects before that. Each cue is sent early enough to land on its beat (see lightelf/show.py). If the music
comes out of a speaker that lags (Bluetooth speakers: ~0.1-0.3 s), pass --audio-delay so the song is started
that much earlier and the beams still hit with what you hear.
"""

from __future__ import annotations

import argparse
import asyncio
import time
from pathlib import Path

from lightelf import overhead, show
from shows import songs
from tools.countdown import perform

ROOT = Path(__file__).resolve().parent.parent
PLAYER_STARTUP = 0.05   # afplay's own start-up before sound comes out (approximate)


async def play_song(song: Path, clock: show.ShowClock, audio_delay: float) -> None:
    await clock.sleep_until(-audio_delay - PLAYER_STARTUP)
    proc = await asyncio.create_subprocess_exec("afplay", str(song))
    print(f"{show.when(clock.now())}  song started", flush=True)
    try:
        await proc.wait()
    finally:
        if proc.returncode is None:
            proc.kill()


async def run(cues, song: Path, clock, address, connect_lead: float, audio_delay: float) -> None:
    await asyncio.gather(play_song(song, clock, audio_delay), perform(cues, clock, address, connect_lead))


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--song", default="delilah", choices=sorted(songs.SONGS), help="which music show (default: delilah)")
    p.add_argument("--simulate", action="store_true", help="play the song against a fake laser (no Bluetooth)")
    p.add_argument("--send", action="store_true", help="really connect and perform")
    p.add_argument("--address", help="laser address from tools.probe (needed with --send)")
    p.add_argument("--lead", type=float, default=20.0, help="seconds from launch to the song's first note")
    p.add_argument("--connect-lead", type=float, default=12.0, help="connect this long before the song")
    p.add_argument("--audio-delay", type=float, default=0.0, help="speaker lag in seconds (start the song earlier)")
    args = p.parse_args()

    piece = songs.load(args.song)
    cues = overhead.enrich(piece.cues(), piece.BPM)          # above the room's cut-off, if it has one
    song = songs.find_audio(piece.AUDIO)
    print(f"{piece.TITLE} by {piece.ARTIST}: {len(cues)} cues, {piece.BPM:.1f} BPM\n")
    for cue in cues:
        print(f"  {cue.at:7.2f}s  {piece.where(cue.at)}  {cue.label}")
    if not (args.send or args.simulate):
        print("\nDry run only. Add --simulate (fake laser) or --send --address <id> to perform.")
        return
    if args.send and not args.address:
        p.error("--send needs --address")
    if not song.is_file():
        raise SystemExit(f"Put the song at {song} first (it is not in the repo).")
    if args.lead <= args.connect_lead:
        p.error("--lead must be longer than --connect-lead")
    clock = show.ShowClock(time.time() + args.lead)
    print(f"\nThe song starts in {args.lead:g} s.")
    try:
        asyncio.run(run(cues, song, clock, args.address if args.send else None, args.connect_lead, args.audio_delay))
    except KeyboardInterrupt:
        print("\nStopped. The current look stays on the projector.")
        return
    print("Show complete.")


if __name__ == "__main__":
    main()
