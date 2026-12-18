#!/bin/bash
i=$1; f=/tmp/full/c4/d$(printf %03d $i).mp4
[ -f "$f" ] && exit 0
mkdir /tmp/full/c4/lock$i 2>/dev/null || exit 0
python3 /tmp/retouch/rtc4.py /tmp/full/ep_1080_v3.mp4 /tmp/full/c4/tmp$i.mp4 0 $((i*120)) 120 >/dev/null 2>&1 && mv /tmp/full/c4/tmp$i.mp4 "$f" || rmdir /tmp/full/c4/lock$i
