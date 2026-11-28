#!/usr/bin/env bash
# Regenerates sogoba-bande-demo-9x16.mp4 (15 s, silent: music added on TikTok). clips/ is extracted from the other projects' MP4s (see README in chat).
set -euo pipefail
cd "$(dirname "$0")"
TMP=${TMP_DIR:-$(mktemp -d)}
DUR=15 SIZE=1080x1920 node render.js frames "$TMP/frames" 60 4
ffmpeg -y -framerate 60 -i "$TMP/frames/f%05d.jpg" -f lavfi -i anullsrc=r=44100:cl=stereo -vf "tmix=frames=2,fps=30,format=yuv420p" \
  -c:v libx264 -preset slow -crf 18 -profile:v high -movflags +faststart -c:a aac -b:a 128k -shortest sogoba-bande-demo-9x16.mp4
python3 mix_sfx.py "$TMP/sfx.wav"
ffmpeg -y -framerate 60 -i "$TMP/frames/f%05d.jpg" -i "$TMP/sfx.wav" -vf "tmix=frames=2,fps=30,format=yuv420p" -af "loudnorm=I=-16:TP=-1.5:LRA=11" -ar 44100 -c:v libx264 -preset slow -crf 18 -profile:v high -movflags +faststart -c:a aac -b:a 192k -shortest sogoba-bande-demo-9x16-sfx.mp4
