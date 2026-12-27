# Valai World — YouTube Zero-Repetition & Zero-Copyright-Strike Playbook

This playbook is enforced across all 9 skills and automated by `bin/valai-audit`, `bin/valai-meme`, `bin/valai-brand`, and `bin/valai-download`.

---

## Part 1: Defeating YouTube's "Repetitious / Reused Content" Demonetization

YouTube's monetization review team (and automated classifiers) reject channels for **Inauthentic / Repetitious / Reused Content** when uploads look mass-produced, templated, or derivative. Valai World stays 100% monetization-safe by enforcing six structural pillars:

| Pillar | What Triggers Demonetization (FORBIDDEN) | What Valai World Enforces (MANDATORY) |
| :--- | :--- | :--- |
| **1. Script & Commentary** | Reading Wikipedia verbatim, AI boilerplate ("In today's video we will see..."), recycled templates across episodes | Original conversational Tamil script written for spoken delivery; unique hook per episode; opinion, local Tamil analogy, or verified fact-driven insight |
| **2. Visual Originality** | Static image slideshows, identical animated background loop reused in every Short, stock-only montages | Active visual change every **1.5–3.0s**; layered motion, custom 3D/cutaway diagrams, kinetic Tamil typography, varied visual style per topic |
| **3. Source Ownership** | Scraping and re-uploading third-party podcasts/interviews/reels with only captions added | Only clip **Valai World's own long-form videos** OR wrap strictly `< 8s` transformative clips inside **≥ 70% original Valai World Tamil commentary & motion** |
| **4. Voice & Audio Craft** | Flat unedited monotone TTS with zero pauses, zero EQ, identical background beat on every video | Broadcast-EQ'd Tamil narration (`valai-tts`: 80 Hz HPF, warm presence, gentle compression, varied pacing & pauses) + scene-synced procedural Foley SFX + varied royalty-free beds |
| **5. Cross-Episode Uniqueness** | Same hook phrasing, same meme clip repeated in consecutive videos, identical shot structure | Every published episode is fingerprinted in `history/episodes_log.json` and audited by `valai-audit` to flag hook/script/meme repetition |
| **6. Channel Identity** | Generic faceless template indistinguishable from content farms | Consistent, unmistakable **Valai World** branding: top-right `logo_watermark.png` on main content + official normalized `Tamil_Outro_9x16.mp4` / `Tamil_Outro_16x9.mp4` |

---

## Part 2: Zero Copyright Strikes & Zero Content ID Claims

### 1. Video & Meme Clips
- **Valai World Meme Library (`/Users/apple/Documents/Antigravity/memes/`):**
  - **HARD LIMIT: `< 8.0 seconds`** (`2.5s–7.5s` target, **`7.9s` absolute maximum**).
  - Never insert an uncut clip `>= 8.0s`. Use `valai-meme` which rejects `--duration >= 8.0` at the code level.
  - Always crop browser bars, Windows taskbars, YouTube controls, and channel logos from screen-recorded clips.
  - Never stack back-to-back clips from the same movie/copyrighted source totaling `>= 8.0s` continuously; always intercut with Valai World's original Tamil narration/motion.
- **External Video Footage:**
  - Allowed: Valai World original recordings, Public Domain / CC0 archives (NASA, Prelinger, Library of Congress, Wikimedia Commons PD), or original AI-generated B-roll.
  - Forbidden: Downloading and re-uploading third-party YouTube channels, TV broadcasts, movies, or watermarked stock previews.

### 2. Music & Sound Effects
- **NEVER** use commercial songs, Tamil film songs/BGM, trending Instagram/TikTok copyrighted audio, or ripped YouTube music.
- **ALWAYS** use:
  1. Bundled procedural / code-synthesized SFX (`skills/valai-archive-doc/motor/som.py`, `motor/colagem/sons_sint.py`, `skills/valai-motion/sfx/`).
  2. YouTube Audio Library (verified "Attribution not required" or with exact required attribution in `CREDITS.md`).
  3. Valai World's own royalty-free/licensed audio files (never redistributed inside public repos).

### 3. Images, Photos, Logos & 3D Models
- **Real People:** Never generate AI deepfakes or synthetic faces of real identifiable people. Use Public Domain / CC0 / properly attributed CC-BY editorial photos from Wikimedia Commons or official press kits.
- **3D Models:** Prefer original procedural Blender models (`*_blender.py`) and **CC0** models (`skull-cc0-cdmir`). **NEVER** use `CC BY-NC` / `CC BY-NC-SA` models (e.g., University of Dundee non-commercial anatomy parts — strictly illegal on monetized YouTube). Avoid `CC BY-SA` unless explicitly approved with ShareAlike attribution.
- **Fonts:** Use only bundled **SIL OFL 1.1** open-source fonts (`Inter`, `Fraunces`, `Archivo Black`, `Archivo Narrow`, `IBM Plex Mono`, `Playfair Display`, `Permanent Marker`, `Instrument Serif`) and macOS system Tamil fonts (`Tamil Sangam MN`, `Tamil MN`, `InaiMathi`).

### 4. Mandatory `CREDITS.md` & YouTube AI Disclosure
Every delivered project MUST output `CREDITS.md` listing:
- Every external image/asset (file, source URL, author, license, exact attribution line for YouTube description).
- Every meme clip used (filename, exact trimmed duration verifying `< 8.0s`, timestamp in final video).
- Every AI-generated realistic visual/B-roll (triggering a reminder to check YouTube Studio's **"Altered or synthetic content"** disclosure box when applicable).

---

## Part 3: Automated Pre-Upload Checklist (`valai-audit`)

Run before uploading ANY Valai World video:
```bash
valai-audit <final_video.mp4> --manifest <project_manifest.json> --credits <CREDITS.md> --script <script.txt>
```
Pass criteria (ALL must be green):
- [ ] Resolution matches spec (`720×1280`, `1080×1920`, or `1920×1080`) at `30 fps` CFR, `yuv420p`, `SAR 1:1`, `+faststart`.
- [ ] Audio is stereo `48000 Hz`, loudness `-14 LUFS` (±1.5 LU), true peak `≤ -1.0 dBTP`.
- [ ] Top-right Valai World logo watermark applied on main content and NOT doubled on outro.
- [ ] Official Valai World Tamil outro (`6.0s`) appended cleanly at the end with `0.3s` audio transition.
- [ ] Every meme segment is strictly `< 8.0s` (hard cap `7.9s`).
- [ ] Zero banned licenses (`CC BY-NC`, `All Rights Reserved`, etc.) in `CREDITS.md` / manifest.
- [ ] Zero-Repetition check passed against `history/episodes_log.json` (unique hook, unique script hash, no consecutive meme reuse, active visual pacing).
