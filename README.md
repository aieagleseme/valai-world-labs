# Valai World Labs (`valai-world-labs`)

Complete, copyright-safe, YouTube monetization-compliant video production toolkit rebuilt specifically for the **Valai World** Tamil YouTube channel (9:16 YouTube Shorts / Reels and 16:9 long-form videos).

Rewritten and audited from `edit-labs-ai` with **all third-party copyrighted references, non-commercial assets, Portuguese-only assumptions, and risky clipping rules removed and replaced** with Valai World's official branding, Tamil production defaults, `< 8.0s` meme copyright guardrails, and YouTube Zero-Repetition compliance gates.

---

## What's Inside

| Folder / File | Purpose |
| :--- | :--- |
| `RULES.md` | Universal mandatory Valai World production, branding, Tamil audio, `< 8s` meme, and copyright rules |
| `YOUTUBE_COMPLIANCE.md` | YouTube Zero-Repetition (Anti-Reused-Content) & Zero-Copyright-Strike playbook |
| `AUDIT_REPORT.md` | Full audit of every file analyzed from `edit-labs-ai`, copyright issues fixed, and skill-by-skill migration map |
| `brand/` | Official Valai World `logo.png`, `logo_watermark.png`, `Tamil_Outro_9x16.mp4`, `Tamil_Outro_16x9.mp4`, `BRAND_SPEC.json` |
| `skills/` | **9 rewritten Valai World skills** (router + 8 specialized production styles) |
| `agents/` | **11 rewritten Valai World subagents** (`valai-world-labs:vw-*`) |
| `bin/` & `scripts/` | CLI tools including **`valai-brand`**, **`valai-meme`**, **`valai-tts`**, **`valai-audit`**, **`valai-download`**, **`valai-setup`**, **`valai-verify`**, **`valai-assets`**, **`vw-new-project`**, plus engine runners (`vch`, `cvpy`, `mvpy`, `clpy`, `di`) |
| `motor/colagem/` | Shared stop-motion / paper-collage / 3D-turntable Python rendering engine |
| `design-system/` | Valai World's original copyright-free visual grammar, color palettes, safe zones, and typography specs |
| `history/` | `episodes_log.json` cross-episode fingerprint log to enforce YouTube Zero-Repetition rules |

---

## The 9 Valai World Skills

| Skill | Rewritten From | Best For (Valai World) |
| :--- | :--- | :--- |
| **`valai-world-labs`** | `edit-labs-ai` | Entry-point router: asks ≤ 3 quick questions, picks the right skill, enforces `RULES.md` |
| **`valai-shorts-cutter`** | `corte-viral` | Cutting **Valai World's own** podcasts/long-form videos (or licensed transformative commentary) into 9:16 Shorts |
| **`valai-motion`** | `motion-vox` | Tactile editorial motion graphics, Tamil captions, `< 8s` cropped meme cutaways, B-roll & branding over footage |
| **`valai-explainer`** | `explicador-vox` | 30–60s Tamil "Why / How does X work?" mechanism explainers with `edge-tts` + local render + Valai World branding |
| **`valai-xray-collage`** | `colagem-camadas` | Layered 3D/paper cutaway explainers (inside machines, science, anatomy, Earth) — CC0/procedural only, zero NC assets |
| **`valai-story-collage`** | `colagem-historia` | Tamil historical curiosity & myth-vs-fact reels using Public Domain imagery & kinetic red-pen scale graphics |
| **`valai-archive-doc`** | `motion-arquivo` | Fast-paced 10 fps archival documentary reels (origins, biographies, tech/finance/history) in Tamil |
| **`valai-rough-cut`** | `decupagem-inteligente` | End-to-end raw footage to final branded master (9:16 & 16:9) with retake removal, QC gates, logo & outro |
| **`valai-motion-crew`** | `time-motion` | 4-agent parallel production crew (Style Analyst, Motion Director, Asset Hunter, Sound Designer) for flagship edits |

---

## Essential Valai World CLI Commands (`bin/`)

```bash
# 1. Generate broadcast-EQ Tamil voiceover (edge-tts ta-IN-ValluvarNeural)
bin/valai-tts --text "வணக்கம் நண்பர்களே! இது வலை வேர்ல்ட்..." --out audio/vo.wav

# 2. Trim & clean-frame a meme from /Users/apple/Documents/Antigravity/memes/ (HARD-BLOCKS >= 8.0s!)
bin/valai-meme --input "/Users/apple/Documents/Antigravity/memes/Rajnikanth saying shit meme template — 100th upload special.mp4" \
               --start 0.0 --duration 4.5 --aspect 9x16 --out work/meme_01.mp4

# 3. Apply Valai World top-right logo watermark (main content ONLY) + append normalized Tamil outro
bin/valai-brand --input work/main_edit.mp4 --output final/valai_short_final.mp4 --aspect 9x16

# 4. Run YouTube Zero-Repetition, Copyright & Brand Compliance Audit before uploading
bin/valai-audit final/valai_short_final.mp4 --credits CREDITS.md --script script.txt --register-episode "episode-slug"
```

---

## Setup & Verification

```bash
# Check tools & create isolated Python environments in ~/.local/share/valai-world-labs
bin/valai-setup
bin/valai-setup --collage    # optional: also install collage/3D motor venv
bin/valai-verify             # verify engines, brand assets, Tamil fonts, and meme library
```

All outputs default to **`720×1280` @ `30 fps`** (`libx264`, `crf 17`, `yuv420p`, `+faststart`, stereo `48000 Hz`, `-14 LUFS`) for 9:16 Shorts and **`1920×1080` @ `30 fps`** for 16:9 long-form, with Valai World's watermark and normalized Tamil outro baked in automatically.
