# Valai World Labs — Universal Production Rules (`RULES.md`)

These rules are **mandatory** for **every skill, agent, script, and video** produced for the **Valai World** YouTube channel (both 9:16 Shorts/Reels and 16:9 long-form videos). Any exception must be explicitly approved by the channel owner and must NEVER violate YouTube Copyright or Monetization policies.

---

## 1. Mandatory Valai World Channel Branding (NON-NEGOTIABLE)

### 1.1 Top-Right Logo Watermark (`brand/logo_watermark.png`)
- **ALWAYS** overlay `brand/logo_watermark.png` (tightly cropped transparent Valai World logo) on the **top-right corner** of **all main content** in every video.
- **Exact Placement & Styling:**
  - `720×1280` (default 9:16): width **`150px`** (`140px–160px`), `x = W - w - 24`, `y = 28`, opacity **`0.88`**, with a subtle dark drop-shadow (`+2px, +2px`, alpha `0.45`) so it stays crisp on both dark and light frames.
  - `1080×1920` (1080p 9:16): width **`225px`**, `x = W - w - 36`, `y = 42`, opacity **`0.88`**, subtle dark drop-shadow.
  - `1920×1080` (16:9 long-form): width **`196px`**, `x = W - w - 36`, `y = 32`, opacity **`0.88`**, subtle dark drop-shadow.
- **NEVER double-overlay the watermark onto the appended outro clip** (the official outro already features the animated Valai World logo).
- **Watermark Safe-Zone:** Keep all titles, labels, captions, and HUD graphics clear of the top-right logo box (`x >= W - 200, y <= 170` at 720p; `x >= W - 300, y <= 255` at 1080p).

### 1.2 Mandatory Appended Official Outro
- **Every 9:16 video** MUST end by cleanly appending `brand/Tamil_Outro_9x16.mp4` (`6.0s`).
- **Every 16:9 video** MUST end by cleanly appending `brand/Tamil_Outro_16x9.mp4` (`6.0s`).
- **Stream Normalization (via `valai-brand`):** Because the raw outro files are `24 fps`, FFmpeg MUST normalize the outro during concatenation to match the main video's exact frame rate (`30 fps`), resolution (`720×1280`, `1080×1920`, or `1920×1080`), pixel format (`yuv420p`), SAR (`1:1`), stereo audio (`48000 Hz`), and loudness (`-14 LUFS`), with a smooth **`0.30s` audio cross-transition** so there are zero audio pops or frame-rate glitches.

---

## 2. YouTube Zero-Repetition & Anti-Reused-Content Policy (MONETIZATION SAFETY)

YouTube demonetizes channels for **Inauthentic / Repetitious / Reused Content** if videos rely on templated boilerplate, lightly edited third-party clips, or repetitive visuals/narration. Every Valai World video MUST obey these rules:

1. **Substantial Original Value in Every Video:**
   - Every upload must feature original Tamil writing, commentary, educational breakdown, or storytelling created specifically for that episode.
   - Never publish raw compilations, lightly trimmed third-party podcast clips, or unedited screen recordings.
2. **Zero Template Cloning Across Episodes:**
   - Do NOT reuse the exact same opening animation, identical visual sequence, identical background loop, or recycled script formula back-to-back.
   - Vary the visual grammar across episodes: mix `valai-motion`, `valai-explainer`, `valai-xray-collage`, `valai-story-collage`, `valai-archive-doc`, and original 3D/live scenes.
   - Every episode is logged in `history/episodes_log.json` and checked by `valai-audit` to block duplicate hooks, recycled scripts, or back-to-back reuse of the same meme clip.
3. **Visual Motion & Anti-Slideshow Rule:**
   - No static frame longer than **`2.0–3.0 seconds`** without purposeful visual progression (camera drift, reveal, cutaway, annotation, or action).
   - Never build static image slideshows with robotic flat narration.
4. **Human-Paced Tamil Editorial Narration:**
   - Write conversational, punchy spoken Tamil (never translated robotic prose or generic listicles).
   - Anchor visual events tightly to spoken words (`±3 frames` / `~0.10s`).
5. **Transformative Rule for External Clips:**
   - When referencing external footage or podcasts in `valai-shorts-cutter`, ONLY cut from **Valai World's own originals** OR **CC0/Public Domain/authorized sources**, OR weave strictly `< 8.0s` transformative clips into an original Valai World Tamil commentary video where Valai World's voiceover and custom visuals make up **≥ 70%** of the runtime.

---

## 3. Zero Copyright Strike Rules (STRICT LEGAL GUARDRAILS)

### 3.1 Meme Library & Strict `< 8.0s` Rule (ALL 16:9 & 9:16 Videos)
- **Approved Meme Source:** `/Users/apple/Documents/Antigravity/memes/` (indexed in `MEMES_CATALOG.md`).
- **HARD CEILING — STRICTLY `< 8.0 SECONDS` (NO EXCEPTIONS):**
  - Every meme cutaway inserted into ANY edit MUST be strictly shorter than `8.0 seconds` (**target `2.5s–7.5s`**, **hard ceiling `7.9s`**).
  - Never drop an uncut `>= 8.0s` raw meme file into a timeline. Always trim via `valai-meme` to the sharpest punchline beat (`< 8.0s`).
- **Clean Framing for Screen-Recorded Memes:**
  - Always crop out browser address bars, Windows taskbars, YouTube player HUDs, channel watermarks, and black letterbox bars before scaling into 9:16 or 16:9.
  - Normalize meme audio to `-14 LUFS` so there are zero jarring volume spikes.

### 3.2 License Whitelist & Blacklist (Monetized Channel Safe)
- **ALLOWED (Safe for Monetized Valai World YouTube):**
  - Valai World original footage, procedural Python/Blender renders, custom illustrations.
  - **Public Domain** & **CC0** (Wikimedia Commons PD, Smithsonian Open Access CC0, NASA/Library of Congress PD, OpenGameArt CC0, Natural Earth PD).
  - **SIL OFL 1.1 / Apache 2.0 / MIT** fonts and code (bundled in this plugin).
  - **Procedural / Synthesized SFX & Music** (bundled in `motor/colagem/` and `skills/valai-archive-doc/motor/som.py`) and **YouTube Audio Library** (no-attribution or properly attributed).
  - **CC BY 4.0** ONLY when full mandatory attribution is automatically written into `CREDITS.md` and pasted into the YouTube description.
  - **AI-Generated Original Visuals** (generic objects, textures, non-identifiable figures; mark YouTube's "Altered or synthetic content" toggle when realistic).
- **STRICTLY BANNED (NEVER USE):**
  - **`CC BY-NC` / `CC BY-NC-SA` / `CC BY-NC-ND`** (Non-Commercial licenses are illegal on a monetized YouTube channel).
  - **`All Rights Reserved`** third-party videos, stock sites without commercial license, news broadcasts, movie scenes `>= 8.0s`, or commercial/Bollywood/Kollywood music tracks (instant Content ID claim / copyright strike).
  - **Unverified third-party watermarks, TV channel bugs, or broadcast QR codes** inside frames.
  - **AI-generated likenesses of real identifiable people** (never synthesize a real person's face; use only licensed real editorial photos).
- **CAUTION — `CC BY-SA` (ShareAlike):**
  - Avoid `CC BY-SA` assets whenever a CC0/Public Domain/original alternative exists, because ShareAlike legally obligates derivative works to adopt the same ShareAlike license. If ever used, require explicit owner approval and full attribution in `CREDITS.md`.

### 3.3 Replacing Third-Party Style Identities
- Never clone or copy another YouTube channel's branded intros, trademarked graphics, or copyrighted visual assets.
- Use **Valai World's own Design System** (`design-system/`) — applying universal, uncopyrightable motion craft principles (layered depth, clear typography, 12 fps tactile cadence, strong contrast, disciplined pacing) with Valai World's own Tamil identity, color accents, watermark, and outro.

---

## 4. Technical Production Defaults (Valai World Spec)

| Parameter | 9:16 Shorts / Reels (Default) | 9:16 High-Res (Optional) | 16:9 Long-Form |
| :--- | :--- | :--- | :--- |
| **Resolution** | **`720×1280`** | `1080×1920` | `1920×1080` |
| **Frame Rate** | **`30 fps`** (`CFR`) | `30 fps` (`CFR`) | `30 fps` (`CFR`) |
| **Video Codec** | `libx264`, `crf 17`, `yuv420p`, `+faststart` | `libx264`, `crf 17`, `yuv420p`, `+faststart` | `libx264`, `crf 17`, `yuv420p`, `+faststart` |
| **Audio** | Stereo `48000 Hz`, AAC `192k`, **`-14 LUFS`**, `≤ -1.2 dBTP` | Same | Same |
| **Voiceover Default** | Tamil (`ta-IN`) via `edge-tts` (`ta-IN-ValluvarNeural` / `ta-IN-PallaviNeural`) + 48 kHz Broadcast EQ | Same | Same |
| **Watermark** | `brand/logo_watermark.png` (`150px`, `x=W-w-24`, `y=28`, `0.88`) | `225px`, `x=W-w-36`, `y=42`, `0.88` | `196px`, `x=W-w-36`, `y=32`, `0.88` |
| **Outro** | `brand/Tamil_Outro_9x16.mp4` (`6.0s`, no double watermark) | `brand/Tamil_Outro_9x16.mp4` (scaled to 1080×1920) | `brand/Tamil_Outro_16x9.mp4` (`6.0s`, scaled to 1920×1080) |

---

## 5. Workflow Discipline & User Gates

1. **Minimal, Easy Questions:** Ask at most **3–4 multiple-choice questions** upfront (recommended option first). Never ask the user for technical specs (fps, codec, LUFS, safe zones — decide automatically per Section 4).
2. **Hook First (5 Options):** Propose 5 sharp Tamil/Tanglish 1-line hooks (≤ 14 words) that grab attention in the first 3 seconds (visually + verbally).
3. **1 Keyframe Gate Before Full Render:** Always render and get approval on **1 keyframe** (or 3s pilot) in final style before rendering the whole video.
4. **Captions ALWAYS Last:** Burn/composite Tamil captions ONLY after cut, motion, `< 8s` memes, B-roll, and sound mix are locked.
5. **Mandatory Brand + Audit Gate Before Delivery:** Every video MUST pass:
   - `valai-brand` (top-right logo watermark on main content + normalized Tamil outro appended cleanly), and
   - `valai-audit` (zero-repetition check, `< 8s` meme check, license check, loudness & spec check).
6. **Non-Destructive:** Never delete rejected renders or clips — move them to `_archive/`.
7. **Cost & Download Approval:** Never spend paid API credits or download large external files without showing exact cost/size/license and getting explicit user confirmation.
8. **Human Listening Check:** Automated scripts measure LUFS, peak, and sync, but cannot judge comedic timing or Tamil pronunciation nuances — always flag final human watch/listen verification before YouTube upload.
