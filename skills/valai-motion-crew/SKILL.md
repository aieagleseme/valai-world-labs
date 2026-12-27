---
name: valai-motion-crew
description: Launches Valai World's 4-agent parallel production crew (Style Analyst, Motion Director, Asset & Meme Hunter, Sound Designer) to prepare a broadcast-grade, copyright-cleared, zero-repetition Tamil video plan for any already-cut footage — ready for local Valai World rendering, mandatory logo watermark, normalized Tamil outro, and YouTube compliance audit.
---

# Valai Motion Crew — 4-Agent Parallel Production Team

> **Agents (`valai-world-labs:`):**
> - `valai-world-labs:vw-style-analyst` → `crew/STYLE_BENCHMARK.md` (Pass 1) & `crew/FINAL_REVIEW.md` (Pass 2)
> - `valai-world-labs:vw-motion-director` → `crew/MOTION_PLAN.md` + `crew/anchors.json`
> - `valai-world-labs:vw-asset-hunter` → `crew/ASSETS_AND_MEMES.md` + `crew/assets.json`
> - `valai-world-labs:vw-sound-designer` → `crew/SOUND_MAP.md` + `crew/sound.json`
> **Tools:** `${SKILL_DIR}/ferramentas/` (`transcrever.py`, `ilhas_fala.py`, `tempos.py`, `medir_niveis.py`, `montar.py`), plus `valai-meme`, `valai-brand`, `valai-audit`.

**Read `${PLUGIN_ROOT}/RULES.md`, `${PLUGIN_ROOT}/YOUTUBE_COMPLIANCE.md`, and `${PLUGIN_ROOT}/design-system/DESIGN_SYSTEM.md` first.**

---

## 0. Coordinator Prep (Before Launching the Crew)

Ask only missing items (≤ 3 multiple-choice questions):
1. **Format:** **(a) 9:16 Short (`720×1280 @ 30 fps`)** *(Recommended)* · (b) 16:9 Long-Form (`1920×1080 @ 30 fps`) · (c) Both.
2. **Meme Cutaways:** **(a) Yes — pull `< 8.0s` cropped Tamil comedy beats from `/Users/apple/Documents/Antigravity/memes/`** *(Recommended)* · (b) Serious documentary tone (no memes).
3. **Paid Image Generation:** **(a) Local PD/CC0/procedural + user assets only (zero cost)** *(Recommended)* · (b) Allow connected image generator with cost approval first.

Then initialize `<project>/crew/00_brief.md` and generate word-level timestamps (`ta` Tamil default):
```bash
cvpy ${SKILL_DIR}/ferramentas/transcrever.py <cut.mp4> <project>/crew/01_transcript/words_raw.json ta
cvpy ${SKILL_DIR}/ferramentas/ilhas_fala.py <cut.mp4> <project>/crew/01_transcript/words_raw.json <project>/crew/01_transcript/words.json
```

---

## 1. Wave 1 — All 4 Agents in Parallel (Single Turn)

Launch `vw-style-analyst`, `vw-motion-director`, `vw-asset-hunter`, and `vw-sound-designer` simultaneously, passing `<project>/crew/00_brief.md`, `<cut.mp4>`, `words.json`, and `${PLUGIN_ROOT}/design-system/DESIGN_SYSTEM.md`.

---

## 2. Wave 2 — Consolidated Plan & Anchors

Run `vw-motion-director` Pass 2 with all 4 Wave-1 outputs so the motion plan aligns with exact benchmarks, verified copyright-free assets, `< 8.0s` memes, and measured SFX levels. Generate frame timings:
```bash
cvpy ${SKILL_DIR}/ferramentas/tempos.py <project>/crew/01_transcript/words.json <project>/crew/anchors.json <project>/work/timings.json --fps 30
```

---

## 3. Single Owner Approval Gate (👤)

Present once in a concise summary:
1. One-sentence visual concept & beat summary (confirming zero repetition vs. `history/episodes_log.json`).
2. Copyright-cleared asset download list (source, license — ZERO `CC BY-NC` / `All Rights Reserved`) + `< 8.0s` meme trims.
3. Optional paid image generation cost (if any).
4. Royalty-free music bed options.

Wait for explicit approval before downloading or generating anything.

---

## 4. Assembly, Branding & Single Review Pass

1. **Assemble Locally (Primary Default):** Execute via `valai-motion` / `motor/colagem` / FFmpeg (or optional timeline export via `montar.py`). **Order: Assets & `< 8s` Memes → Motion → Sound (`-14 LUFS`) → Tamil Captions LAST → Unbranded Render.**
2. **Apply Valai World Branding:**
   ```bash
   valai-brand --input <unbranded.mp4> --output delivery/<slug>_VALAI_FINAL.mp4 --aspect 9x16
   ```
3. **Pass 2 Review + Compliance Audit:** Run `vw-style-analyst` Pass 2 (contact frames + ffprobe stats) AND `valai-audit delivery/<slug>_VALAI_FINAL.mp4 --credits delivery/CREDITS.md --register-episode "<slug>"`. Fix any BLOCKER/HIGH issues, then hand over with human watch/listen check flagged.
