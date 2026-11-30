#!/usr/bin/env bash
# Conseil « 5 astuces photo produit au téléphone » (37,5 s, 9:16) : style plat et lumineux + voix ElevenLabs Dahlia + effets sonores pro réutilisés.
set -euo pipefail
cd "$(dirname "$0")"
TMP=${TMP_DIR:-$(mktemp -d)}
DUR=37.5 SIZE=1080x1920 node render.js frames "$TMP/frames" 60 4
ffmpeg -y -i assets/voiceover.mp3 -af "adelay=300|300,highpass=f=80,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,apad" -t 37.5 -ar 44100 -ac 2 "$TMP/voice.wav"
python3 mix.py "$TMP/voice.wav" "$TMP/mix.wav"
ffmpeg -y -framerate 60 -i "$TMP/frames/f%05d.jpg" -i "$TMP/mix.wav" -vf "tmix=frames=2,fps=30,format=yuv420p" \
  -af "loudnorm=I=-15:TP=-1.5:LRA=11" -ar 44100 -c:v libx264 -preset slow -crf 18 -profile:v high -movflags +faststart -c:a aac -b:a 192k -shortest conseil-photo-produit-9x16.mp4
