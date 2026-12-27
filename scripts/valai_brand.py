#!/usr/bin/env python3
"""
Valai World Mandatory Branding & Outro Pipeline (valai-brand).

Applies Valai World's universal channel branding to any rendered video:
  1. Overlays brand/logo_watermark.png on the TOP-RIGHT corner of MAIN CONTENT ONLY
     (720x1280: width 150px, x=W-w-24, y=28, opacity 0.88, subtle dark drop-shadow;
      proportionally scaled for 1080x1920 and 1920x1080).
  2. NEVER double-overlays the watermark onto the appended outro clip.
  3. Cleanly appends normalized official Tamil outro:
     - 9:16 -> brand/Tamil_Outro_9x16.mp4
     - 16:9 -> brand/Tamil_Outro_16x9.mp4
     Normalized to 30 fps CFR, target resolution, yuv420p, SAR 1:1, stereo 48000 Hz,
     -14 LUFS with a smooth 0.30s pop-free audio transition envelope (0.15s out + 0.15s in).
  4. Encodes libx264 crf 17 yuv420p +faststart.
"""
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BRAND_DIR = Path(os.environ.get("VALAI_BRAND_DIR", str(ROOT / "brand")))
SPEC_PATH = BRAND_DIR / "BRAND_SPEC.json"


def ffprobe_info(path: Path) -> dict:
    cmd = [
        "ffprobe", "-v", "error", "-show_entries",
        "format=duration:stream=codec_type,width,height,r_frame_rate,sample_rate",
        "-of", "json", str(path),
    ]
    out = subprocess.check_output(cmd, text=True)
    return json.loads(out)


def has_audio(info: dict) -> bool:
    return any(s.get("codec_type") == "audio" for s in info.get("streams", []))


def main() -> int:
    spec = json.loads(SPEC_PATH.read_text(encoding="utf-8"))

    ap = argparse.ArgumentParser(description="Apply Valai World watermark (main only) + normalized official Tamil outro.")
    ap.add_argument("--input", "-i", required=True, help="Input unbranded main video file")
    ap.add_argument("--output", "-o", required=True, help="Output branded Valai World MP4 file")
    ap.add_argument("--aspect", choices=["9x16", "16x9"], default="9x16", help="Target aspect ratio (default: 9x16)")
    ap.add_argument("--resolution", default=None, help="Target WxH (default: 720x1280 for 9x16, 1920x1080 for 16x9)")
    ap.add_argument("--fps", type=int, default=30, help="Output CFR frame rate (default: 30)")
    ap.add_argument("--crf", type=int, default=17, help="H.264 CRF quality (default: 17)")
    ap.add_argument("--dry-run", action="store_true", help="Print FFmpeg command without executing")
    args = ap.parse_args()

    inp = Path(args.input).resolve()
    outp = Path(args.output).resolve()
    if not inp.exists():
        print(f"ERROR: Input video not found: {inp}", file=sys.stderr)
        return 2

    if args.resolution:
        res_key = args.resolution.lower()
    else:
        res_key = "720x1280" if args.aspect == "9x16" else "1920x1080"

    w_str, h_str = res_key.split("x")
    W, H = int(w_str), int(h_str)

    watermark = BRAND_DIR / "logo_watermark.png"
    outro_rel = spec["outro"]["vertical_9x16"] if args.aspect == "9x16" else spec["outro"]["horizontal_16x9"]
    outro = ROOT / outro_rel
    if not outro.exists():
        outro = BRAND_DIR / Path(outro_rel).name

    for req_file, label in [(watermark, "Watermark"), (outro, "Official Tamil Outro")]:
        if not req_file.exists():
            print(f"ERROR: {label} missing at {req_file}", file=sys.stderr)
            return 2

    # Determine watermark placement
    wm_spec = spec["watermark"]
    if res_key in wm_spec["placement"]:
        pl = wm_spec["placement"][res_key]
        wm_w, margin_r, margin_t = pl["width"], pl["margin_right"], pl["margin_top"]
    else:
        scale_ref = W / (720.0 if args.aspect == "9x16" else 1920.0)
        base = wm_spec["placement"]["720x1280" if args.aspect == "9x16" else "1920x1080"]
        wm_w = max(80, int(round(base["width"] * scale_ref)))
        margin_r = max(12, int(round(base["margin_right"] * scale_ref)))
        margin_t = max(12, int(round(base["margin_top"] * scale_ref)))

    wm_op = float(wm_spec.get("opacity", 0.88))
    sh = wm_spec.get("drop_shadow", {})
    sh_dx = int(sh.get("offset_x", 2))
    sh_dy = int(sh.get("offset_y", 2))
    sh_alpha = float(sh.get("alpha", 0.45))

    in_info = ffprobe_info(inp)
    main_dur = float(in_info["format"]["duration"])
    main_has_audio = has_audio(in_info)

    outro_info = ffprobe_info(outro)
    outro_has_audio = has_audio(outro_info)

    # Smooth 0.30s audio transition envelope (0.15s tail fade-out + 0.15s outro fade-in)
    # Keeps 100% exact A/V sync and preserves the entire 6.0s outro animation.
    fade_half = 0.15
    fade_out_start = max(0.0, main_dur - fade_half)

    # Video filter graph:
    # - Main video scaled/padded cleanly to WxH, fps=args.fps, setsar=1, yuv420p
    # - Watermark scaled to wm_w, split into dark drop-shadow + foreground at opacity wm_op
    # - Overlaid on MAIN CONTENT ONLY (top-right)
    # - Outro normalized to WxH, fps=args.fps, setsar=1, yuv420p (NO watermark)
    # - Concatenated cleanly
    v_filters = [
        f"[0:v]scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:black,"
        f"fps={args.fps},setsar=1,format=rgba[main_base]",
        f"[1:v]scale={wm_w}:-1:flags=lanczos,format=rgba,split=2[wm_fg_raw][wm_sh_raw]",
        f"[wm_sh_raw]colorchannelmixer=rr=0:gg=0:bb=0:aa={sh_alpha}[wm_sh]",
        f"[wm_fg_raw]colorchannelmixer=aa={wm_op}[wm_fg]",
        f"[main_base][wm_sh]overlay=x=W-w-{margin_r}+{sh_dx}:y={margin_t}+{sh_dy}:format=auto[main_sh]",
        f"[main_sh][wm_fg]overlay=x=W-w-{margin_r}:y={margin_t}:format=auto,format=yuv420p[v_main]",
        f"[2:v]scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:black,"
        f"fps={args.fps},setsar=1,format=yuv420p[v_outro]",
    ]

    if main_has_audio:
        a_main = (
            f"[0:a]aresample=48000,aformat=channel_layouts=stereo,"
            f"loudnorm=I=-14:TP=-1.2:LRA=11,"
            f"afade=t=out:st={fade_out_start:.3f}:d={fade_half:.2f}[a_main]"
        )
    else:
        a_main = f"anullsrc=r=48000:cl=stereo:d={main_dur:.3f}[a_main]"

    if outro_has_audio:
        a_outro = (
            f"[2:a]aresample=48000,aformat=channel_layouts=stereo,"
            f"loudnorm=I=-14:TP=-1.2:LRA=11,"
            f"afade=t=in:st=0:d={fade_half:.2f}[a_outro]"
        )
    else:
        outro_dur = float(outro_info["format"]["duration"])
        a_outro = f"anullsrc=r=48000:cl=stereo:d={outro_dur:.3f}[a_outro]"

    concat_f = "[v_main][a_main][v_outro][a_outro]concat=n=2:v=1:a=1[v_out][a_out]"
    filter_complex = ";".join(v_filters + [a_main, a_outro, concat_f])

    outp.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        "ffmpeg", "-y",
        "-i", str(inp),
        "-i", str(watermark),
        "-i", str(outro),
        "-filter_complex", filter_complex,
        "-map", "[v_out]", "-map", "[a_out]",
        "-c:v", "libx264", "-crf", str(args.crf), "-preset", "medium",
        "-pix_fmt", "yuv420p", "-r", str(args.fps),
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        "-movflags", "+faststart",
        str(outp),
    ]

    print(f"Valai Brand Pipeline -> {outp.name}")
    print(f"  Main content : {inp.name} ({main_dur:.2f}s) + top-right watermark ({wm_w}px, opacity {wm_op})")
    print(f"  Outro        : {outro.name} (NO double watermark, normalized to {W}x{H} @ {args.fps} fps, -14 LUFS)")

    if args.dry_run:
        print("DRY RUN:", " ".join(cmd))
        return 0

    res = subprocess.run(cmd)
    if res.returncode != 0:
        print("ERROR: FFmpeg branding pass failed.", file=sys.stderr)
        return res.returncode

    final_info = ffprobe_info(outp)
    final_dur = float(final_info["format"]["duration"])
    print(f"  DONE: {outp} ({final_dur:.2f}s, {W}x{H} @ {args.fps} fps)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
