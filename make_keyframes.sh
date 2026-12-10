#!/bin/sh
# Make keyframes.jpg from video.mp4 with EXACTLY the commands in the
# kit's RULES.txt (ffmpeg + ffprobe + awk). Run from the repo root.
# Produces one 1004x886 JPEG: 8 stills in time order, 4 across and
# 2 down, each fitted inside 248x441 on black.
set -e
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 video.mp4)
for i in 0 1 2 3 4 5 6 7; do
  T=$(awk -v i=$i -v d="$D" 'BEGIN { printf "%.3f", (i + 0.5) * d / 8 }')
  ffmpeg -v error -y -ss "$T" -i video.mp4 -frames:v 1 \
    -vf "scale=248:441:force_original_aspect_ratio=decrease,pad=248:441:(ow-iw)/2:(oh-ih)/2:black" still-$i.png
done
ffmpeg -v error -y -i still-%d.png -vf "tile=4x2:padding=4:color=black" -frames:v 1 -q:v 3 keyframes.jpg
rm -f still-*.png
ls -l keyframes.jpg
ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=p=0 keyframes.jpg
