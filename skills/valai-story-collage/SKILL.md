---
name: valai-story-collage
description: Builds 25–45s Tamil historical curiosity, Tamil heritage, and myth-vs-fact collage reels for Valai World (720×1280 @ 30 fps) using Public Domain archival photos on tactile paper, real-scale measurement/timeline routes drawn with an animated red pen, Tamil narration (valai-tts) or music-driven beats, mandatory Valai World logo watermark, and normalized Tamil outro.
---

# Valai Story Collage — Tamil Historical & Fact Collage Reels

> **Engine:** `${PLUGIN_ROOT}/motor/colagem/` via `clpy`; templates in `${SKILL_DIR}/modelos/`.
> **Branding, TTS & Audit:** `valai-tts`, `valai-brand`, `valai-audit` in `${PLUGIN_ROOT}/bin/`.

**Read `${PLUGIN_ROOT}/RULES.md`, `${PLUGIN_ROOT}/YOUTUBE_COMPLIANCE.md`, and `${PLUGIN_ROOT}/design-system/DESIGN_SYSTEM.md` first.**

---

## Concept & Anti-Repetition Rules

Every reel tells a **complete micro-story** (Surprising Hook → Myth vs. Scale Proof → Twist/Payoff) across a real-scale archival paper world guided by an animated red pen (`C.Traco`).
- **Original Tamil Storytelling (Zero-Repetition):** Focus on fascinating Tamil/Indian/World history, science myths, scale comparisons, and surprising discoveries — always with **original Tamil commentary (`valai-tts` default)** or rich visual-storytelling beats, NEVER recycled Wikipedia readouts or static slideshows.
- **Every Transition Unique:** Never repeat the same slide transition across consecutive beats. Alternate `iris`, `mergulho` (dive), `rasgo` (paper tear), `empurra` (push), `flash`, card flips (`C.vira`), multiplying objects (`C.multiplica`), and camera tracking along the pen tip (`Camera.seguir`).
- **Copyright-Safe Archival Visuals ONLY:** Use **Public Domain** historical photographs, old maps, manuscripts (Library of Congress, Wikimedia Commons PD, Smithsonian CC0, National Archives PD). Never AI-generate real historical figures' faces when real period portraits exist; never use watermarked stock or `CC BY-NC` images.

---

## Upfront Questions (≤ 3 Multiple-Choice)

1. **Topic:** **(a) Suggest 3 surprising history / myth-vs-fact Tamil hooks** *(Recommended)* · (b) User provides topic.
2. **Audio Format:** **(a) Tamil voiceover via `valai-tts` (`ta-IN-ValluvarNeural`) + subtle royalty-free bed** *(Recommended for maximum YouTube monetization safety)* · (b) Music-led silent reel with crisp Tamil captions (`-20 LUFS` master).
3. **Duration:** **(a) 30–40s** *(Recommended)* · (b) 20–25s · (c) 45–55s.

---

## Production Pipeline

1. **Verified Research (`script_ta.md` + `SOURCES.md`) (👤):** Verify every claim against 2 reliable sources. Craft a ≤ 12-word opening Tamil hook and 6–9 visual beats.
2. **Public Domain Asset Hunt (`CREDITS.md`) (👤):** List 6–10 archival photos/maps/objects with exact source URL, author, and Public Domain / CC0 / CC BY license. Cut out locally (`clpy recorte.py`) and inspect over blue chroma background.
3. **1 Keyframe Gate (👤):** Set up real-scale paper world (e.g., `10 px = 1 cm` ruler or historical map), render 1 keyframe (`clpy tools/reel.py --quadros N`), verify top-right watermark clearance, and get approval.
4. **Animate Without Captions First:** Build scene with `--sem-texto` (captions ALWAYS go last). Use charcoal paper (`C.papel_area`) ONLY on dramatic twist zones.
5. **Contact Sheet & Visual Check (👤):** Run `--margens` and `folha_quadros.py` every `1.5s`.
6. **Sound Mix:** Generate Tamil VO via `valai-tts` (or measure beat-synced royalty-free bed), mix scene-driven procedural Foley SFX (`som_auto.py`), normalize to `-14 LUFS` (voiced) or `-20 LUFS` (music-only).
7. **Tamil Captions & Stamps LAST:** Add punchy Tamil strips (`≤ 8 words`, red accent `*keyword*`, clear of bottom Shorts UI and top-right logo watermark) and verify via `conferir.py`.
8. **Mandatory Valai World Branding & Audit (👤):**
   ```bash
   valai-brand --input work/story_unbranded.mp4 --output delivery/<slug>_VALAI_FINAL.mp4 --aspect 9x16
   valai-audit delivery/<slug>_VALAI_FINAL.mp4 --credits CREDITS.md --script script_ta.md --register-episode "<slug>"
   ```
