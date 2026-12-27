# Valai World Shorts Workflow — Long-Form to Branded 9:16 Shorts

End-to-end pipeline for turning **Valai World's own** podcasts, interviews, or long-form originals (or cleared transformative Tamil commentary) into copyright-safe, branded, zero-repetition 9:16 YouTube Shorts (`720×1280 @ 30 fps`).

**Read `${PLUGIN_ROOT}/RULES.md` and `${PLUGIN_ROOT}/YOUTUBE_COMPLIANCE.md` first.**

---

## Project Folder Layout

```text
PROJECT/
├── 00_source/         source video, .vtt captions, .info.json, SOURCE_LICENSE.json
├── runs/              valai-shorts-cutter workspace (--workspace PROJECT/runs)
├── MOMENTS.md         shortlist table for owner selection
├── vertical-clips/    NN-slug.mp4 (clean 9:16 vertical) + NN-slug.handoff.json
├── motion/NN-slug/    valai-motion project (Tamil captions, <8s memes, motion, B-roll)
└── delivery/          NN-slug_VALAI_FINAL.mp4 (watermarked + Tamil outro) + AUDIT.json + CREDITS.md
```

---

## Task 1 · Source Verification & Download (Zero-Strike Gate)

Before touching ANY external URL, confirm ownership/license:
- **Own Valai World video:** `--license own-channel`
- **Public Domain / CC0 / CC BY source:** `--license public-domain` or `--license cc-by`
- **Transformative Tamil Commentary** (where Valai World will add original Tamil narration & custom visuals making up `≥ 70%` of runtime, keeping raw referenced clips strictly `< 8.0s`): `--license transformative-commentary`

```bash
valai-download "<url>" PROJECT/00_source --license own-channel --lang ta
```
If the source is already a local Valai World recording, copy/link it into `PROJECT/00_source/` and record `SOURCE_LICENSE.json`.

---

## Task 2 · Find High-Retention Moments (👤 Owner Gate)

Load `skills/valai-shorts-cutter/SKILL.md`:
```bash
vch preflight
vch init PROJECT/00_source/<video>.mp4 PROJECT/00_source/<video>.vtt --workspace PROJECT/runs
vch prepare --run <run>
vch digest --run <run>
```
Run `valai-world-labs:vw-context-mapper` → `valai-world-labs:vw-clip-hunter` → validate artifacts.
Write `PROJECT/MOMENTS.md` (table with #: start–end, duration, opening Tamil hook, why it works standalone, anti-repetition uniqueness note). **Stop and let the owner pick clip numbers.**

---

## Task 3 · Precision Cuts & Breath Cleanup (👤 Owner Gate)

Run `valai-world-labs:vw-clip-builder`, then verify every cut boundary by script + ear:
```bash
cv-checar-cortes <run>
cv-ajustar-cortes <run>
cv-testar-borda <video> in  <t1> <t2>
cv-testar-borda <video> out <t1> <t2>
cv-respiro <run> --plano
cv-respiro <run> --gravar
cv-preview <run>
```
Deliver previews and wait for owner approval.

---

## Task 4 · Clean 9:16 Framing (`720×1280 @ 30 fps`)

Run `valai-world-labs:vw-edit-director` → `vch autoframe`.
- **Single-speaker cover crop only** (never split-screen).
- **Zero third-party broadcast bugs / QR codes:** Run `cv-conferir-qr <vertical.mp4>` and shift crop anchor if any broadcast watermark/QR appears.
- Export clean `720×1280 @ 30 fps` vertical to `vertical-clips/NN-slug.mp4` + `NN-slug.handoff.json`.

---

## Task 5 · Valai World Motion, `< 8.0s` Memes & Tamil Captions (👤 Owner Gate)

Load `skills/valai-motion/SKILL.md`:
```bash
vw-new-project PROJECT/motion/NN-slug
```
1. Transcribe clip & check splice points (`mvpy transcrever.py` → `mvpy conferir_emendas.py`).
2. Plan original visual beats (`00_brief/MOTION_PLAN.md`) ensuring **visual change every `≤ 3.0s`** (YouTube Zero-Repetition requirement) and **65–75% motion/cutaway density**.
3. For comedy/reaction cutaways, trim from `/Users/apple/Documents/Antigravity/memes/` using **`valai-meme`** (strictly `< 8.0s`, cropped HUD, `-14 LUFS`, never repeating the same meme back-to-back).
4. **Gate:** Show storyboard contact sheet (`mvpy prancha.py`) + asset/credit list + any paid generation costs for approval.
5. Add **Tamil captions LAST** (using `Tamil Sangam MN` / `Noto Sans Tamil` inside safe zone `y = 820–940` at 720p, clear of top-right watermark).
6. Render unbranded main master (`mvpy render.py`) + verify sync (`mvpy verificar_master.py`).

---

## Task 6 · Mandatory Valai World Branding & YouTube Compliance Audit (👤 Final Gate)

Apply top-right Valai World logo watermark (`brand/logo_watermark.png`) on main content ONLY and cleanly append normalized `brand/Tamil_Outro_9x16.mp4` (`6.0s`, `30 fps`, `720×1280`, `-14 LUFS`, `0.3s` audio transition):

```bash
valai-brand --input PROJECT/motion/NN-slug/12_master/MASTER_V_v01.mp4 \
            --output PROJECT/delivery/NN-slug_VALAI_FINAL.mp4 \
            --aspect 9x16 --resolution 720x1280
```

Run the automated YouTube Zero-Repetition, Copyright & Brand Compliance Audit:

```bash
valai-audit PROJECT/delivery/NN-slug_VALAI_FINAL.mp4 \
            --credits PROJECT/delivery/CREDITS.md \
            --manifest PROJECT/motion/NN-slug/00_brief/manifest.json \
            --register-episode "NN-slug" \
            --out-json PROJECT/delivery/NN-slug.audit.json
```

Deliver `NN-slug_VALAI_FINAL.mp4`, `CREDITS.md`, and `NN-slug.audit.json`. Flag final human watch/listen check before uploading to **Valai World**.
