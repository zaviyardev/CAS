#!/usr/bin/env python3
"""Check a video for repeated or static visuals (one frame or scene shown over and over).

Usage: python frame_variety_check.py VIDEO [--fps 2] [--min-scenes 3] [--max-static 4]
                                     [--distinct 12] [--static 3] [--json]

Needs FFmpeg on PATH and Pillow (pip install pillow). Samples frames, builds a tiny
colour signature per frame, then reports:
  - distinct looks (clusters of visually different frames)
  - longest static run in seconds (nearly identical consecutive frames)
Exit code 1 if distinct looks < --min-scenes or longest static run > --max-static.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile


def main():
    p = argparse.ArgumentParser()
    p.add_argument("video")
    p.add_argument("--fps", type=float, default=2.0)
    p.add_argument("--min-scenes", type=int, default=3)
    p.add_argument("--max-static", type=float, default=4.0)
    p.add_argument("--distinct", type=float, default=12.0, help="mean abs difference (0-255) to count as a different look")
    p.add_argument("--static", type=float, default=3.0, help="mean abs difference below which frames count as identical")
    p.add_argument("--json", action="store_true")
    a = p.parse_args()

    if not shutil.which("ffmpeg"):
        print("ffmpeg not found on PATH. Install it (with the user's approval) and retry.", file=sys.stderr)
        sys.exit(3)
    try:
        from PIL import Image
    except ImportError:
        print("Pillow missing. Ask the user to approve: pip install pillow", file=sys.stderr)
        sys.exit(3)
    if not os.path.isfile(a.video):
        print(f"File not found: {a.video}", file=sys.stderr)
        sys.exit(2)

    tmp = tempfile.mkdtemp(prefix="cas_frames_")
    try:
        cmd = ["ffmpeg", "-v", "error", "-i", a.video, "-vf", f"fps={a.fps},scale=64:-1",
               os.path.join(tmp, "f_%05d.png")]
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode != 0:
            print(r.stderr.strip(), file=sys.stderr)
            sys.exit(3)
        files = sorted(f for f in os.listdir(tmp) if f.endswith(".png"))
        if len(files) < 2:
            print("Not enough frames sampled (video too short?).", file=sys.stderr)
            sys.exit(3)

        sigs = []
        for f in files:
            im = Image.open(os.path.join(tmp, f)).convert("RGB").resize((16, 16))
            sigs.append(list(im.tobytes()))

        def dist(x, y):
            return sum(abs(i - j) for i, j in zip(x, y)) / len(x)

        reps = []
        for s in sigs:
            if all(dist(s, r) > a.distinct for r in reps):
                reps.append(s)

        longest = run = 1
        for i in range(1, len(sigs)):
            if dist(sigs[i], sigs[i - 1]) < a.static:
                run += 1
                longest = max(longest, run)
            else:
                run = 1
        longest_s = round(longest / a.fps, 1)
        static_pairs = sum(1 for i in range(1, len(sigs)) if dist(sigs[i], sigs[i - 1]) < a.static)
        result = {
            "frames_sampled": len(sigs),
            "duration_s_approx": round(len(sigs) / a.fps, 1),
            "distinct_looks": len(reps),
            "longest_static_run_s": longest_s,
            "static_share_pct": round(100 * static_pairs / (len(sigs) - 1), 1),
            "min_scenes_required": a.min_scenes,
            "max_static_allowed_s": a.max_static,
        }
        problems = []
        if len(reps) < a.min_scenes:
            problems.append(f"only {len(reps)} distinct look(s); need at least {a.min_scenes}")
        if longest_s > a.max_static:
            problems.append(f"a near-static visual lasts {longest_s}s (max {a.max_static}s)")
        result["verdict"] = "PASS" if not problems else "FAIL"
        result["problems"] = problems
        if a.json:
            print(json.dumps(result, indent=2))
        else:
            for k, v in result.items():
                if k != "problems":
                    print(f"{k}: {v}")
            for pr in problems:
                print(f"PROBLEM: {pr}")
        sys.exit(0 if not problems else 1)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
