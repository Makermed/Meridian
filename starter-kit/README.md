# MERIDIAN — Creator Starter Kit

Everything you need to go from a blank idea to a linted shooting script, voiced cast dialogue (at `$0` locally with Kokoro-82M or via MiniMax Speech), locked Style A keyframes, blind-tested review gates, and a canonical 1080p master.

---

## Included Tools

| File | What It Does |
|---|---|
| [`episode_template.py`](./episode_template.py) | Runnable Single-Source-of-Truth (SSOT) episode template. Define your characters, setups, dialogue, SFX, music, and shot table once; run it to validate integrity, run the Anti-AI Dialogue Linter, and export `SCRIPT.md`, `shots.json`, and `audio_spec.json`. |
| [`lint_dialogue.py`](./lint_dialogue.py) | Standalone Anti-AI Dialogue Linter & Subtitle Validator. Works on `.json` (`audio_spec.json`), `.md` (`SCRIPT.md`), or `.srt` subtitle files. Catches LLM clichés, em-dashes, catchphrase parodies, and `> 42`-char subtitle lines. |
| [`generate_voices.py`](./generate_voices.py) | Cast voice generator defaulting to `--engine auto` (each character's auditioned open-weights stack: **Qwen3-TTS VoiceDesign** + **Chatterbox MIT** + **Kokoro-82M** using `audio/voice_refs/*.wav`), plus `--engine kokoro` (lightweight CPU-only) and `--engine minimax`, with automatic `-23 LUFS` 48 kHz mono normalization, Ori's harmonic sheen, and trailing cutoff detection. |
| [`upscale_1080p.sh`](./upscale_1080p.sh) | Locked canonical CPU-only FFmpeg `Lanczos + CAS 0.18` 1080p upscaler (`768×432` → `1920×1080`, `bt709`, `CRF 14`) plus final loudness/clipping audit commands. |
| [`REVIEW_GATES.md`](./REVIEW_GATES.md) | Copy-pasteable prompt templates for running Blind Review Gates 1–4 before and after rendering. |

---

## Step-by-Step Quickstart

### 1. Copy & Customize the Episode Template
```bash
cp starter-kit/episode_template.py my_ep02.py
python3 my_ep02.py
```
Running `python3 starter-kit/episode_template.py` out-of-the-box exports a working sample into `starter-kit/out/`:
- `starter-kit/out/SCRIPT.md` — Markdown shooting script ready for Gate 1 Blind Review
- `starter-kit/out/shots.json` — Timeline & keyframe prompt manifest
- `starter-kit/out/audio_spec.json` — Cast dialogue & SFX cue manifest

### 2. Run the Standalone Dialogue & Subtitle Linter
```bash
# Lint an exported audio spec
python3 starter-kit/lint_dialogue.py starter-kit/out/audio_spec.json

# Lint Episode 1's subtitle file for 1-2 line & <=42 char broadcast compliance
python3 starter-kit/lint_dialogue.py episodes/ep01_the_glass_garden/subtitles_en.srt
```

### 3. Run Gate 1 Blind Script Review (Before Spending Art/Render Time)
Give **only** `SCRIPT.md` to a friend or fresh AI reviewer using the Gate 1 prompt in [`REVIEW_GATES.md`](./REVIEW_GATES.md). Fix every *"Who is that?"*, *"Where are we?"*, or *"How did they get there?"* jump until Cold-Viewer Clarity reaches `>= 9.0/10`.

### 4. Generate Cast Voices (100% Open-Weights `$0` Local Stack)
**Option A — Auditioned Multi-Engine Open-Weights Cast (`--engine auto`, Recommended · `$0` Local):**
Uses each character's locked open-weights model (**Qwen3-TTS-1.7B-VoiceDesign** Apache-2.0 for Prescott/Bram/Kiran/Tavi/Ori, **Chatterbox MIT** prompted from [`../audio/voice_refs/`](../audio/voice_refs/README.md) for Hank/Linnea/Seren, and **Kokoro-82M** for Thal/Vorn):
```bash
pip install qwen-tts chatterbox-tts kokoro soundfile numpy torch
# Requires ffmpeg on PATH
python3 starter-kit/generate_voices.py \
  --spec starter-kit/out/audio_spec.json \
  --voices audio/voices.json \
  --engine auto \
  --out-dir starter-kit/out/voices
```

**Option B — Lightweight CPU-Only Open-Weights (`--engine kokoro`, `$0` Cost, No GPU):**
```bash
pip install kokoro soundfile numpy
python3 starter-kit/generate_voices.py \
  --spec starter-kit/out/audio_spec.json \
  --voices audio/voices.json \
  --engine kokoro \
  --out-dir starter-kit/out/voices
```

**Option C — Optional MiniMax Speech Cloud API (`--engine minimax`):**
```bash
export MINIMAX_API_KEY="your-api-key"
python3 starter-kit/generate_voices.py \
  --spec starter-kit/out/audio_spec.json \
  --voices audio/voices.json \
  --engine minimax \
  --out-dir starter-kit/out/voices
```

*(You can also run `--dry-run` with zero dependencies installed to verify voice assignments and FFmpeg filter chains!)*

### 5. Paint/Generate Keyframes & Animate on a Single RTX 4090
- Attach locked character turnarounds from [`../art/characters/`](../art/characters/), the shuttle from [`../art/vehicles/kestrel_shuttle.png`](../art/vehicles/kestrel_shuttle.png), and established bridge/Conservatory locks from [`../art/locations/`](../art/locations/) (`<= 5` references per keyframe).
- Enforce **Frame-0 Rules**: closed lips on every character, `35°–45°` off-camera eyelines (never dead into the lens), all named characters visible on Frame-0.
- **Exact RTX 4090 (24 GB VRAM) Video Setup:** Run **ComfyUI `v0.45.0`** (native built-in H3 nodes, zero custom nodes) with `Comfy-Org/MiniMax-H3` checkpoints (`minimax_h3_fl2va_pruned_int8_convrot.safetensors`, `minimax_h3_fl2v_turbo_8step_v1.0_comfyui_bf16.safetensors` at strength `1.0`, `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`, `fp16` video VAE, `fp32` audio VAE):
  ```bash
  CUDA_VISIBLE_DEVICES=0 python main.py \
    --reserve-vram 2.0 \
    --use-pytorch-cross-attention \
    --disable-pinned-memory
  ```
  Render at `768×448`, `24 fps`, `5 + 17k` frames (capped at `209f` per segment; chain 2–3 parts for longer lines), `res_multistep` / `simple` scheduler, **`8` steps**, `BasicGuider` (`CFG 1`), injecting your 48 kHz mono WAV dialogue track via `MiniMaxH3AddGuide` (`~48 s` median per shot on one RTX 4090). See [`../docs/PRODUCTION_PROCESS.md`](../docs/PRODUCTION_PROCESS.md) for full details and Blender Fun ControlNet settings.

### 6. Mix on 5 Buses & Upscale to Canonical 1080p
- Mix Dialogue (`-23 LUFS`), Ambience (`-45 LUFS`), SFX (`-27 LUFS`), Music from [`../audio/music/`](../audio/music/) (`-26 LUFS`, ducked `-10 dB` under dialogue), and Dedicated Vehicle SFX (`-25` to `-16 LUFS`) to a final `-16.0 ±0.2 LUFS` / `<= -1.5 dBTP` master.
- Upscale native animated clips cleanly on CPU:
```bash
./starter-kit/upscale_1080p.sh raw_clip_768x448.mp4 clip_1080p.mp4 --crop-grade
```
