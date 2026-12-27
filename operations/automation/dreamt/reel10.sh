set -e
cd /tmp/dreamt/reel10; rm -f c*.mp4 list.txt
V=/tmp/dreamt/out10v
clip(){ # img dur idx
 n=$(python3 -c "print(int($2*30))")
 ffmpeg -loglevel error -y -loop 1 -i $V/$1 -vf "scale=1188:2112,zoompan=z='1+0.035*on/$n':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=$n:s=1080x1920:fps=30,fade=t=in:st=0:d=0.25:color=0xF4EEE2,fade=t=out:st=$(python3 -c "print($2-0.25)"):d=0.25:color=0xF4EEE2,format=yuv420p" -frames:v $n -c:v libx264 -preset veryfast -crf 19 c$3.mp4
 echo "file c$3.mp4" >> list.txt; }
clip D01.jpg 2.5 00
i=1; for k in $(seq 3 17); do kk=$(printf %02d $k); clip D${kk}a.jpg 3.0 $(printf %02d $i); i=$((i+1)); clip D${kk}b.jpg 8.5 $(printf %02d $i); i=$((i+1)); done
clip D18.jpg 4.0 99
ffmpeg -loglevel error -y -f concat -safe 0 -i list.txt -c copy dreamt_reel_v10.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 dreamt_reel_v10.mp4
