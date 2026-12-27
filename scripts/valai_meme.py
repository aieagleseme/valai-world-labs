#!/usr/bin/env python3
"""
Valai World Copyright-Safe Meme Trimmer & Clean-Framer (valai-meme).

Enforces Valai World's PERMANENT Meme Copyright-Strike Rules:
  1. Approved source library: /Users/apple/Documents/Antigravity/memes/
  2. STRICT < 8.0 SECONDS LIMIT (NO EXCEPTIONS):
     - Target: 2.5s - 7.5s
     - Hard ceiling: 7.9s
     - ANY request >= 8.0s is HARD-BLOCKED with exit code 2.
  3. Clean Framing for Screen-Recorded Memes:
     - Strips browser bars, Windows taskbars, YouTube player HUDs, and black letterbox bars.
  4. Normalizes audio loudness to -14 LUFS (48000 Hz stereo) and video to 30 fps yuv420p.
"""
import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

HARD_MAX_SEC = 7.9
MEMES_DIR = Path(os.environ.get("VALAI_MEMES_DIR", "/Users/apple/Documents/Antigravity/memes"))


def ffprobe_info(path: Path) -> dict:
    cmd = [
        "ffprobe", "-v", "error", "-show_entries",
        "format=duration:stream=codec_type,width,height",
        "-of", "json", str(path),
    ]
    return json.loads(subprocess.check_output(cmd, text=True))


def detect_crop(path: Path, start: float, duration: float) -> str | None:
    cmd = [
        "ffmpeg", "-ss", f"{start:.3f}", "-t", f"{min(duration, 3.0):.3f}",
        "-i", str(path), "-vf", "cropdetect=24:16:0", "-f", "null", "-",
    ]
    proc = subprocess.run(cmd, stderr=subprocess.PIPE, stdout=subprocess.DEVNULL, text=True)
    matches = re.findall(r"crop=(\d+:\d+:\d+:\d+)", proc.stderr)
    return matches[-1] if matches else None


def main() -> int:
    ap = argparse.ArgumentParser(description="Trim & clean-frame a Valai World meme strictly under 8.0 seconds.")
    ap.add_argument("--input", "-i", required=True, help="Meme filename (in memes dir) or absolute path")
    ap.add_argument("--start", "-s", type=float, default=0.0, help="Start timestamp in seconds (default: 0.0)")
    ap.add_argument("--duration", "-d", type=float, required=True, help="Trimmed duration in seconds (MUST be < 8.0, max 7.9)")
    ap.add_argument("--out", "-o", required=True, help="Output clean meme MP4 path")
    ap.add_argument("--aspect", choices=["9x16", "16x9"], default="9x16", help="Target aspect ratio (default: 9x16)")
    ap.add_argument("--resolution", default=None, help="Target WxH (default: 720x1280 for 9x16, 1920x1080 for 16x9)")
    ap.add_argument("--fit", choices=["blurpad", "cover"], default="blurpad",
                    help="How to frame landscape memes into 9:16: blurpad (preserves full punchline, default) or cover")
    ap.add_argument("--crop", default=None, help="Explicit FFmpeg crop=W:H:X:Y (overrides auto HUD crop)")
    ap.add_argument("--no-hud-crop", action="store_true", help="Disable automatic browser/taskbar HUD crop on Screen Recordings")
    ap.add_argument("--fps", type=int, default=30, help="Output fps (default: 30)")
    ap.add_argument("--list", action="store_true", help="List ready (<8s) and trim-required memes in catalog")
    args = ap.parse_args()

    # 1. STRICT < 8.0s COPYRIGHT-STRIKE ENFORCEMENT
    if args.duration <= 0.2:
        print(f"ERROR: Duration {args.duration}s is too short (minimum 0.3s).", file=sys.stderr)
        return 2
    if args.duration >= 8.0 or args.duration > HARD_MAX_SEC:
        print(
            f"BLOCKED (COPYRIGHT SAFETY): Requested meme duration {args.duration:.2f}s violates "
            f"Valai World's STRICT < 8.0s rule (hard ceiling: {HARD_MAX_SEC}s, target: 2.5s-7.5s).\n"
            f"Re-run with --duration <= {HARD_MAX_SEC}.",
            file=sys.stderr,
        )
        return 2

    inp = Path(args.input)
    if not inp.exists():
        candidate = MEMES_DIR / args.input
        if candidate.exists():
            inp = candidate
        else:
            print(f"ERROR: Meme file not found: {args.input} (also checked {MEMES_DIR})", file=sys.stderr)
            return 2

    info = ffprobe_info(inp)
    src_dur = float(info["format"]["duration"])
    v_stream = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    if not v_stream:
        print("ERROR: No video stream in meme file.", file=sys.stderr)
        return 2
    src_w, src_h = int(v_stream["width"]), int(v_stream["height"])
    has_audio = any(s["codec_type"] == "audio" for s in info["streams"])

    eff_dur = min(args.duration, max(0.3, src_dur - args.start), HARD_MAX_SEC)
    if eff_dur >= 8.0:
        eff_dur = HARD_MAX_SEC

    res_key = (args.resolution or ("720x1280" if args.aspect == "9x16" else "1920x1080")).lower()
    W, H = map(int, res_key.split("x"))

    # Determine clean crop for screen recordings (strips Windows taskbar, browser bar, YouTube HUD)
    crop_filter = None
    if args.crop:
        crop_filter = f"crop={args.crop}"
    elif not args.no_hud_crop and ("screen recording" in inp.name.lower() or (src_w >= 1800 and src_h >= 1000)):
        detected = detect_crop(inp, args.start, eff_dur)
        if detected:
            cw, ch, cx, cy = map(int, detected.split(":"))
            # Trim extra safe inset (top 11% browser bar, bottom 9% taskbar/YouTube scrub bar) if full desktop capture
            if ch >= int(src_h * 0.94):
                top_cut = int(src_h * 0.11)
                bot_cut = int(src_h * 0.09)
                cw = src_w
                ch = (src_h - top_cut - bot_cut) // 2 * 2
                cx = 0
                cy = top_cut
            crop_filter = f"crop={cw}:{ch}:{cx}:{cy}"

    pre = f"{crop_filter}," if crop_filter else ""

    if args.fit == "cover":
        vf = (
            f"[0:v]{pre}scale={W}:{H}:force_original_aspect_ratio=increase,"
            f"crop={W}:{H},fps={args.fps},setsar=1,format=yuv420p[vout]"
        )
    else:
        # Blurpad: preserves full reaction facial expressions without cutting off side characters
        vf = (
            f"[0:v]{pre}split=2[bg_in][fg_in];"
            f"[bg_in]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
            f"gblur=sigma=24,eq=brightness=-0.12[bg];"
            f"[fg_in]scale={W}:{H}:force_original_aspect_ratio=decrease[fg];"
            f"[bg][fg]overlay=(W-w)/2:(H-h)/2,fps={args.fps},setsar=1,format=yuv420p[vout]"
        )

    outp = Path(args.out).resolve()
    outp.parent.mkdir(parents=True, exist_ok=True)

    cmd = ["ffmpeg", "-y", "-ss", f"{args.start:.3f}", "-t", f"{eff_dur:.3f}", "-i", str(inp)]
    if has_audio:
        af = "[0:a]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-14:TP=-1.2:LRA=11[aout]"
        cmd += ["-filter_complex", f"{vf};{af}", "-map", "[vout]", "-map", "[aout]"]
    else:
        af = f"anullsrc=r=48000:cl=stereo:d={eff_dur:.3f}[aout]"
        cmd += ["-filter_complex", f"{vf};{af}", "-map", "[vout]", "-map", "[aout]"]

    cmd += [
        "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", "-r", str(args.fps),
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        "-movflags", "+faststart", str(outp),
    ]

    print(f"Valai Meme Prep (Copyright-Safe < 8.0s):")
    print(f"  Source   : {inp.name} ({src_w}x{src_h}, raw {src_dur:.2f}s)")
    print(f"  Trimmed  : start={args.start:.2f}s, duration={eff_dur:.2f}s (PASS < 8.0s limit)")
    print(f"  Framing  : {crop_filter or 'native'} -> {W}x{H} ({args.fit}) @ {args.fps} fps, -14 LUFS")

    res = subprocess.run(cmd)
    if res.returncode != 0:
        return res.returncode

    print(f"  DONE: {outp}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
