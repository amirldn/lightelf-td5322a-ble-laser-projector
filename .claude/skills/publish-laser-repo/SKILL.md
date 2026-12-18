---
name: publish-laser-repo
description: Commit and publish work from this Light Elf laser repo to its public GitHub repository and Pages gallery without leaking anything private - the README, docs, skills, preview clips and videos. Use whenever the user asks to commit, push, update the README or gallery, add screenshots, webcam footage or preview videos to GitHub, credit artists, rename the repo, or "publish everything we've built"; and before any commit that touches shows, previews or docs.
---

# Publishing this repo safely

The repo is public, but the project around it is someone's private party. Publishing is easy to get wrong in one
direction only: once a logo, a name or a lyric is pushed, history keeps it (rewriting needs a force-push, which
needs the user's explicit OK). So check before committing, every time.

## Never public

- The user's logos, the party name, flat layout/locations, chip or guest details: these live in
  `shows/settings_local.py` and `logos/` (gitignored). Public code falls back to generic text and a placeholder knot.
- The projector's Bluetooth address, probe dumps, logs, webcam captures (`captures/`), personal paths and emails.
- The vendor APK and anything extracted from it, including `lightelf/data/program_graphics.json` and `picker/`.
- Third-party brand artwork (e.g. Claude/Anthropic logos from a press kit): use it privately, never commit it.
- Songs (`music/`) and lyrics. The user may say "it's fine, we credit them", but publishing full lyrics or audio
  republishes copyrighted work to everyone; keep them private and credit the artists in the README and in the
  show's outro instead. Choreography and code are ours to publish.

## Before every commit

1. `git status --short` and read the diff summary. Don't commit unrelated work-in-progress by accident.
2. Grep what's staged for private strings: the Bluetooth address, the party name, personal paths
   (`/Users/`, `GoogleDrive`), email addresses, lyric phrases, room names. Zero hits, or stop.
3. Run the tests: `.venv/bin/python -m unittest discover -s tests -t .`.
4. Commit with the attribution line the session asks for; the author is the user's GitHub noreply address
   (set per repo, never globally). Push normally; never force-push without an explicit yes.

## Public preview media

- **Render public videos from a clean checkout** so private files can't leak in by accident:
  `git worktree add --detach <scratch>/public HEAD`, symlink in only what rendering needs and that never gets
  committed (the Program graphics table), render there (`tools.render_video ... --haze`, silent: no song), copy the
  MP4 to `docs/media/`, then `git worktree remove` it.
- **README clips are animated WebP**: GitHub plays them inline like GIFs but much smaller, while it won't play an
  MP4 stored in the repo. ffmpeg here can't encode WebP, so extract PNG frames with ffmpeg (crop to the laser
  area, ~12 fps, ~336-480 px wide) and save them with Pillow (`save_all=True, duration=..., loop=0, quality≈55`).
- Sample a contact sheet of every clip before committing: cuts have opened on a private logo and on blank frames.
- **Full videos go on the Pages gallery** (`docs/index.html`, `<video>` tags, served from `docs/`), linked from the
  README and labelled as simulations, not footage.
- Webcam clips are fine to publish only after cropping to the wall and checking no private content is on it.

## README

- Keep it a numbered, beginner-friendly path: what you need, install, find the projector, first drawing, built-in
  effects, run a show, troubleshooting.
- Credit upstream work (aderusha/lightelf_laser, MIT) and, for music shows, the song, artists and writers, with a
  note that the song and lyrics aren't included and a request to support the artists.
- Search-friendly naming lives in the repo name, description and topics (projector model, chipset, "BLE laser").
