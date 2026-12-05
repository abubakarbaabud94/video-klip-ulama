#!/bin/bash
# urutan tayang: no:folder
FF=ffmpeg
P="C:/Users/abuba/Downloads/Aplikasi/Video-Kit-Mac/Video-Kit-Mac/projects"
H="C:/Users/abuba/Downloads/Aplikasi/Video-Kit-Mac/Video-Kit-Mac/_hosting/video-klip-ulama"
for item in "$@"; do
  n=${item%%:*}; d=${item#*:}
  src=$(ls $P/$d/output/FINAL_*.mp4 | sort | tail -1)
  slug=$(echo $d | sed -E 's/^2026-12_ku-[0-9]+-//; s/_(codex|deepseek|claude)$//')
  out=$H/ku-$(printf %02d $n)-$slug.mp4
  [ -f "$out" ] && continue
  "$FF" -v error -y -i "$src" -c:v libx264 -preset medium -crf 23 -maxrate 3500k -bufsize 7000k -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart "$out" && echo "OK $out $(du -m "$out"|cut -f1)MB"
done
