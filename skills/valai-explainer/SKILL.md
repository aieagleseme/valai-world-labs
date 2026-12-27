---
name: valai-explainer
description: Builds 30–60s Tamil "Why / How does X work?" mechanism explainers for Valai World (720×1280 @ 30 fps) using tactile paper-to-charcoal visual storytelling, Tamil edge-tts voiceover with 48 kHz broadcast EQ, procedural Foley SFX, local Python/FFmpeg render (zero SaaS lock-in), mandatory Valai World logo watermark, normalized Tamil outro, and YouTube zero-repetition audit.
---

# Valai Explainer — 30–60s Tamil Mechanism Explainer

> **Commands:** `valai-tts`, `clpy`, `valai-meme`, `valai-brand`, `valai-audit` in `${PLUGIN_ROOT}/bin/`.
> **Engine:** `${SKILL_DIR}/ferramentas/` (`gera_plano.py`, `pecas.py`, `previa.py`, `som.py`, optional `invideo_ops.py`) + `${PLUGIN_ROOT}/motor/colagem/`.

**Read `${PLUGIN_ROOT}/RULES.md`, `${PLUGIN_ROOT}/YOUTUBE_COMPLIANCE.md`, and `${PLUGIN_ROOT}/design-system/DESIGN_SYSTEM.md` first.**

> **Audit Note:** All third-party copyrighted brand references (Vox / boxing punch CC BY 4.0 Wellcome engraving / Portuguese citation cards) were removed. This skill renders **100% original Valai World Tamil explainers** locally via Python + FFmpeg (no paid SaaS subscription required).

---

## Visual Style Grammar (Valai World Mechanism Explainer)

1. **One Causal Chain, Clear Visual Hierarchy:** Setup → physical force/mechanism → consequence → crisp Tamil takeaway. At most **2 active visual elements** per frame besides Tamil captions.
2. **Paper-to-Charcoal Contrast Shift:** Introduce components on warm editorial paper (`#DEDBCB`); smoothly transition to deep charcoal (`#232325` with subtle vignette) at the dramatic mechanism/impact beat.
3. **Single Vivid Accent Color per Episode:** Pick ONE strong accent color (crimson `#D93829`, electric amber `#E69F00`, or cobalt `#2563EB`) for the active force — vary accent colors across episodes to prevent visual repetition!
4. **World-Space Camera:** Place visual components in a `2×` world canvas (`1440×2560` for `720×1280` output) and move the camera intentionally between beats (push-in, pan, reveal) — never erratic jitter.
5. **12 fps Tactile Cadence inside `30 fps` Delivery:** Visual drawing/motion steps at 12 fps tactile cadence; transitions and output encode at clean `30 fps` CFR (`720×1280`, `crf 17`).
6. **Anticipatory Sync:** Visuals arrive `~0.15s` before the spoken Tamil keyword; every completed diagram holds `≥ 1.2s` so viewers can read effortlessly.
7. **Zero Clipart & Zero Copyright Risk:** Use Public Domain / CC0 photographs, custom procedural Python/Blender illustrations, or original AI-generated isolated objects (zero text baked in, zero real faces).

---

## Upfront Questions (≤ 3 Multiple-Choice)

1. **Core "Why / How" Question:** Propose 3 punchy Tamil/Tanglish 1-line questions based on the user's topic.
2. **Target Length:** **(a) 35–45s (~75–95 Tamil words)** *(Recommended)* · (b) 30s (~60 words) · (c) 55–60s (~120 words).
3. **Voiceover:** **(a) `valai-tts` Tamil male (`ta-IN-ValluvarNeural`)** *(Recommended)* · (b) `valai-tts` Tamil female (`ta-IN-PallaviNeural`) · (c) User-recorded audio file.

---

## Production Pipeline

| Step | Action | Output | Gate |
| :-: | :--- | :--- | :---: |
| 1 | **Original Tamil Script + 2 Verified Sources** (hook in first 3s, conversational Tamil, everyday analogy) | `script_ta.md`, `SOURCES.md` | **👤 Approve script** |
| 2 | **Tamil Voiceover + Word Timings** (`valai-tts --script script_ta.md --out audio/vo.wav` + Whisper word alignment) | `audio/vo.wav`, `work/words.json` | — |
| 3 | **Beat-by-Beat Visual Plan** (every visual beat anchored to Tamil word timestamps; ≤ 2 elements/frame; no static gap > 2.5s) | `work/plan.json`, `PLAN.md` | — |
| 4 | **Copyright-Safe Assets** (CC0/PD photos, procedural diagrams, optional `< 8s` cropped reaction meme via `valai-meme`, or approved AI assets) | `pieces/`, `CREDITS.md` | **👤 Approve assets + 1 Keyframe** |
| 5 | **Sound Mix** (`som.py` + synthesized Foley SFX `15–19 dB` below Tamil VO; optional royalty-free bed `-20 dB`) | `audio/mix_main.wav` | — |
| 6 | **Local Render (Captions LAST)** (`clpy ${SKILL_DIR}/ferramentas/previa.py` → composite Tamil captions clear of top-right watermark) | `work/main_unbranded.mp4` | **👤 Review contact sheet** |
| 7 | **Mandatory Valai World Branding + Audit** (`valai-brand --aspect 9x16` + `valai-audit --register-episode`) | `delivery/<slug>_VALAI_FINAL.mp4`, `CREDITS.md`, `AUDIT.json` | **👤 Final watch/listen** |
