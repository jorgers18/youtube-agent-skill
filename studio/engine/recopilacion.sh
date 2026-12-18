#!/usr/bin/env bash
# Une varios Shorts (out/video.mp4) en un vídeo largo vertical.
# Uso: studio/engine/recopilacion.sh salida.mp4 carpeta1 carpeta2 ...
set -euo pipefail
out="$1"; shift
args=(); filt=""; i=0
for d in "$@"; do
  args+=(-i "$d/out/video.mp4")
  filt+="[$i:v]scale=1080:1920,fps=30,setsar=1,format=yuv420p[v$i];[$i:a]aresample=44100,aformat=channel_layouts=stereo[a$i];"
  i=$((i+1))
done
for ((k=0;k<i;k++)); do filt+="[v$k][a$k]"; done
filt+="concat=n=$i:v=1:a=1[v][a]"
ffmpeg -y -loglevel error "${args[@]}" -filter_complex "$filt" -map "[v]" -map "[a]" \
  -c:v libx264 -preset veryfast -crf 23 -c:a aac -b:a 160k -movflags +faststart "$out"
echo "OK $out $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$out" | cut -d. -f1)s"
