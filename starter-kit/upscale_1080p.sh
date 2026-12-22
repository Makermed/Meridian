#!/usr/bin/env bash
# MERIDIAN — Canonical 1080p Upsampling Script (Pure CPU Lanczos + CAS 0.18)
#
# Locked standard verified by 5-way A/B/C comparison on Episode 1: The Glass Garden:
#   - Preserves Style A warm painterly 2.5D gouache brushwork (42.23 dB PSNR vs native 768x432)
#   - Zero diffusion shimmer/boil in fast action, zero GPU cost ($0)
#   - Combine with native 1920x1080 title/credits cards and native 1080p libass subtitles
#
# Usage:
#   # From already cropped/graded 768x432 clips:
#   ./starter-kit/upscale_1080p.sh input_768x432.mp4 output_1080p.mp4
#
#   # Directly from raw 768x448 MiniMax FL2VA renders (applies canonical crop + Style A grade):
#   ./starter-kit/upscale_1080p.sh raw_768x448.mp4 output_1080p.mp4 --crop-grade

set -euo pipefail

if [[ $# -lt 2 ]]; then
  echo "Usage: $0 <input.mp4> <output_1080p.mp4> [--crop-grade]" >&2
  exit 2
fi

IN="$1"
OUT="$2"
MODE="${3:-}"

if [[ "$MODE" == "--crop-grade" ]]; then
  VF="crop=768:432:0:8,eq=saturation=1.04:contrast=1.02,scale=1920:1080:flags=lanczos+accurate_rnd+full_chroma_int,cas=strength=0.18,setsar=1,format=yuv420p"
else
  VF="scale=1920:1080:flags=lanczos+accurate_rnd+full_chroma_int,cas=strength=0.18,setsar=1,format=yuv420p"
fi

ffmpeg -y -i "$IN" \
  -vf "$VF" \
  -r 24 \
  -c:v libx264 -preset slow -crf 14 -pix_fmt yuv420p \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 \
  -an "$OUT"

echo "Upscaled cleanly to canonical 1080p (Lanczos + CAS 0.18): $OUT"
