---
name: valai-shorts-cutter
description: Cuts Valai World's own long-form videos (podcasts, interviews, documentaries) or cleared transformative Tamil commentary into high-retention 9:16 Shorts (720×1280 @ 30 fps) with word-level timestamps, speaker-tracked single-crop vertical framing, zero copyright strikes, and zero semantic duplication. Hands clean vertical clips to valai-motion and valai-brand.
effort: high
---

# Valai Shorts Cutter — Own-Content & Transformative 9:16 Slicing

> **Plugin Commands:** `vch`, `cvpy`, `cv-*`, `valai-download`, `valai-brand`, `valai-audit`, `valai-verify` in `${PLUGIN_ROOT}/bin/`.
> **Subagents:** `valai-world-labs:vw-context-mapper`, `vw-clip-hunter`, `vw-clip-builder`, `vw-clip-deduplicator`, `vw-edit-director`.

**Read `${PLUGIN_ROOT}/RULES.md`, `${PLUGIN_ROOT}/YOUTUBE_COMPLIANCE.md`, and `${SKILL_DIR}/RULES.md` before starting.**

---

## Mandatory Copyright & Zero-Repetition Pre-Check

Before running `vch init`, confirm the source's legal status:
1. **Valai World Own Original** (own podcast, interview, live stream, documentary) → Full slicing allowed.
2. **Public Domain / CC0 / Licensed Source** → Allowed with `CREDITS.md` attribution.
3. **Third-Party Copyrighted Video** → **NEVER** slice and re-upload raw! Only allowed if used as short (`< 8.0s`) transformative reaction/evidence clips inside an original Valai World Tamil commentary video (`≥ 70%` original Valai World voiceover + visuals).

---

## Fixed Execution Order (Text-First, Video-Last)

```text
SOURCE CLEARANCE → WORD TIMESTAMPS → TEXT SELECTION (Hook/Dev/Payoff) → PRECISION CUT → CLEAN 9:16 → MOTION + VALAI BRANDING + AUDIT
```

1. **Never decode the full raw video before moment selection.** `vch prepare` and `vch digest` run on transcripts/timestamps first.
2. **No agent reads full `02-transcript.json`.** Use `vch digest --run <run>` (Phase 1) and `vch digest --run <run> --windows "a-b,c-d"` (Phase 2).

---

## 4 Gated Deliverables

| Gate | Deliverable | Key Commands & Agents | Stop for Owner? |
| :-: | :--- | :--- | :---: |
| **1** | **MOMENTS** (`MOMENTS.md`) | `vch init` → `vch prepare` → `vch digest` → `vw-context-mapper` → `vw-clip-hunter` | **YES** — owner selects clip numbers |
| **2** | **PRECISION CUTS** (previews) | `vw-clip-builder` → `cv-checar-cortes` → `cv-ajustar-cortes` → `cv-testar-borda` → `cv-respiro` → `cv-preview` | **YES** — owner approves cut pacing |
| **3** | **CLEAN 9:16 VERTICAL** (`720×1280 @ 30 fps`) | `vw-clip-deduplicator` → `vw-edit-director` → `vch autoframe` → `cv-conferir-qr` → `vch render` → `vch verify-output` | Only if framing issue |
| **4** | **HANDOFF OR BRANDED DELIVERY** | Either hand off clean vertical + `caption-map.json` to `valai-motion`, OR if publishing direct: run `valai-brand --aspect 9x16` + `valai-audit` | **YES** — final watch/listen check |

---

## Valai World Technical Spec (Default `config/default.yaml`)

- **Language Default:** Tamil (`ta-IN` / `ta`), with English/Tanglish support.
- **Render Default:** `720×1280` @ `30 fps`, `libx264`, `crf 17`, `yuv420p`, `+faststart`, stereo `48000 Hz`, `-14 LUFS`, `≤ -1.2 dBTP`.
- **Framing:** Single-speaker `cover` crop only — **never split-screen**. Remove any broadcast QR code, TV bug, or third-party watermark (`cv-conferir-qr`).
- **Workspace:** Always pass `--workspace <project>/runs` to `vch init`.
- **Direct-Publish Requirement:** Never publish a raw unbranded clip. Every exported Short MUST pass `valai-brand` (top-right `logo_watermark.png` on main content + normalized `Tamil_Outro_9x16.mp4` appended) and `valai-audit` (zero-repetition & copyright check).
