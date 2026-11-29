#!/usr/bin/env bash
# Usage: ./make.sh <module> <dur> <voice.mp3> <out.mp4>   (uses production render.py/sound.py read-only)
set -euo pipefail
MOD=$1; DUR=$2; VO=$3; OUT=$4; ENG=$(cd $(dirname $0)/.. && pwd); WD=/tmp/mk_$MOD; mkdir -p $WD
export PYTHONPATH=$(cd $(dirname $0) && pwd) ANIM=$MOD
N=4; for i in $(seq 0 $((N-1))); do
  A=$(python3 -c "print($DUR*$i/$N)"); B=$(python3 -c "print($DUR*($i+1)/$N)")
  python3 $ENG/render.py $A $B $WD/p$i.mp4 & done
OUT_WAV=$WD/sfx.wav; OUT=$WD/sfx.wav python3 $ENG/sound.py &
wait
for i in $(seq 0 $((N-1))); do echo "file '$WD/p$i.mp4'"; done > $WD/parts.txt
ffmpeg -v error -y -f concat -safe 0 -i $WD/parts.txt -c copy $WD/video.mp4
ffmpeg -v error -y -i $WD/video.mp4 -i "$VO" -i $WD/sfx.wav -filter_complex \
 "[1:a]aresample=48000,highpass=f=70,acompressor=threshold=-18dB:ratio=3:attack=5:release=80,loudnorm=I=-15:TP=-1.5:LRA=9,aresample=48000,aformat=channel_layouts=stereo,asplit=2[vo][sc];[2:a][sc]sidechaincompress=threshold=0.05:ratio=4:attack=20:release=250[duck];[duck][vo]amix=inputs=2:normalize=0,alimiter=limit=0.93[a]" \
 -map 0:v -map "[a]" -c:v libx264 -crf 18 -preset slow -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
 -c:a aac -b:a 192k -t "$DUR" -movflags +faststart "${OUT%.mp4}.part.mp4"
mv "${OUT%.mp4}.part.mp4" "$OUT"; echo "done: $OUT"
