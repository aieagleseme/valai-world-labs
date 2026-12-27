# Valai Shorts Cutter — Inviolable Rules

## 1. Copyright & YouTube Monetization First (REPLACES RISKY CLIPPING RULES)
Unlike generic clipper tools that ignore legal risk, **Valai World Labs enforces zero copyright strikes and zero reused-content demonetization**:
- **Never** download and re-upload uncut/lightly-edited clips from third-party copyrighted YouTube channels, podcasts, TV broadcasts, or movies.
- **Allowed sources:** (a) Valai World's own recorded videos/podcasts, (b) Public Domain / CC0 / explicitly licensed footage, or (c) `< 8.0s` transformative excerpts wrapped in `≥ 70%` original Valai World Tamil commentary and motion.
- **Zero Semantic Duplication:** Never ship two Shorts from the same episode that deliver the same takeaway, hook, or punchline (`vw-clip-deduplicator` + `valai-audit`).

## 2. Timesteps First, Raw Video Last
- Never decode or visually scan an entire long video before selecting moments from word-level transcripts (`02-transcript.json` → `vch digest`).
- Every selected moment MUST explicitly identify: **Hook** (0–3s standalone grab), **Development** (mechanism/proof/twist), and **Payoff** (satisfying resolution).

## 3. Eleven Core Craft Rules
1. Never invent words that were not spoken in the source.
2. Never edit to distort causality, intent, or factual accuracy.
3. Never approve a cut on the first pass without checking in/out audio boundaries (`cv-testar-borda`).
4. Never hide a hard fail (clipped word, black frame, copyright risk, cropped face) behind an average score.
5. Never repeat a highlight verbatim inside the body without documented narrative purpose.
6. Never ship semantically duplicate clips to inflate upload count (violates YouTube Zero-Repetition).
7. Every cut, zoom, or `< 8s` meme cutaway must serve clarity, comedy, emotion, or proof — never random stimulation.
8. Single-crop vertical (`cover`) only: never slice a speaker's face on the edge and never split-screen.
9. Never render precise cuts without word-level timestamps.
10. Strip all third-party broadcast QR codes, channel bugs, and watermarks (`cv-conferir-qr`).
11. Never upload directly without **Valai World branding** (`valai-brand`: top-right watermark on main content + normalized `Tamil_Outro_9x16.mp4`) and **compliance audit** (`valai-audit`).
