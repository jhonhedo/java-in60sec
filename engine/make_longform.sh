#!/usr/bin/env bash
# Build a 16:9 long-form video from per-chapter modules (wide.py based).
# Usage: ./make_longform.sh <chapters.txt> <output.mp4>
# chapters.txt: one chapter per line -> <module> <duration_seconds> <voice.mp3>
#   l1_ch00_hook 35 vo/l1_ch00.mp3
#   l1_ch01_fast 70 vo/l1_ch01.mp3
# Each chapter is rendered and mixed with make_episode.sh (same as a reel), then joined.
set -euo pipefail
LIST=$1; OUT=$2
cd "$(dirname "$0")"
: > longform_parts.txt
while read -r MOD DUR VO; do
  [[ -z "${MOD:-}" || "$MOD" == \#* ]] && continue
  echo "== $MOD ($DUR s)"
  ./make_episode.sh "$MOD" "$DUR" "$VO" "lf_$MOD.mp4" < /dev/null   # ffmpeg must not eat the list
  echo "file 'lf_$MOD.mp4'" >> longform_parts.txt
done < "$LIST"
ffmpeg -v error -y -f concat -safe 0 -i longform_parts.txt -c copy -movflags +faststart "$OUT"
rm -f longform_parts.txt
echo "done: $OUT"
