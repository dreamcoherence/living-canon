#!/bin/bash
# hookburn.sh in.mp4 hook.png SECONDS TOP out.mp4
# Burns a hook PNG (from hook.py) for the opening SECONDS at y TOP
# (330 one line, 300 two lines), scaled 0.2867, with a 0.3 s fade out.
# Use this at the final encode instead of a Riverside overlay, so the hook
# lands inside the Instagram 4:5 feed crop (y 285-1635) every time.
in=$1; png=$2; s=$3; top=$4; out=$5
ffmpeg -v error -y -i "$in" -loop 1 -i "$png" -filter_complex \
 "[1:v]scale=iw*0.2867:-1,format=rgba,fade=t=out:st=$(echo "$s-0.3" | bc):d=0.3:alpha=1[h];[0:v][h]overlay=(W-w)/2:$top:enable='lt(t,$s)':shortest=1" \
 -map 0:a -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -profile:v high -c:a copy -movflags +faststart "$out"
