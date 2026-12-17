#!/usr/bin/env python3
"""Capture rolling segment batches from a live Kick/Twitch/YouTube stream."""
import argparse, pathlib, subprocess

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", required=True, help="Live stream URL (Kick, Twitch, YouTube)")
    ap.add_argument("--chunk-minutes", type=int, default=10, help="Minutes per rolling batch")
    ap.add_argument("--out-dir", default="./batches", help="Output directory")
    args = ap.parse_args()
    out = pathlib.Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    stream_url = subprocess.check_output(["yt-dlp", "-g", "-f", "best[height<=1080]", args.url]).decode().splitlines()[0]
    subprocess.run([
        "ffmpeg", "-i", stream_url, "-c", "copy",
        "-f", "segment", "-segment_time", str(args.chunk_minutes * 60),
        "-reset_timestamps", "1", str(out / "batch_%03d.mp4")
    ], check=True)

if __name__ == "__main__":
    main()
