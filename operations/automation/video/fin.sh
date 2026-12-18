#!/bin/bash
# fin.sh NN : burn hand-set captions + two-pass loudnorm -14 LUFS / -1.5 dBTP -> out/dcc-ep01-clipNN.mp4
n=$1; cd /tmp/final
src=c${n}_nc.mp4; [ -f c${n}_rt.mp4 ] && src=c${n}_rt.mp4; [ -f c${n}_ds.mp4 ] && src=c${n}_ds.mp4
j=$(ffmpeg -hide_banner -i $src -vn -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
g(){ echo "$j" | python3 -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -v error -y -i $src -map 0:v -map 0:a -vf "subtitles=/tmp/srt/c${n}.ass:fontsdir=/tmp/fonts2" -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -profile:v high -r 24 \
 -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true,aresample=48000" \
 -c:a aac -b:a 256k -ar 48000 -movflags +faststart out/dcc-ep01-clip${n}.mp4
r=$(ffmpeg -nostats -i out/dcc-ep01-clip${n}.mp4 -af ebur128=peak=true -f null - 2>&1 | sed -n '/Summary/,$p' | grep -E "^\s+(I|Peak):" | awk '{print $2}' | tr '\n' ' ')
echo "$n src=$src I/TP: $r dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 out/dcc-ep01-clip${n}.mp4)"
