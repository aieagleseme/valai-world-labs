---
name: valai-archive-doc
description: Builds fast-paced 10 fps archival paper-documentary reels and videos for Valai World (biographies, origin stories, science, tech, finance, geopolitics) where the camera never stops moving, every spoken Tamil phrase triggers a literal visual event, real/public-domain assets come first, and final output passes Valai World watermark, Tamil outro, and YouTube zero-repetition audit.
---

# Valai Archive Doc — Fast-Paced Paper-Documentary Motion Engine

> **Engine:** `${SKILL_DIR}/motor/` (`familia_a/`, `planos*.py`, `desenho.py`, `som.py`, SIL OFL fonts, synthesized SFX) + `${SKILL_DIR}/ferramentas/` (run via `mvpy`).
> **Branding, TTS & Audit:** `valai-tts`, `valai-meme`, `valai-brand`, `valai-audit` in `${PLUGIN_ROOT}/bin/`.

**Read `${PLUGIN_ROOT}/RULES.md`, `${PLUGIN_ROOT}/YOUTUBE_COMPLIANCE.md`, and `${PLUGIN_ROOT}/design-system/DESIGN_SYSTEM.md` first.**

> **Audit Note:** All third-party copyrighted reference studies (`exemplo/hedy/`, third-party Instagram growth channel references) were removed. This engine powers **100% original Valai World Tamil documentaries** using clean procedural motion types, Public Domain archives, and synthesized SFX.

---

## The Four Pillars of Valai Archive Doc

1. **Three Simultaneous Motion Layers (Zero Static Frames):**
   - Continuous purposeful camera motion (slow 2–8% drift, reveal pull-back `1.8× → 1.0×`, or whip transition);
   - Spoken-word anchored visual event every **`0.3–0.8s`** (kinetic headline, UI card, odometer counter, crumpled page, telestration circle/arrow);
   - Tactile **`10 fps` stepped graphic sampling** encoded inside a smooth **`30 fps`** CFR delivery stream.
2. **Literal Visuals Only:** Every abstract Tamil narration beat maps to a concrete visual object ("nobody noticed" → turning crowd; "rejected" → crumpled paper sliding off-frame; "in your pocket" → phone rising).
3. **Copyright-Safe Real Assets First:** Use Public Domain / CC0 archival photos, official open press-kit logos (when brand is explicitly discussed), clean code-drawn UI/charts/odometers (`motor/planos*.py`), and optional `< 8.0s` cropped reaction memes via `valai-meme`. Never scrape copyrighted documentaries or synthesize real people's faces.
4. **Safe-Zone Typography & Captions LAST:** Keep kinetic titles in center safe zone (`y: 370–880` at `720×1280`, clear of bottom YouTube Shorts UI and top-right Valai World watermark). Check every layout with `ferramentas/zona_segura.py`. Add optional Tamil subtitle track ONLY after all visuals & sound are locked.

---

## 6-Phase Production Flow

| Phase | Deliverable | Key Commands | Gate |
| :-: | :--- | :--- | :---: |
| **0 · Brief** | Project folder, Tamil script (`script_ta.md`), aspect (`9:16` default or `16:9`) | `valai-tts` (if generating Tamil VO) | **👤 Approve script & voice** |
| **1 · Voice & Beats** | Word-level timestamps + beat grid | `mvpy ${SKILL_DIR}/ferramentas/transcrever.py` → `batidas.py` | — |
| **2 · Plan** | `plano.json` + asset/license table + `< 8s` meme list (if any) | `planos.py`, `planos_noticia.py`, `planos_galeria.py`, `planos_objeto.py`, `planos_desenho.py` | **👤 Approve plan & licenses** |
| **3 · Assets** | Verified PD/CC0/original assets + `CREDITS.md` (zero `CC BY-NC` / `All Rights Reserved`) | `assets_locais.py`, `buscar_assets.py`, `valai-meme` | — |
| **4 · Triptych QA** | Start/Mid/End triptych sheets + safe-zone check | `triptico.py`, `zona_segura.py`, `folha_quadros.py` | **👤 Approve triptychs** |
| **5 · Render, Brand & Audit** | Procedural SFX + royalty-free mix (`-14 LUFS`) → captions LAST → **`valai-brand`** → **`valai-audit`** | `render.py` → `mixar.py` → `valai-brand` → `valai-audit` | **👤 Final watch/listen** |
