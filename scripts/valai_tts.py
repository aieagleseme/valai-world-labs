#!/usr/bin/env python3
"""
Valai World Tamil Voiceover Generator (valai-tts).

Generates broadcast-grade Tamil voiceovers using edge-tts:
  - Default male voice   : ta-IN-ValluvarNeural
  - Female option        : ta-IN-PallaviNeural
  - Broadcast 48 kHz EQ  : 80 Hz high-pass, +2.5 dB presence at 3.2 kHz, gentle compression, -16 LUFS stem
  - Optional .vtt timing export for word/phrase sync.
"""
import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

BROADCAST_AF = (
    "highpass=f=80,"
    "equalizer=f=3200:t=q:w=1.2:g=2.5,"
    "acompressor=threshold=-18dB:ratio=2.5:attack=15:release=120:makeup=2,"
    "aresample=48000,aformat=channel_layouts=stereo,"
    "loudnorm=I=-16:TP=-1.5:LRA=9"
)


def main() -> int:
    ap = argparse.ArgumentParser(description="Generate broadcast-EQ Tamil voiceover for Valai World.")
    grp = ap.add_mutually_exclusive_group(required=True)
    grp.add_argument("--text", help="Tamil text string to synthesize")
    grp.add_argument("--script", help="Path to UTF-8 text/markdown file containing Tamil narration")
    ap.add_argument("--out", "-o", required=True, help="Output WAV/M4A/MP3 audio path")
    ap.add_argument("--voice", default="ta-IN-ValluvarNeural",
                    help="edge-tts voice (default: ta-IN-ValluvarNeural; female: ta-IN-PallaviNeural)")
    ap.add_argument("--rate", default="+0%", help="Speech rate adjustment, e.g. +5%% or -5%%")
    ap.add_argument("--pitch", default="+0Hz", help="Pitch adjustment, e.g. -2Hz or +2Hz")
    ap.add_argument("--vtt", default=None, help="Optional output path for .vtt timing cues")
    ap.add_argument("--raw", action="store_true", help="Skip 48 kHz broadcast EQ processing")
    args = ap.parse_args()

    edge_bin = shutil.which("edge-tts")
    if not edge_bin:
        print("ERROR: edge-tts is not installed in PATH. Install via: pip install edge-tts", file=sys.stderr)
        return 3

    if args.script:
        text = Path(args.script).read_text(encoding="utf-8").strip()
    else:
        text = args.text.strip()

    if not text:
        print("ERROR: Empty narration text.", file=sys.stderr)
        return 2

    outp = Path(args.out).resolve()
    outp.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as tmp:
        raw_mp3 = Path(tmp) / "raw_vo.mp3"
        cmd = [
            edge_bin,
            "--voice", args.voice,
            "--rate", args.rate,
            "--pitch", args.pitch,
            "--text", text,
            "--write-media", str(raw_mp3),
        ]
        if args.vtt:
            vtt_path = Path(args.vtt).resolve()
            vtt_path.parent.mkdir(parents=True, exist_ok=True)
            cmd += ["--write-subtitles", str(vtt_path)]

        print(f"Generating Tamil VO ({args.voice}, rate={args.rate}, pitch={args.pitch})...")
        r = subprocess.run(cmd)
        if r.returncode != 0:
            return r.returncode

        if args.raw:
            shutil.copy2(raw_mp3, outp)
        else:
            ff = ["ffmpeg", "-y", "-i", str(raw_mp3), "-af", BROADCAST_AF, "-ar", "48000", "-ac", "2"]
            if outp.suffix.lower() == ".wav":
                ff += ["-c:a", "pcm_s16le"]
            elif outp.suffix.lower() in (".m4a", ".aac"):
                ff += ["-c:a", "aac", "-b:a", "192k"]
            ff.append(str(outp))
            r2 = subprocess.run(ff)
            if r2.returncode != 0:
                return r2.returncode

    print(f"DONE: Tamil broadcast VO saved to {outp}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
