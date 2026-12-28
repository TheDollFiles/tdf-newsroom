#!/usr/bin/env bash
# Synthetic fixture only. Run from anywhere with Bash, ffmpeg and ffprobe.
set -euo pipefail
tool="$(cd "$(dirname "$0")"/.. && pwd)/scripts/audio_qc_and_repair.sh"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cd "$work"
ffmpeg -v error -f lavfi -i testsrc2=size=160x90:rate=24:duration=6 \
  -f lavfi -i sine=frequency=440:sample_rate=48000:duration=6 \
  -af "volume=0:enable='between(t,3,4)'" -c:v mpeg4 -c:a aac gap.mp4
bash "$tool" inspect gap.mp4 > before.txt
grep 'silence_start:' before.txt
grep 'silence_end:' before.txt
bash "$tool" patch gap.mp4 fixed.mp4 2.9 4.1 0.5 0.1 > after.txt
grep 'Audio duration:' after.txt
grep -q 'No silence gaps detected' after.txt
# Independently measure the formerly silent interval to catch failed repairs.
ffmpeg -v error -i fixed.mp4 -ss 3.1 -t 0.8 -map 0:a:0 -ac 1 -f s16le restored.pcm
python3 - <<'PY'
import array, math
samples = array.array('h', open('restored.pcm','rb').read())
if len(samples) < 38000 or math.sqrt(sum(x*x for x in samples)/len(samples)) < 500:
    raise SystemExit('Missing or quiet patch')
PY
video_hash() { ffmpeg -v error -i "$1" -map 0:v:0 -c copy -f hash -hash sha256 -; }
original=$(video_hash gap.mp4)
repaired=$(video_hash fixed.mp4)
[[ "$original" == SHA256=* && "$original" == "$repaired" ]]
duration() { ffprobe -v error -select_streams a:0 -show_entries stream=duration -of csv=p=0 "$1"; }
awk -v a="$(duration gap.mp4)" -v b="$(duration fixed.mp4)" 'BEGIN {exit !(a>0 && b>0 && (a-b)^2 <= 0.03^2)}'
if bash "$tool" patch gap.mp4 bad.mp4 2.9 4.1 3 0.1 > overlap.txt 2>&1; then
  exit 1
fi
grep -q 'overlaps the glitch window' overlap.txt
echo "PASS: signal restored, drift within 30 ms, overlap refused, video unchanged ($original)"
