---
name: valai-motion
description: Adds Valai World's signature tactile editorial motion graphics, kinetic Tamil captions, <8.0s copyright-safe reaction memes, licensed real-world proof photos, and optional B-roll over vertical (720×1280 / 1080×1920) or horizontal (1920×1080) footage — finishing with mandatory Valai World logo watermark, normalized Tamil outro, and YouTube zero-repetition audit.
---

# Valai Motion — Tactile Editorial Motion, Tamil Captions & `< 8s` Memes

> **Commands:** `vw-new-project`, `mvpy`, `valai-meme`, `valai-brand`, `valai-audit`, `valai-tts` in `${PLUGIN_ROOT}/bin/`.
> **Kit & Fonts:** `${SKILL_DIR}/lib/`, `${SKILL_DIR}/fontes/` (SIL OFL 1.1), `${SKILL_DIR}/sfx/` (synthesized), `${SKILL_DIR}/assets/` & `${SKILL_DIR}/biblioteca/` (blank text-free tactile props).

**Read `${PLUGIN_ROOT}/RULES.md`, `${PLUGIN_ROOT}/YOUTUBE_COMPLIANCE.md`, and `${PLUGIN_ROOT}/design-system/DESIGN_SYSTEM.md` first.**

---

## Core Design Philosophy (Valai World Original Identity)

> **Show proof → highlight the detail → deliver the takeaway.**
> Every movement serves comprehension or Tamil comedic/narrative beat. Nothing moves just to look busy, and no frame stays static for `> 3.0s`.

### Valai World Visual Craft Rules (E1–E9)
1. **12 fps tactile motion clock** (single clock for drawing, subtle paper boil `BOIL_SCALE ≤ 0.6`, and soft grain; video/B-roll/flash transitions remain smooth at `30 fps`).
2. **Concrete visual referents only:** Show what is actually spoken (real object, diagram, photo, hands/people) — **zero** empty circles, generic lightbulb icons, or clip-art clichés.
3. **Real people = licensed real editorial photos ONLY** (Public Domain / CC0 / attributed CC-BY). **Never** AI-generate a real person's face. Anonymous figures = stylized/non-identifiable silhouettes, hands, or back-view shots.
4. **Custom assets per episode (Zero-Repetition Rule):** Never recycle the exact same motion layout or prop combination across consecutive Valai World videos. Reuse tactile desk props (`BG_PAPER`, `A03_TAPE`, `A04_CLIPS`, `A05_CARD`) as background craft ONLY; each scene's hero visual MUST be bespoke to that episode's Tamil topic.
5. **Tamil Reaction Meme Integration (`< 8.0s` STRICT RULE):**
   - Pull comedy/reaction cutaways ONLY from `/Users/apple/Documents/Antigravity/memes/` (`MEMES_CATALOG.md`).
   - Process every meme via **`valai-meme`** (`--duration` strictly `< 8.0s`, recommended `2.5s–7.5s`, hard cap `7.9s`; auto-crops browser bars, Windows taskbars, YouTube HUDs, and black letterbox bars; normalizes audio to `-14 LUFS`).
   - Never reuse the same meme in back-to-back Valai World episodes.

---

## 8-Stage Execution Pipeline

| # | Stage | Command / Script | Mandatory Gate |
| :-: | :--- | :--- | :--- |
| 1 | **Initialize Project** | `vw-new-project PROJECT/motion/NN-slug` | Copies `lib/*.py`, SIL OFL fonts, clean tactile props, templates |
| 2 | **Word-Level Anchor** | `mvpy transcrever.py 00_brief/fonte.mp4 00_brief/transcript_palavras.json` (or `words_from_corte_viral.py`) → `mvpy conferir_emendas.py` | Verify Tamil/English names & splice points |
| 3 | **Motion & Meme Plan** | Write `00_brief/MOTION_PLAN.md`: target **65–75% visual coverage**, `≥ 1.0s` speaker breathing room between cutaways, visual change every `≤ 3.0s`, `< 8.0s` memes listed with timestamps | **👤 Gate:** Approve plan, asset list, licenses & any paid generation costs |
| 4 | **Assets & Memes** | Prep `< 8s` memes via `valai-meme`; cutout PNG props via `mvpy cutout.py --sweep` or `clpy recorte.py`; check via `mvpy checar_asset.py` | Zero banned licenses (`CC BY-NC` / `All Rights Reserved`); zero baked AI text |
| 5 | **Compose & Keyframes** | Build `compose.py` (`START`, `MID`, `END`, `EXIT` states per scene); check `mvpy checar_hold.py` (`≥ 8 frames` hold), `mvpy medir.py`, `mvpy legibilidade.py` | **👤 Gate:** Approve contact sheets (`mvpy prancha.py`) before full render |
| 6 | **Captions LAST** | `mvpy legenda_transcript.py` → `mvpy janelas_legenda.py` → `mvpy captions.py` using Tamil font (`Tamil Sangam MN` / `Noto Sans Tamil`) in safe zone clear of top-right watermark | Verify every spoken sentence in open windows; mask profanity if configured |
| 7 | **Unbranded Render** | `mvpy preencher_render.py` → `mvpy render.py` (concatenation architecture prevents 1-frame bleed) → `mvpy verificar_master.py` | Exact duration, audio integrity, zero black frames |
| 8 | **Valai Branding + Audit** | `valai-brand --input 12_master/MASTER_V_v01.mp4 --output delivery/FINAL.mp4 --aspect 9x16` → `valai-audit delivery/FINAL.mp4 --credits CREDITS.md` | **👤 Final Gate:** Top-right watermark on main content, normalized 6s Tamil outro appended, `valai-audit` PASS |

---

## Safe Zones & Layout Spec

- **`720×1280` (Default 9:16):** Main visual subject in `x: 54–640`, `y: 175–810`; Tamil captions in `y: 820–950`; **top-right `x ≥ 520, y ≤ 170` RESERVED for Valai World `logo_watermark.png`**.
- **`1080×1920` (Optional 9:16):** Main visual subject in `x: 80–960`, `y: 260–1220`; Tamil captions in `y: 1230–1420`; **top-right `x ≥ 780, y ≤ 255` RESERVED for watermark**.
- **`1920×1080` (16:9):** Set `MV_CANVAS=H` (never stretch 9:16!); **top-right `x ≥ 1660, y ≤ 220` RESERVED for watermark**.
