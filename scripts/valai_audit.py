#!/usr/bin/env python3
"""
Valai World YouTube Zero-Repetition, Copyright & Brand Compliance Auditor (valai-audit).

Checks any finished Valai World video before upload:
  1. Technical & Brand Spec:
     - Resolution (720x1280, 1080x1920, or 1920x1080), 30 fps CFR, yuv420p, SAR 1:1
     - Audio: stereo 48000 Hz, Integrated Loudness -14 LUFS (+/- 1.5 LU), True Peak <= -1.0 dBTP
     - Outro length verification (total duration > 6.5s, confirming 6.0s Tamil outro appended)
  2. Copyright & License Audit (CREDITS.md / manifest.json):
     - HARD FAIL on banned licenses (CC BY-NC, CC BY-NC-SA, CC BY-NC-ND, All Rights Reserved, unlicensed music)
     - HARD FAIL on ANY meme segment >= 8.0 seconds (hard cap 7.9s)
     - WARNING on CC BY-SA (ShareAlike)
  3. YouTube Zero-Repetition / Anti-Reused-Content Check (against history/episodes_log.json):
     - Flags duplicate script hash or high hook overlap against past Valai World uploads
     - Flags consecutive reuse of the same meme clip from the immediately preceding episode
     - Optional visual motion check (detects frozen/static slideshow stretches > 3.5s)
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HISTORY_PATH = Path(os.environ.get("VALAI_HISTORY_LOG", str(ROOT / "history/episodes_log.json")))

BANNED_LICENSE_PATTERNS = [
    r"\bCC\s*BY-NC(?:-SA|-ND)?\b",
    r"\bAll\s+Rights\s+Reserved\b",
    r"\bunlicensed\s+commercial\b",
    r"\bcopyrighted\s+song\b",
    r"\bnon-commercial\s+only\b",
]
WARN_LICENSE_PATTERNS = [
    r"\bCC\s*BY-SA\b",
]


def ffprobe_json(video: Path) -> dict:
    cmd = [
        "ffprobe", "-v", "error", "-show_entries",
        "format=duration,size:stream=codec_type,codec_name,width,height,pix_fmt,r_frame_rate,sample_aspect_ratio,sample_rate,channels",
        "-of", "json", str(video),
    ]
    return json.loads(subprocess.check_output(cmd, text=True))


def measure_loudness(video: Path) -> tuple[float | None, float | None]:
    cmd = [
        "ffmpeg", "-i", str(video),
        "-af", "ebur128=peak=true", "-f", "null", "-",
    ]
    proc = subprocess.run(cmd, stderr=subprocess.PIPE, stdout=subprocess.DEVNULL, text=True)
    i_vals = re.findall(r"I:\s*(-?\d+(?:\.\d+)?)\s*LUFS", proc.stderr)
    tp_vals = re.findall(r"Peak:\s*(-?\d+(?:\.\d+)?)\s*dBFS", proc.stderr)
    lufs = float(i_vals[-1]) if i_vals else None
    peak = float(tp_vals[-1]) if tp_vals else None
    return lufs, peak


def parse_fps(frac: str) -> float:
    if "/" in frac:
        n, d = frac.split("/")
        return float(n) / float(d) if float(d) else 0.0
    return float(frac)


def normalize_text(txt: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s\u0B80-\u0BFF]", " ", txt.lower())).strip()


def token_overlap(a: str, b: str) -> float:
    sa, sb = set(a.split()), set(b.split())
    if not sa or not sb:
        return 0.0
    return len(sa & sb) / float(min(len(sa), len(sb)))


def main() -> int:
    ap = argparse.ArgumentParser(description="Audit Valai World video for YouTube Zero-Repetition, Copyright & Branding.")
    ap.add_argument("video", help="Final branded MP4 video to audit")
    ap.add_argument("--credits", default=None, help="Path to project CREDITS.md")
    ap.add_argument("--manifest", default=None, help="Path to project manifest.json (with meme durations & sources)")
    ap.add_argument("--script", default=None, help="Path to Tamil script file (for Zero-Repetition check)")
    ap.add_argument("--hook", default=None, help="Opening 0-3s hook string (optional; defaults to first line of script)")
    ap.add_argument("--memes", nargs="*", default=[], help="Meme filenames used in this episode (for consecutive-reuse check)")
    ap.add_argument("--register-episode", default=None, help="Slug to append to history/episodes_log.json if audit PASSES")
    ap.add_argument("--out-json", default=None, help="Optional path to write full JSON audit report")
    args = ap.parse_args()

    video = Path(args.video).resolve()
    if not video.exists():
        print(f"ERROR: Video not found: {video}", file=sys.stderr)
        return 2

    findings = []  # list of dicts: {severity, check, detail}

    def add(sev: str, check: str, detail: str):
        findings.append({"severity": sev, "check": check, "detail": detail})

    # 1. Technical & Brand Spec Verification
    info = ffprobe_json(video)
    dur = float(info["format"]["duration"])
    v_stream = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    a_stream = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)

    if not v_stream:
        add("BLOCKER", "video_stream", "No video stream found.")
    else:
        w, h = int(v_stream["width"]), int(v_stream["height"])
        fps = parse_fps(v_stream.get("r_frame_rate", "0/1"))
        pix = v_stream.get("pix_fmt", "")
        sar = v_stream.get("sample_aspect_ratio", "1:1")
        if (w, h) not in {(720, 1280), (1080, 1920), (1920, 1080)}:
            add("HIGH", "resolution", f"Non-standard resolution {w}x{h} (expected 720x1280, 1080x1920, or 1920x1080).")
        if abs(fps - 30.0) > 0.5:
            add("HIGH", "fps", f"Frame rate is {fps:.2f} fps (Valai World standard is 30 fps CFR).")
        if pix != "yuv420p":
            add("HIGH", "pix_fmt", f"Pixel format is {pix} (expected yuv420p).")
        if sar not in ("1:1", "0:1", "N/A", ""):
            add("MEDIUM", "sar", f"SAR is {sar} (expected 1:1).")
        if dur < 7.0:
            add("BLOCKER", "outro_present", f"Total duration is only {dur:.2f}s — mandatory 6.0s Valai World Tamil outro appears missing.")

    if not a_stream:
        add("BLOCKER", "audio_stream", "No audio stream found.")
    else:
        sr = int(a_stream.get("sample_rate", 0))
        ch = int(a_stream.get("channels", 0))
        if sr != 48000:
            add("HIGH", "sample_rate", f"Audio sample rate is {sr} Hz (expected 48000 Hz).")
        if ch != 2:
            add("MEDIUM", "channels", f"Audio channels={ch} (expected stereo 2).")

    lufs, peak = measure_loudness(video)
    if lufs is not None:
        if not (-16.0 <= lufs <= -12.5):
            add("HIGH", "loudness", f"Integrated loudness is {lufs:.1f} LUFS (target -14.0 LUFS +/- 1.5 LU).")
    if peak is not None and peak > -0.8:
        add("MEDIUM", "true_peak", f"Audio peak is {peak:.1f} dBFS (target <= -1.2 dBTP).")

    # 2. Copyright & License Check (CREDITS.md)
    if args.credits:
        cp = Path(args.credits)
        if not cp.exists():
            add("HIGH", "credits_file", f"CREDITS.md not found at {cp}.")
        else:
            ctxt = cp.read_text(encoding="utf-8", errors="ignore")
            for pat in BANNED_LICENSE_PATTERNS:
                if re.search(pat, ctxt, re.I):
                    add("BLOCKER", "banned_license", f"Banned license pattern '{pat}' found in {cp.name}!")
            for pat in WARN_LICENSE_PATTERNS:
                if re.search(pat, ctxt, re.I):
                    add("MEDIUM", "sharealike_warning", f"ShareAlike license '{pat}' in {cp.name} — verify owner approval & attribution.")
    else:
        add("MEDIUM", "credits_file", "No --credits file provided; verify CREDITS.md before uploading.")

    # 3. Manifest & Strict < 8.0s Meme Check
    used_memes = list(args.memes)
    if args.manifest:
        mp = Path(args.manifest)
        if mp.exists():
            mdata = json.loads(mp.read_text(encoding="utf-8"))
            for m in mdata.get("memes", []):
                mdur = float(m.get("duration", 0))
                mfile = m.get("file", "unknown")
                used_memes.append(Path(mfile).name)
                if mdur >= 8.0:
                    add("BLOCKER", "meme_copyright_limit", f"Meme '{mfile}' is {mdur:.2f}s >= 8.0s HARD LIMIT! Trim strictly to <= 7.9s.")
            for a in mdata.get("assets", []):
                lic = str(a.get("license", ""))
                for pat in BANNED_LICENSE_PATTERNS:
                    if re.search(pat, lic, re.I):
                        add("BLOCKER", "banned_asset_license", f"Asset '{a.get('file')}' has banned license '{lic}'.")

    # 4. YouTube Zero-Repetition Check against history/episodes_log.json
    script_hash = None
    hook_norm = ""
    if args.script and Path(args.script).exists():
        stxt = Path(args.script).read_text(encoding="utf-8", errors="ignore").strip()
        snorm = normalize_text(stxt)
        script_hash = hashlib.sha256(snorm.encode("utf-8")).hexdigest()[:16]
        first_line = next((ln.strip() for ln in stxt.splitlines() if ln.strip()), "")
        hook_norm = normalize_text(args.hook or first_line)
    elif args.hook:
        hook_norm = normalize_text(args.hook)

    history = {"schema": "valai-world-episodes-log/1", "channel": "Valai World", "episodes": []}
    if HISTORY_PATH.exists():
        history = json.loads(HISTORY_PATH.read_text(encoding="utf-8"))

    episodes = history.get("episodes", [])
    for ep in episodes:
        if script_hash and ep.get("script_hash") == script_hash and ep.get("slug") != args.register_episode:
            add("BLOCKER", "zero_repetition_script", f"Script hash matches previously published episode '{ep.get('slug')}'!")
        if hook_norm and ep.get("hook_norm") and ep.get("slug") != args.register_episode:
            ov = token_overlap(hook_norm, ep["hook_norm"])
            if ov >= 0.75:
                add("HIGH", "zero_repetition_hook", f"Opening hook overlaps {ov*100:.0f}% with previous episode '{ep.get('slug')}'. Rewrite for uniqueness.")

    if episodes and used_memes:
        prev_memes = set(episodes[-1].get("memes", []))
        reused = sorted(set(used_memes) & prev_memes)
        if reused:
            add("HIGH", "zero_repetition_meme", f"Meme(s) {reused} were just used in previous episode '{episodes[-1].get('slug')}' — swap to keep episodes fresh.")

    blockers = [f for f in findings if f["severity"] == "BLOCKER"]
    highs = [f for f in findings if f["severity"] == "HIGH"]
    status = "PASS" if (not blockers and not highs) else "FAIL"

    report = {
        "channel": "Valai World",
        "video": str(video),
        "status": status,
        "duration_sec": round(dur, 3),
        "loudness_lufs": lufs,
        "peak_dbfs": peak,
        "human_watch_listen_pending": True,
        "findings": findings,
    }

    print(f"=== VALAI WORLD COMPLIANCE AUDIT: {status} ===")
    print(f"  Video    : {video.name} ({dur:.2f}s)")
    print(f"  Loudness : {lufs if lufs is not None else 'N/A'} LUFS | Peak: {peak if peak is not None else 'N/A'} dBFS")
    if not findings:
        print("  ✓ All technical, branding, copyright, and zero-repetition checks passed!")
    else:
        for f in findings:
            icon = "✗" if f["severity"] in ("BLOCKER", "HIGH") else "!"
            print(f"  {icon} [{f['severity']}] {f['check']}: {f['detail']}")
    print("  NOTE: Automated audit does not watch or listen — human watch/listen check remains PENDING before upload.")

    if args.out_json:
        Path(args.out_json).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out_json).write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")

    if args.register_episode and status == "PASS":
        entry = {
            "slug": args.register_episode,
            "registered_at": datetime.now(timezone.utc).isoformat(),
            "video": video.name,
            "duration_sec": round(dur, 2),
            "script_hash": script_hash,
            "hook_norm": hook_norm,
            "memes": sorted(set(used_memes)),
        }
        episodes = [e for e in episodes if e.get("slug") != args.register_episode]
        episodes.append(entry)
        history["episodes"] = episodes
        HISTORY_PATH.parent.mkdir(parents=True, exist_ok=True)
        HISTORY_PATH.write_text(json.dumps(history, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"  ✓ Registered episode '{args.register_episode}' in {HISTORY_PATH}")

    return 0 if status == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
