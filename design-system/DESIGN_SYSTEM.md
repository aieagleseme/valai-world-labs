# Valai World — Original Visual Design System

This design system encodes **Valai World's own copyright-free editorial motion grammar**. All third-party brand style Bibles, copyrighted channel studies, and trademarked visual identities from `edit-labs-ai` were removed and replaced with universal, original visual craft principles tailored for **Valai World's Tamil YouTube audience**.

---

## 1. Frame Hierarchy & Anti-Clutter Rule

Clutter is NOT "having details" — clutter is **giving equal visual weight to everything**.
- **3-Layer Depth:**
  1. **Background:** Low-contrast neutral paper or deep charcoal (`contrast < 15%`), subtle vignette, zero competing detail.
  2. **Hero Subject:** Crisp, high-contrast, properly lit, occupying `≥ 55%` of the safe area (`≥ 400px` wide at `720×1280`; `≥ 600px` at `1080×1920`).
  3. **Foreground / Peripheral Accents:** Softly defocused or edge-cropped tactile cues (tape, clipped corner, subtle shadow) — max **2 active graphic elements** + Tamil caption per frame.
- **Color Discipline:** Maximum **1 vivid accent color** per episode (or 2 complementary accents for myth-vs-fact contrast); everything else stays muted/neutral. **Rotate accent palettes across episodes** (`design-system/palettes/valai-palettes.json`) to satisfy YouTube Zero-Repetition visual variety.

---

## 2. Safe Zones & Mandatory Valai World Watermark Clearance

| Canvas | Safe Hero Box | Tamil Caption Band | **RESERVED: Valai World Watermark (Top-Right)** |
| :--- | :--- | :--- | :--- |
| **`720×1280` (Default 9:16)** | `x: 54–640`, `y: 175–810` | `y: 820–950` | **`x: 520–720`, `y: 0–170`** (`150px` wide at `x=W-w-24, y=28`) |
| **`1080×1920` (1080p 9:16)** | `x: 80–960`, `y: 260–1220` | `y: 1230–1420` | **`x: 780–1080`, `y: 0–255`** (`225px` wide at `x=W-w-36, y=42`) |
| **`1920×1080` (16:9)** | `x: 110–1810`, `y: 80–900` | `y: 900–1020` | **`x: 1660–1920`, `y: 0–220`** (`196px` wide at `x=W-w-36, y=32`) |

> **Never place titles, subtitles, stickers, or data callouts inside the top-right watermark reservation zone.**

---

## 3. Typography (Tamil + English Bilingual Craft)

- **Tamil Script (Primary):** `Tamil Sangam MN` (Bold/Regular), fallback `Tamil MN` / `InaiMathi` / `Noto Sans Tamil`.
- **English / Numeric Display (Bundled SIL OFL 1.1):**
  - Display Headlines: `Archivo Black` / `Fraunces`
  - Clean UI / Subtitles: `Inter`
  - Data / Timestamps / Counters: `IBM Plex Mono`
  - Handwritten Callouts: `Permanent Marker`
- **Minimum Readable Sizes:**
  - At `720×1280`: Captions `34–42 px`, labels `28–36 px`, impact titles `48–60 px`.
  - At `1080×1920`: Captions `50–62 px`, labels `42–54 px`, impact titles `72–90 px`.
- **Contrast:** Always place text over a high-contrast paper strip or soft lower scrim (`≥ 4.5:1` contrast ratio). Never float raw thin text over busy footage.

---

## 4. Motion Cadence & Pacing (Zero-Repetition Friendly)

- **Tactile Cadence:** Graphic animations run on a stepped `10–12 fps` clock (with subtle `≤ 1px` paper boil) rendered into a smooth **`30 fps` CFR** master. Live footage, `< 8.0s` memes, B-roll, and flash transitions stay smooth at `30 fps`.
- **No Dead Frames:** Visual state changes at least every **`1.5–3.0 seconds`** (cutaway, camera drift, annotation draw-on, label stamp, or `< 8.0s` reaction meme).
- **Varied Transitions:** Never repeat the exact same exit transition on consecutive scenes — alternate flash, zoom push, paper tear, iris reveal, and clean hard cut on silence.
- **Hold for Comprehension:** Every completed visual diagram/number holds cleanly for `≥ 0.4s–1.2s` before exiting so mobile viewers can absorb it.

---

## 5. Audio Architecture

- **Tamil Voiceover (`valai-tts`):** `-16 LUFS`, 48 kHz broadcast EQ (`80 Hz` high-pass, `+2.5 dB` presence at `3.2 kHz`, gentle `2.5:1` compression).
- **Procedural Foley SFX:** `15–19 dB` below voice (`-31` to `-35 LUFS` momentary), synced tightly to visual impact frames, varied per action.
- **Background Bed (Royalty-Free / Procedural Only):** `-20` to `-24 dB` below voice with smooth ducking; zero vocals in bed.
- **Final Master (including normalized 6s Valai World Outro):** Stereo `48000 Hz`, **`-14 LUFS`** integrated, true peak **`≤ -1.2 dBTP`**, with `0.30s` cross-transition into the outro.
