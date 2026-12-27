---
name: valai-rough-cut
description: End-to-end raw footage to final branded Valai World master (F0–F7) for both 9:16 (720×1280 @ 30 fps) and 16:9 (1920×1080 @ 30 fps): removes retakes, false starts, and dead air at measured silence boundaries, audits sentence by sentence, plans original motion + <8.0s Tamil memes, adds Tamil captions LAST, applies mandatory Valai World logo watermark & normalized Tamil outro, and passes YouTube zero-repetition audit.
---

# Valai Rough Cut — Raw Footage to Branded Valai World Master (F0–F7)

> **CLI Launcher:** `di <command>` (`${PLUGIN_ROOT}/bin/di`), plus `valai-meme`, `valai-brand`, `valai-audit`.
> **Subagents:** `valai-world-labs:vw-qc-director`, `valai-world-labs:vw-viewer-reviewer`.
> **User Preferences:** `${SKILL_DIR}/memoria/regua.yaml` (template) overlaid with `$VALAI_LABS_DATA/valai-rough-cut/regua.yaml` (so answered preferences are never asked twice!).

**Read `${PLUGIN_ROOT}/RULES.md` and `${PLUGIN_ROOT}/YOUTUBE_COMPLIANCE.md` first.**

---

## 3 Owner Delivery Gates (Fast, No Cascading Re-Review Loops)

| Delivery Gate | Phases Covered | What Owner Receives |
| :---: | :--- | :--- |
| **Gate 1 · Clean Rough Cut** | `F0 Brief → F1 Transcribe → F2 Retake Map → F3 Cut + Audit` | Clean rough-cut preview (`di auditar <id>` verified sentence-by-sentence with zero clipped words, zero jump-cut audio pops) |
| **Gate 2 · Motion & Meme Plan** | `F4 Plan` (skipped in `cut_only` mode) | Written `MOTION_PLAN.md` + `< 8.0s` meme list + asset/license table + `vw-qc-director` C4 verification |
| **Gate 3 · Branded Final Master** | `F5 Assets → F6 Motion → F7 Captions LAST + Valai Brand + Audit` | Final `9:16` (`720×1280` + watermark + `Tamil_Outro_9x16.mp4`) and/or `16:9` (`1920×1080` + watermark + `Tamil_Outro_16x9.mp4`), `CREDITS.md`, and passing `valai-audit` report |

---

## Core Commands

```bash
di verificar                                 # check dependencies, agents & Valai World brand assets
di preparar RAW.mp4 [--glossario "…"]        # F0: init project + background Tamil/English transcription
di digest [--parte N] [--janela a-b]         # F1–F2: compact text digest (never read full words JSON)
di retakes · di silencio · di amostrar <id> · di edl <id>
di render <id> [--saida V|H|ambas] [--preview]
di verificar-corte <id> · di auditar <id> · di exportar <id> --motion-vox|--srt
di iniciar-motion <id> · di verificar-plano <id>
di mv <id> [--saida V|H] <script> [args]     # runs valai-motion scripts cleanly
di portao status|pode-avancar|fechar|responder
```

---

## Mandatory Valai World Finalization Step (F7)

After `di mv <id> render.py` finishes the unbranded V and/or H masters (with Tamil captions burned LAST):

1. **Apply Valai World Watermark + Normalized Official Outro:**
   - For **9:16 Vertical (`V`)**:
     ```bash
     valai-brand --input <master_V.mp4> --output FINAIS/<slug>_9x16_VALAI_FINAL.mp4 --aspect 9x16 --resolution 720x1280
     ```
   - For **16:9 Horizontal (`H`)**:
     ```bash
     valai-brand --input <master_H.mp4> --output FINAIS/<slug>_16x9_VALAI_FINAL.mp4 --aspect 16x9 --resolution 1920x1080
     ```
2. **Run Mandatory Compliance Audit:**
   ```bash
   valai-audit FINAIS/<slug>_9x16_VALAI_FINAL.mp4 --credits FINAIS/CREDITS.md --register-episode "<slug>"
   ```
3. **Never ship unbranded or unaudited files.** Always report human watch/listen verification as pending before uploading to Valai World.
