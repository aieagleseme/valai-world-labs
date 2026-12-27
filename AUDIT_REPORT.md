# Audit & Rewrite Report — `edit-labs-ai` → `valai-world-labs`

Complete copyright, YouTube monetization (zero-repetition), branding, and localization audit performed across all files in `/Users/apple/Downloads/edit-labs-ai-main/plugins/edit-labs-ai` before producing `/Users/apple/Documents/Antigravity/valai-world-labs`.

---

## 1. Critical Copyright & YouTube Policy Issues Found & Fixed

| # | Source File(s) in `edit-labs-ai` | Issue Identified | Resolution in `valai-world-labs` |
| :-: | :--- | :--- | :--- |
| 1 | `skills/edit-labs-ai/SKILL.md`, `skills/corte-viral/REGRAS.md` | Explicitly instructed *"Risco não é critério para cortar. Nada de filtro jurídico..."* — encouraging scraping and cutting arbitrary third-party YouTube podcasts/videos without legal clearance (direct **Copyright Strike** & **YouTube Reused Content** risk) | Replaced with strict **Valai World Zero-Strike & Zero-Repetition Rules**: `valai-shorts-cutter` requires own-channel footage, CC0/PD/authorized footage, or heavily transformative Tamil commentary (`≥ 70%` original narration/visuals, external clips `< 8.0s`) |
| 2 | `bin/editlabs-baixar` | Downloaded arbitrary YouTube URLs by default in Portuguese (`pt-orig`) with zero license verification or provenance logging | Replaced with `bin/valai-download` requiring explicit `--license` clearance (`own-channel`, `cc-by`, `public-domain`, `transformative-commentary`), defaulting to Tamil (`ta`), and writing `SOURCE_LICENSE.json` |
| 3 | `skills/colagem-camadas/assets/RELEASE.md`, `bin/editlabs-assets` | Pointed to third-party GitHub repo (`paullabs/edit-labs-ai`) releasing **CC BY-SA 4.0** (viral ShareAlike) Z-Anatomy packs and referencing **CC BY-NC-SA 4.0** (University of Dundee non-commercial ear anatomy — **illegal on monetized YouTube**) | **Removed** `paullabs` release downloader and all CC BY-NC references. Explicitly banned `CC BY-NC*` across `RULES.md` and `valai-audit`. Replaced with `bin/valai-assets` managing Valai World's own brand assets, meme library, and CC0/PD verification |
| 4 | `skills/colagem-camadas/assets/3d/luva-boxe-polypizza-*` | Third-party **CC BY 3.0** boxing glove `.glb` models requiring mandatory external creator credit | **Removed** from default bundle; kept CC0 skull (`skull-cc0-cdmir`, CC0 Public Domain) and original procedural Blender scripts (`*_blender.py`) |
| 5 | `skills/colagem-camadas/exemplos/dados/estalar/voz.mp3` | Third-party Portuguese AI voice recording from original author | **Removed**; replaced with Valai World Tamil `edge-tts` (`valai-tts`, `ta-IN-ValluvarNeural` / `ta-IN-PallaviNeural`) |
| 6 | `skills/explicador-vox/exemplo/` | Contained Wellcome Collection **CC BY 4.0** modified Lizars engraving, AI boxing assets, and Portuguese paper citation graphic (`artigo_0.png`) | **Removed** third-party example media; kept clean Python rendering/planning engine in `skills/valai-explainer/ferramentas/` |
| 7 | `skills/motion-arquivo/exemplo/hedy/` | Contained frame-by-frame structural mimicry of a copyrighted third-party Hedy Lamarr reel and references to *"Netflix In 2022"* (third-party channel) | **Removed** `exemplo/hedy/` and all third-party reel references; kept original procedural archival engine in `skills/valai-archive-doc/` |
| 8 | `referencias/catalogo.json`, `referencias/analises/*`, `skills/motion-vox/referencias/estudos/vox-porsche/` | Referenced and dissected copyrighted third-party brand videos (*Vox*, *Two Parties – Vox*, *Vox Porsche*, *Miraruido*, Behance *"All Rights Reserved"* works) as direct style targets | **Removed** all third-party copyrighted brand analyses; replaced with **Valai World's original `design-system/`** encoding purely abstract, uncopyrightable design principles (12 fps cadence, 3-layer depth, safe zones, contrast ratios, audio LUFS) |
| 9 | `skills/motion-vox/assets/A06_CAVE.png`, `A07_IDEA.png`, `exemplo/kit_yellow-label.png` | Metaphor assets flagged as violating E5 (*no abstract metaphors*) + Portuguese example render | **Removed**; kept verified blank, text-free, logo-free tactile desk/paper props (`BG_PAPER.png`, `A03_TAPE.png`, `A04_CLIPS.png`, etc.) and clean blank `biblioteca/png/` props |
| 10 | All skills & render pipelines | Zero Valai World branding (no top-right watermark, no Tamil outro, wrong resolution `1080×1920 @ source fps` instead of `720×1280 @ 30 fps`, Portuguese captions, no `< 8.0s` meme enforcement, no cross-episode repetition tracking) | Added official `brand/` assets + 4 native Valai World CLI tools: **`valai-brand`**, **`valai-meme`**, **`valai-tts`**, and **`valai-audit`** (with `history/episodes_log.json`), wired into EVERY rewritten skill and agent |

---

## 2. Kept Verified Copyright-Safe Assets

| Asset Location in `valai-world-labs` | License | Status |
| :--- | :--- | :--- |
| `brand/logo.png`, `brand/logo_watermark.png`, `brand/Tamil_Outro_9x16.mp4`, `brand/Tamil_Outro_16x9.mp4` | Valai World Owned | Official Channel Assets |
| `skills/valai-motion/fontes/*.ttf`, `skills/valai-archive-doc/motor/fontes/*.ttf` | SIL OFL 1.1 (license files retained alongside fonts) | 100% Commercial-Safe |
| `skills/valai-motion/sfx/*.wav`, `skills/valai-archive-doc/motor/kit/sfx/*.wav` | Synthesized in code | 100% Royalty-Free |
| `motor/colagem/kit/papel_antigo.jpg` | Flickr Commons — No known copyright restrictions | Verified PD/Commons |
| `skills/valai-xray-collage/assets/3d/skull-cc0-cdmir/skull-obj.zip` | CC0 1.0 Public Domain (CDmir, OpenGameArt) | 100% Commercial-Safe |
| `skills/valai-xray-collage/exemplos/dados/mapa/ne_110m_admin_0_countries.geojson` | Public Domain (Natural Earth) | 100% Commercial-Safe |
| `skills/valai-motion/assets/*.png` & `biblioteca/png/*.png` | Blank tactile paper/desk props (no text, no logos, no brands, no faces) | Clean Editorial Props |
| `skills/valai-shorts-cutter/models/face_detection_yunet_2023mar.onnx` | MIT License (OpenCV Zoo YuNet) | 100% Commercial-Safe |

---

## 3. Complete Skill & Agent Migration Map

### Skills (9 → 9)
1. `edit-labs-ai` → **`valai-world-labs`** (Master Router + `shorts-workflow.md`)
2. `corte-viral` → **`valai-shorts-cutter`** (Own-Content & Transformative Shorts Cutter)
3. `motion-vox` → **`valai-motion`** (Valai World Editorial Motion, Tamil Captions & `< 8s` Memes)
4. `explicador-vox` → **`valai-explainer`** (Valai World 30–60s Tamil Mechanism Explainer)
5. `colagem-camadas` → **`valai-xray-collage`** (Valai World Layered 3D/Paper Cutaway Explainer)
6. `colagem-historia` → **`valai-story-collage`** (Valai World Tamil Historical / Fact Collage)
7. `motion-arquivo` → **`valai-archive-doc`** (Valai World Documentary Paper-Motion Engine)
8. `decupagem-inteligente` → **`valai-rough-cut`** (Valai World Raw-to-Master Smart Rough-Cut)
9. `time-motion` → **`valai-motion-crew`** (Valai World 4-Agent Parallel Motion Crew)

### Agents (11 → 11)
1. `context-mapper` → **`vw-context-mapper`**
2. `clip-hunter` → **`vw-clip-hunter`**
3. `clip-builder` → **`vw-clip-builder`**
4. `clip-deduplicator` → **`vw-clip-deduplicator`**
5. `edit-director` → **`vw-edit-director`**
6. `di-diretor` → **`vw-qc-director`**
7. `di-revisor-leigo` → **`vw-viewer-reviewer`**
8. `tm-referencias` → **`vw-style-analyst`**
9. `tm-diretor-motion` → **`vw-motion-director`**
10. `tm-cacador-insets` → **`vw-asset-hunter`**
11. `tm-som` → **`vw-sound-designer`**
