---
name: valai-xray-collage
description: Builds 9:16 layered X-ray / cutaway paper-and-3D explainers for Valai World (showing what is inside machines, Earth, buildings, science phenomena, or anatomy) where pixel-registered layers peel, lift, explode, and reassemble in reverse — strictly using CC0/Public Domain/procedural 3D models (zero CC BY-NC), Tamil edge-tts narration, Valai World watermark, and normalized Tamil outro.
---

# Valai X-Ray Collage — Layered Cutaway 3D & Paper Explainer

> **Engine:** `${PLUGIN_ROOT}/motor/colagem/` (run via `clpy`).
> **Procedural Models & Clean Assets:** `${SKILL_DIR}/modelos/` (original Blender Python scripts), `${SKILL_DIR}/assets/3d/skull-cc0-cdmir/` (CC0 Public Domain), `${SKILL_DIR}/exemplos/dados/mapa/` (Natural Earth Public Domain).
> **Branding & Audit:** `valai-tts`, `valai-brand`, `valai-audit` in `${PLUGIN_ROOT}/bin/`.

**Read `${PLUGIN_ROOT}/RULES.md` and `${PLUGIN_ROOT}/YOUTUBE_COMPLIANCE.md` first.**

---

## Commercial & Copyright Safety Rules (Strict Audit Upgrades)

1. **ZERO Non-Commercial Assets (`CC BY-NC` / `CC BY-NC-SA` BANNED):** Because Valai World is a monetized YouTube channel, NEVER download or use non-commercial anatomy/3D packs (such as University of Dundee CC BY-NC-SA models).
2. **Prefer Procedural 3D & CC0 Public Domain:**
   - First choice: **Original procedural Blender Python models** (`modelos/*_blender.py` or custom generated `.blend` meshes) — 100% Valai World owned!
   - Second choice: **CC0 / Public Domain** meshes and historical public-domain plates (Wellcome Collection Public Domain, Smithsonian CC0, OpenGameArt CC0, Natural Earth PD).
   - **Avoid `CC BY-SA`** unless explicitly approved by the channel owner with full ShareAlike credit in `CREDITS.md`.
3. **No Static Slideshows (YouTube Zero-Repetition):** Every cutaway must use genuine pixel-registered layers (`K.levanta`, `K.janela`, `K.descasca`, `K.aba`, `K.explode`, `K.giro`, `K.pulsa`) with 2–4 motion events per spoken Tamil sentence, and reassemble in reverse order at the end.

---

## Available Engine Mechanics (`camadas.py` as `K`)

| Mechanic | Visual Effect | Best Use |
| :--- | :--- | :--- |
| `K.levanta` | Peels & lifts outer shell off with dynamic shadow | Removing casing, skin, helmet, roof |
| `K.janela` / `K.janela_forma` | Torn-paper X-ray window expanding to reveal interior | Peeking inside engine, chest, battery |
| `K.descasca` | Torn edge wipes cleanly across layer and can return | Stripping geological or tissue layers |
| `K.aba` / `K.metades` | Hinged anatomical book-flap / double-door opening | Opening panels, vaults, cross-sections |
| `K.destaca` / `K.pousa` | Pulls internal component forward to inspect, then reseats | Highlighting core mechanism |
| `K.explode` | Exploded stacked view and smooth reassembly | Planetary crusts, multi-part tech |
| `K.giro` (`blender_giro.py`) | 7 fps stop-motion 3D turntable rotation | Giving real physical volume |
| `K.pulsa` | Organic life pulse (heartbeat, breathing, piston) | Eliminating dead/static frames |

---

## Workflow & Mandatory Valai World Finalization

1. **Intake (≤ 3 questions):** What object/topic are we opening inside? Duration (25–45s default)? Tamil voice (`ta-IN-ValluvarNeural` default)?
2. **Tamil Script & Sources:** Write concise conversational Tamil script with verified facts (`SOURCES.md`) + generate VO via `valai-tts`.
3. **1 Keyframe Gate (👤):** Render ONE registered keyframe in final paper/3D style (subject ≥ `400px` wide at `720×1280`, clear of top-right watermark box) and get user approval before full animation.
4. **Inspect Cutouts:** Run `clpy ${PLUGIN_ROOT}/motor/colagem/conferir_figura.py` to catch alpha splinters, holes, or edge crops.
5. **Compose & Contact Sheet (👤):** Render frames every `1.5s` via `folha_quadros.py`, verify safe margins (`x: 54–640`, `y: 175–950` at 720p), and inspect as a viewer.
6. **Sound & Minimal Tamil Labels LAST:** Run `som_auto.mixar_auto` for procedural action Foley (`15–19 dB` below Tamil VO). Keep on-screen text minimal: max **1 short Tamil label + 1 key number** per beat (never cluttering the hero object).
7. **Mandatory Valai World Branding & Audit:**
   ```bash
   valai-brand --input work/xray_unbranded.mp4 --output delivery/<slug>_VALAI_FINAL.mp4 --aspect 9x16
   valai-audit delivery/<slug>_VALAI_FINAL.mp4 --credits CREDITS.md --script script_ta.md --register-episode "<slug>"
   ```
   Confirm top-right watermark on main content ONLY, normalized `6.0s` `Tamil_Outro_9x16.mp4` appended, and `CREDITS.md` complete.
