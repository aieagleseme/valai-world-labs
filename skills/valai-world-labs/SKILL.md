---
name: valai-world-labs
description: Valai World Labs — master video production router for the Valai World Tamil YouTube channel (9:16 Shorts/Reels & 16:9 long-form). Asks ≤ 3 quick multiple-choice questions, selects the best production skill, and enforces Valai World's mandatory top-right logo watermark, normalized Tamil outro, <8.0s cropped meme rule, Tamil edge-tts defaults, YouTube Zero-Repetition compliance, and Zero Copyright Strike rules.
---

# Valai World Labs — Master Production Router

> **Paths & Commands:** `SKILL_DIR` is this skill folder (`skills/valai-world-labs/`) and `PLUGIN_ROOT` is two levels up (`valai-world-labs/`). All Valai World CLI tools live in `${PLUGIN_ROOT}/bin/`: `valai-setup`, `valai-verify`, `valai-brand`, `valai-meme`, `valai-tts`, `valai-audit`, `valai-download`, `valai-assets`, `vw-new-project`, `vch`, `cvpy`, `mvpy`, `clpy`, `di`.

**Always read `${PLUGIN_ROOT}/RULES.md` and `${PLUGIN_ROOT}/YOUTUBE_COMPLIANCE.md` before starting the first video of a session.**

## Pre-Flight Checks

1. **Brand Assets Ready:** Confirm `${PLUGIN_ROOT}/brand/` has `logo_watermark.png`, `Tamil_Outro_9x16.mp4`, and `Tamil_Outro_16x9.mp4` (`valai-verify`).
2. **Optional Image/Video Generators:** Never require paid subscriptions. If an image/video generator tool is connected, use it ONLY for missing custom visuals after showing exact cost and receiving user approval. Without a generator, use Valai World's original photography, CC0/Public Domain archives, local cutout (`clpy recorte.py`), procedural Python/Blender scenes, and trimmed `< 8.0s` memes from `/Users/apple/Documents/Antigravity/memes/`.
3. **Copyright & Zero-Repetition Gate:** Before cutting or referencing ANY external clip, verify source ownership or transformative commentary compliance (`YOUTUBE_COMPLIANCE.md`). Never accept raw re-uploads of third-party videos or any `CC BY-NC` / `All Rights Reserved` media.

---

## 1. Quick Intake (Maximum 3 Multiple-Choice Questions)

Skip any question already answered by the user's request. Put the recommended option first.

1. **What are we starting from?**
   - **(a) A topic, question, or Tamil script** *(Recommended for original Valai World Shorts & explainers)*
   - **(b) A Valai World long-form video / podcast to slice into Shorts**
   - **(c) Raw recorded footage to rough-cut and polish to final master**
2. **Which format & aspect ratio?**
   - **(a) 9:16 YouTube Short / Reel (`720×1280 @ 30 fps` + `Tamil_Outro_9x16.mp4`)** *(Recommended default)*
   - **(b) 16:9 Long-Form YouTube (`1920×1080 @ 30 fps` + `Tamil_Outro_16x9.mp4`)**
   - **(c) Both 9:16 and 16:9**
3. **Narration / Voiceover?**
   - **(a) Tamil AI voiceover via `valai-tts` (`ta-IN-ValluvarNeural` male or `ta-IN-PallaviNeural` female + 48 kHz broadcast EQ)** *(Recommended)*
   - **(b) Recorded human Tamil narration (file already provided)**
   - **(c) Visual-first with music + kinetic Tamil labels (no spoken VO)**

Never ask technical questions (codec, CRF, LUFS, watermark margins, outro crossfade) — those are locked in `RULES.md` and `brand/BRAND_SPEC.json`.

---

## 2. Style & Skill Routing Table

| What the User Wants | Valai World Skill to Load |
| :--- | :--- |
| Cut **Valai World's own** podcast/long-form video (or licensed transformative commentary) into branded 9:16 Shorts with motion & Tamil captions | `shorts-workflow.md` + `valai-shorts-cutter` + `valai-motion` |
| Add editorial tactile motion graphics, Tamil captions, `< 8.0s` reaction memes, and B-roll onto an existing clip | `valai-motion` |
| 30–60s Tamil **"Why / How does X work?"** mechanism explainer with narration & clean local render | `valai-explainer` |
| Explain **what is inside** an object, machine, Earth, science phenomenon, or anatomy in registered 3D/paper cutaway layers | `valai-xray-collage` |
| Short Tamil **historical curiosity / myth-vs-fact** collage with Public Domain visuals & kinetic scale ruler/pen | `valai-story-collage` |
| Fast-paced **10 fps archival documentary** (origin stories, tech/business/biographies, timeline reveals) | `valai-archive-doc` |
| Edit **raw recorded footage** end-to-end (retake removal, pacing, motion, Tamil captions, V & H masters) | `valai-rough-cut` |
| Launch a **4-agent parallel motion crew** (Style Analyst, Motion Director, Asset Hunter, Sound Designer) for a flagship video | `valai-motion-crew` |

Load the selected skill's `SKILL.md` and follow its gates.

---

## 3. Non-Negotiable Valai World Commitments (All Styles)

1. **Top-Right Logo Watermark ALWAYS on Main Content:** Apply `brand/logo_watermark.png` via `valai-brand` (`720×1280`: `150px`, `x=W-w-24`, `y=28`, opacity `0.88`, subtle drop-shadow). **NEVER** double-overlay on the outro.
2. **Mandatory Appended Outro ALWAYS at the End:** Every 9:16 ends with normalized `brand/Tamil_Outro_9x16.mp4` (`6.0s`); every 16:9 ends with normalized `brand/Tamil_Outro_16x9.mp4` (`6.0s`) with `0.30s` smooth audio cross-transition.
3. **Strict `< 8.0s` Meme Rule:** Pull memes from `/Users/apple/Documents/Antigravity/memes/` via `valai-meme` ONLY. Every meme MUST be `< 8.0s` (target `2.5s–7.5s`, hard cap `7.9s`), with browser/YouTube/taskbar HUD cropped and audio normalized to `-14 LUFS`.
4. **Zero Copyright Strikes:** Zero commercial music, zero `CC BY-NC` assets, zero unattributed CC-BY assets, zero AI-generated faces of real people, zero third-party broadcast QR codes or watermarks.
5. **YouTube Zero-Repetition Compliance:** Every episode MUST have original Tamil commentary, fresh visual progression (no static frame > `3.0s`), varied visual structure across uploads, and pass `valai-audit` (checking `history/episodes_log.json`).
6. **1 Keyframe Gate Before Full Render:** Show 1 approved keyframe in final style before rendering the entire video.
7. **Tamil Captions ALWAYS Last:** Add captions only after cut, motion, memes, B-roll, and sound mix are locked.
8. **Never Delete Work:** Move discarded versions to `_archive/`.
