#!/usr/bin/env bash
# audio_qc_and_repair.sh
# Audio QC and localized audio repair utility for The Doll Files audiovisual pipeline.
# Specified by the founder; written with Grok Bot.
#
# Purpose:
#   1. Inspect a video master with ffprobe (video/audio stream durations, loudness, silence gaps).
#   2. Replace a localized audio glitch window with a clean segment of the same soundtrack,
#      using short crossfades, while keeping the video stream bit-identical (-c:v copy)
#      and keeping the audio duration equal to the original.
#   3. Emit SHA-256 checksums and re-run inspection on the repaired file.
#
# Usage:
#   Inspect only:
#     ./audio_qc_and_repair.sh inspect input.mp4
#   Patch a localized glitch window [BAD_START, BAD_END] using clean audio from [SRC_START]:
#     ./audio_qc_and_repair.sh patch input.mp4 output.mp4 23.2 26.1 10.0 0.15
#
# Notes:
#   - Requires bash, ffmpeg and ffprobe.
#   - The clean source segment is extended by the fade length on both sides so the
#     crossfades do not shorten the track. SRC_START must be at least the fade length
#     from the start of the file, and the source segment must not overlap the glitch window.
#   - Always run a full watch-with-sound review of the repaired file before use.

set -euo pipefail

MODE="${1:-}"
INPUT="${2:-}"

if [[ -z "$MODE" || -z "$INPUT" || ! -f "$INPUT" ]]; then
  echo "Usage:"
  echo "  $0 inspect <input.mp4>"
  echo "  $0 patch <input.mp4> <output.mp4> <bad_start_s> <bad_end_s> <clean_src_start_s> [fade_s]"
  exit 1
fi

inspect_media() {
  local file="$1"
  echo "=== SHA-256 ==="
  sha256sum "$file"

  echo "=== STREAM DURATIONS & CODECS ==="
  ffprobe -v error \
    -show_entries stream=index,codec_type,codec_name,width,height,r_frame_rate,sample_rate,channels,duration \
    -of default=noprint_wrappers=1 "$file"

  echo "=== SILENCE DETECTION (threshold -45dB, min 0.4s) ==="
  ffmpeg -hide_banner -i "$file" -af "silencedetect=noise=-45dB:d=0.4" -f null - 2>&1 \
    | grep -E "silence_start|silence_end|silence_duration" || echo "No silence gaps detected."

  echo "=== INTEGRATED LOUDNESS (EBU R128) ==="
  ffmpeg -hide_banner -i "$file" -af "ebur128=framelog=quiet" -f null - 2>&1 \
    | tail -n 12
}

stream_duration() {
  ffprobe -v error -select_streams "$2" -show_entries stream=duration -of csv=p=0 "$1"
}

patch_audio() {
  local in_file="$1"
  local out_file="$2"
  local bad_start="$3"
  local bad_end="$4"
  local src_start="$5"
  local fade="${6:-0.15}"

  local patch_len src_from src_to total
  patch_len=$(awk -v s="$bad_start" -v e="$bad_end" 'BEGIN { printf "%.3f", (e - s) }')
  src_from=$(awk -v s="$src_start" -v f="$fade" 'BEGIN { printf "%.3f", (s - f) }')
  src_to=$(awk -v s="$src_start" -v l="$patch_len" -v f="$fade" 'BEGIN { printf "%.3f", (s + l + f) }')
  total=$(stream_duration "$in_file" a:0)

  if awk -v a="$src_from" 'BEGIN { exit !(a < 0) }'; then
    echo "Error: clean_src_start must be at least the fade length (${fade}s) from the start." >&2
    exit 1
  fi
  if awk -v a="$src_to" -v t="$total" 'BEGIN { exit !(a > t) }'; then
    echo "Error: clean source segment [${src_from}s .. ${src_to}s] runs past the audio end (${total}s)." >&2
    exit 1
  fi
  if awk -v sf="$src_from" -v st="$src_to" -v bs="$bad_start" -v be="$bad_end" 'BEGIN { exit !(sf < be && st > bs) }'; then
    echo "Error: clean source segment overlaps the glitch window." >&2
    exit 1
  fi

  echo "Patching [${bad_start}s .. ${bad_end}s] (len=${patch_len}s) using clean segment [${src_from}s .. ${src_to}s] (incl. ${fade}s fades), fade=${fade}s"

  # Three inputs of the same file, one per segment. Keeping each segment on its own
  # input avoids the duration loss seen when several atrim branches read one decoded stream.
  # Video is stream-copied (-c:v copy), so it stays bit-identical.
  ffmpeg -y -hide_banner -loglevel error \
    -i "$in_file" -i "$in_file" -i "$in_file" \
    -filter_complex "[0:a]atrim=end=${bad_start},asetpts=PTS-STARTPTS[a_pre];[1:a]atrim=start=${src_from}:end=${src_to},asetpts=PTS-STARTPTS[a_patch];[2:a]atrim=start=${bad_end},asetpts=PTS-STARTPTS[a_post];[a_pre][a_patch]acrossfade=d=${fade}:c1=tri:c2=tri[a_mid];[a_mid][a_post]acrossfade=d=${fade}:c1=tri:c2=tri[a_out]" \
    -map 0:v:0 -map "[a_out]" \
    -c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart \
    "$out_file"

  local in_adur out_adur drift
  in_adur=$(stream_duration "$in_file" a:0)
  out_adur=$(stream_duration "$out_file" a:0)
  drift=$(awk -v a="$in_adur" -v b="$out_adur" 'BEGIN { d = a - b; if (d < 0) d = -d; printf "%.3f", d }')
  echo "Audio duration: input ${in_adur}s, output ${out_adur}s, difference ${drift}s"
  if awk -v d="$drift" 'BEGIN { exit !(d > 0.1) }'; then
    echo "WARNING: audio duration changed by more than 0.1s. Review before use." >&2
  fi

  echo "=== REPAIRED FILE VERIFICATION ==="
  inspect_media "$out_file"
}

case "$MODE" in
  inspect)
    inspect_media "$INPUT"
    ;;
  patch)
    if [[ $# -lt 6 ]]; then
      echo "Error: patch mode requires <input> <output> <bad_start> <bad_end> <clean_src_start> [fade]" >&2
      exit 1
    fi
    patch_audio "$2" "$3" "$4" "$5" "$6" "${7:-0.15}"
    ;;
  *)
    echo "Unknown mode: $MODE (expected inspect or patch)" >&2
    exit 1
    ;;
esac
