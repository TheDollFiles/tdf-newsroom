#!/usr/bin/env bash
# audio_qc_and_repair.sh
# Sanitized production utility used in The Doll Files audiovisual QC pipeline.
# Specified by the founder; written and executed via Grok Bot.
#
# Purpose:
#   1. Inspect a video master with ffprobe (video/audio stream durations, loudness, silence gaps).
#   2. Repair an abrupt audio dropout or localized glitch by crossfading a clean beat-aligned
#      segment from the same soundtrack while preserving the video stream bit-identically (-c:v copy).
#   3. Emit SHA-256 checksums for both original and repaired masters.
#
# Usage:
#   Inspect only:
#     ./audio_qc_and_repair.sh inspect input.mp4
#   Patch a localized glitch window [BAD_START, BAD_END] using clean audio from [SRC_START]:
#     ./audio_qc_and_repair.sh patch input.mp4 output.mp4 23.2 26.1 10.0 0.15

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
  ffprobe -v error     -show_entries stream=index,codec_type,codec_name,width,height,r_frame_rate,sample_rate,channels,duration     -of default=noprint_wrappers=1 "$file"

  echo "=== SILENCE DETECTION (threshold -45dB, min 0.4s) ==="
  ffmpeg -hide_banner -i "$file" -af "silencedetect=noise=-45dB:d=0.4" -f null - 2>&1     | grep -E "silence_start|silence_end|silence_duration" || echo "No silence gaps detected."

  echo "=== INTEGRATED LOUDNESS (EBU R128) ==="
  ffmpeg -hide_banner -i "$file" -af "ebur128=framelog=quiet" -f null - 2>&1     | tail -n 12
}

patch_audio() {
  local in_file="$1"
  local out_file="$2"
  local bad_start="$3"
  local bad_end="$4"
  local src_start="$5"
  local fade="${6:-0.15}"

  local patch_len
  patch_len=$(awk -v s="$bad_start" -v e="$bad_end" 'BEGIN { printf "%.3f", (e - s) }')
  local src_end
  src_end=$(awk -v s="$src_start" -v l="$patch_len" 'BEGIN { printf "%.3f", (s + l) }')

  echo "Patching [$bad_start s .. $bad_end s] (len=${patch_len}s) using clean segment [$src_start s .. $src_end s], fade=${fade}s"

  # Keep video stream bit-identical (-c:v copy); crossfade pre, clean patch, and post audio segments.
  ffmpeg -y -hide_banner -i "$in_file" -filter_complex "    [0:a]atrim=0:${bad_start},asetpts=PTS-STARTPTS[a_pre];     [0:a]atrim=${src_start}:${src_end},asetpts=PTS-STARTPTS[a_patch];     [0:a]atrim=${bad_end},asetpts=PTS-STARTPTS[a_post];     [a_pre][a_patch]acrossfade=d=${fade}:c1=tri:c2=tri[a_mid];     [a_mid][a_post]acrossfade=d=${fade}:c1=tri:c2=tri[a_out]"     -map 0:v:0 -map "[a_out]"     -c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart     "$out_file"

  echo "=== REPAIRED FILE VERIFICATION ==="
  inspect_media "$out_file"
}

case "$MODE" in
  inspect)
    inspect_media "$INPUT"
    ;;
  patch)
    if [[ $# -lt 6 ]]; then
      echo "Error: patch mode requires <input> <output> <bad_start> <bad_end> <clean_src_start> [fade]"
      exit 1
    fi
    patch_audio "$2" "$3" "$4" "$5" "$6" "${7:-0.15}"
    ;;
  *)
    echo "Unknown mode: $MODE (expected inspect or patch)"
    exit 1
    ;;
esac
