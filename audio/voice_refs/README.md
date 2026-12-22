# Open-Weights Cast Voice Reference Anchors (MIT / Apache-2.0)

These 8 clean `24 kHz` mono `16-bit` PCM WAV files (`0` clipped samples) are 100% open-weights reference anchors generated with Apache-2.0 [`Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign`](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign) and released under the repository's [MIT License](../../LICENSE).

Use them directly as zero-shot `audio_prompt_path` references in **Chatterbox (MIT)** or **Qwen3-TTS-1.7B-Base** so cast timbres stay locked across an entire 22-minute episode (automatically wired in [`../voices.json`](../voices.json) and [`../../starter-kit/generate_voices.py`](../../starter-kit/generate_voices.py)).

| File | Character | Primary Locked Engine | Duration | Notes |
|---|---|---|---:|---|
| `hank_ref.wav` | **Dr. Hank Beaumont** | **Chatterbox (MIT)** (`exaggeration=0.65`, `cfg_weight=0.40`) | `9.20 s` | Warm, refined African American Southern physician baritone |
| `lin_ref.wav` | **Lt. Cmdr. Linnea Sato** | **Chatterbox (MIT)** (`exaggeration=0.80`, `cfg_weight=0.35`) | `6.40 s` | Enthusiastic, bright-spirited starship test pilot |
| `seren_ref.wav` | **Cmdr. Seren Vael** | **Chatterbox (MIT)** (`exaggeration=0.55`, `cfg_weight=0.50`) | `7.52 s` | Poised, razor-dry British-leaning Vaelari science officer |
| `prescott_ref.wav` | **Capt. Will Prescott** | **Qwen3-TTS VoiceDesign** (`seed=4242`) | `7.60 s` | Calm, steady, quietly daring American baritone |
| `bram_ref.wav` | **Chief Bram Torv** | **Qwen3-TTS VoiceDesign** (`seed=101`) | `8.48 s` | Deep, booming, hearty Korrak engineer bass-baritone |
| `kiran_ref.wav` | **Kiran Malik (12)** | **Qwen3-TTS VoiceDesign** (`seed=4242`) | `8.00 s` | Bright, curious, observant 12-year-old boy |
| `tavi_ref.wav` | **Tavi Korr (11)** | **Qwen3-TTS VoiceDesign** (`seed=4242`) | `4.96 s` | Spunky, fearless, funny 11-year-old girl |
| `ori_ref.wav` | **Ori (`O.R.I.O.N.`)** | **Qwen3-TTS VoiceDesign** (`seed=4242` + FFmpeg `aphaser`) | `9.92 s` | Dry reference (apply `harmonic_robot` `aphaser` during mastering) |

*(Guest roles **Archon Thal** and **Capt. Vorn** use pure CPU **Kokoro-82M** `bm_george` — `speed=0.92` for Thal and `speed=0.94`, `-2.5` semitones for Vorn — requiring no reference WAV.)*
