# MERIDIAN — Cast Voice Guide (100% Open-Weights Stack)

*MERIDIAN* locks every cast member to a **100% open-weights, `$0` local voice pipeline**—auditioned side-by-side by ear for timbre, warmth, energy, and character fidelity:

1. **Primary Auditioned Stack (`--engine auto`, Recommended · `$0` Local Open-Weights):**
   - **[Qwen3-TTS-12Hz-1.7B-VoiceDesign](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign) (Apache-2.0):** Bespoke natural-language voice designs with locked seeds for **Prescott**, **Bram**, **Kiran**, **Tavi**, and **Ori** (plus FFmpeg `aphaser` harmonic sheen for Ori).
   - **[Chatterbox TTS](https://github.com/resemble-ai/chatterbox) (MIT License):** Expressive voice performances for **Hank**, **Linnea**, and **Seren**, prompted directly from the MIT/Apache-2.0 open-weights reference WAVs shipped in [`../audio/voice_refs/`](../audio/voice_refs/README.md) with tuned `exaggeration` and `cfg_weight`.
   - **[Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) (Apache-2.0):** Ultra-fast CPU synthesis for guest roles **Archon Thal** and **Capt. Vorn** (`bm_george`).
2. **Lightweight CPU-Only Fallback (`--engine kokoro`, `$0` Local):**
   - Every character also ships with an auditioned **Kokoro-82M** preset (`82M` parameters, runs cleanly on any modern laptop CPU with zero GPU needed).
3. **Optional Cloud Fallback (`--engine minimax`):**
   - Verified official MiniMax Speech (`speech-02-hd`) system `voice_id` presets remain configured in [`../audio/voices.json`](../audio/voices.json) for creators who prefer a hosted API.

All machine-readable voice definitions live in [`../audio/voices.json`](../audio/voices.json), open reference anchors live in [`../audio/voice_refs/`](../audio/voice_refs/README.md), and every engine runs out-of-the-box via [`../starter-kit/generate_voices.py`](../starter-kit/generate_voices.py).

---

## Complete Auditioned Cast Voice Roster

| Character | Primary Open-Weights Voice (`--engine auto`) | Reference WAV / Parameters | CPU-Only Kokoro-82M Fallback | Optional FFmpeg Polish |
|---|---|---|---|---|
| **Capt. Will Prescott** | **Qwen3-TTS VoiceDesign** *(Apache-2.0)* | `seed=4242` · [`prescott_ref.wav`](../audio/voice_refs/prescott_ref.wav) | `am_eric` *(lang `a`, speed `0.98`)* | Clean `-23 LUFS` |
| **Cmdr. Seren Vael** | **Chatterbox** *(MIT)* | [`seren_ref.wav`](../audio/voice_refs/seren_ref.wav) · `exaggeration=0.55`, `cfg_weight=0.50` | `bf_emma` *(lang `b`, speed `0.96`)* | Clean `-23 LUFS` |
| **Dr. Hank Beaumont** | **Chatterbox** *(MIT)* | [`hank_ref.wav`](../audio/voice_refs/hank_ref.wav) · `exaggeration=0.65`, `cfg_weight=0.40` | `am_fenrir` *(lang `a`, speed `0.98`)* | Clean `-23 LUFS` |
| **Lt. Cmdr. Linnea Sato** | **Chatterbox** *(MIT)* | [`lin_ref.wav`](../audio/voice_refs/lin_ref.wav) · `exaggeration=0.80`, `cfg_weight=0.35` | `af_jessica` *(lang `a`, speed `1.02`)* | Clean `-23 LUFS` |
| **Chief Bram Torv** | **Qwen3-TTS VoiceDesign** *(Apache-2.0)* | `seed=101` · [`bram_ref.wav`](../audio/voice_refs/bram_ref.wav) | `am_onyx` *(lang `a`, speed `0.95`, `-1.5st`)* | Clean `-23 LUFS` (`-1.5st` on Kokoro) |
| **Kiran Malik (12)** | **Qwen3-TTS VoiceDesign** *(Apache-2.0)* | `seed=4242` · [`kiran_ref.wav`](../audio/voice_refs/kiran_ref.wav) | `am_puck` *(lang `a`, speed `1.04`, `+2.0st`)* | Clean `-23 LUFS` (`+2.0st` on Kokoro) |
| **Tavi Korr (11)** | **Qwen3-TTS VoiceDesign** *(Apache-2.0)* | `seed=4242` · [`tavi_ref.wav`](../audio/voice_refs/tavi_ref.wav) | `af_heart` *(lang `a`, speed `1.06`, `+2.0st`)* | Clean `-23 LUFS` (`+2.0st` on Kokoro) |
| **Ori (`O.R.I.O.N.`)** | **Qwen3-TTS VoiceDesign** *(Apache-2.0)* | `seed=4242` · [`ori_ref.wav`](../audio/voice_refs/ori_ref.wav) | `af_alloy` *(lang `a`, speed `0.96`, `+1.0st`)* | `aphaser=in_gain=0.6:out_gain=0.7:delay=2.5:decay=0.35:speed=1.6:type=t` |
| **Archon Thal** *(Guest)* | **Kokoro-82M** *(Apache-2.0)* | `bm_george` *(lang `b`, speed `0.92`)* | `bm_george` *(lang `b`, speed `0.92`)* | Clean `-23 LUFS` |
| **Capt. Vorn** *(Guest)* | **Kokoro-82M** *(Apache-2.0)* | `bm_george` *(lang `b`, speed `0.94`, `-2.5st`)* | `bm_george` *(lang `b`, speed `0.94`, `-2.5st`)* | `-2.5` semitones + `-23 LUFS` |

*(Human voice actors are always welcome too! This open-weights roster ensures solo creators and small teams can voice an entire ensemble locally at `$0` from day one.)*

---

## Mandatory Voice Audio QA Standards

Whether you record human actors or run `--engine auto` / `--engine kokoro` locally, apply these four broadcast checks (automated in [`../starter-kit/generate_voices.py`](../starter-kit/generate_voices.py)):

1. **Master Format:** Export every line as **48 kHz mono 16-bit PCM WAV**, normalized to **`-23.0 LUFS`** with a **`-3.0 dBFS` safety limiter** (`0` clipped samples).
2. **Natural `1.0×` Pacing:** Never time-compress dialogue to squeeze into a shorter animation shot—adjust the shot's frame count or chain two clips cleanly instead.
3. **Trailing Cutoff Guard:** Check the RMS energy of the final `100 ms` of every generated line. If speech runs hot (`> -28 dBFS`) at the very end, regenerate with a trailing pause or punctuation breath, then apply a gentle `80–100 ms` fade-out plus `80 ms` clean silence pad so final consonants never snap off.
4. **Seamless Mid-Line Splitting Across Cuts:** When one continuous sentence spans two camera angles, split only inside a natural dead-silence gap (`< -42 dBFS`, `>= 0.20 s`) with an `80 ms` fade-out and `10 ms` fade-in so voice timbre stays seamless across the cut.
