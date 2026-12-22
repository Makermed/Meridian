# MERIDIAN — Radical Production Transparency & Pipeline Guide

Open-source entertainment shouldn't be a black box. This document transparently discloses **every tool, workflow stage, review gate, hard-won failure, and objective benchmark** used to produce *MERIDIAN Episode 1: The Glass Garden* (`11:06`, `74` shots, `15,985` frames, `1920×1080` at `24 fps CFR`, `-16.2 LUFS`, `0` clipped samples)—so anyone can audit how it was made and replicate or improve the pipeline on their own hardware.

---

## 1. End-to-End Tool Stack Disclosure

| Production Stage | Method & Standards | Open-Source / Creator-Accessible Path in This Repo |
|---|---|---|
| **Script & Timeline SSOT** | Python Single-Source-of-Truth script + automated Anti-AI Dialogue Linter | Included verbatim in [`starter-kit/episode_template.py`](../starter-kit/episode_template.py) & [`starter-kit/lint_dialogue.py`](../starter-kit/lint_dialogue.py) |
| **Blind Editorial QA** | 4-Level Blind-Viewer Review Protocol (independent blind reviewers given *zero* author notes) | Copy-paste review prompts in [`starter-kit/REVIEW_GATES.md`](../starter-kit/REVIEW_GATES.md) |
| **Pass-1 Character & Vehicle Sheets** | Locked stylized painterly 2.5D character/vehicle turnarounds (`1024×1536` / `1536×1024`) | All 12 locked sheets included under MIT in [`art/characters/`](../art/characters/) & [`art/vehicles/`](../art/vehicles/) |
| **Pass-2 Scene Keyframes** | Reference-anchored image generation (`<= 5` image attachments per shot: location lock + speaking leads) in `1536×896` Style A gouache | Style A prompt templates & reference budgeting rules documented below and in `starter-kit/episode_template.py` |
| **3D Spatial Previs (Action Shots Only)** | **Blender 4.5 LTS** (CPU-only software OpenGL) strictly for 3D choreography (rappels, trapdoor drops, hatch prying) | Open-source Blender 4.5 LTS (`LIBGL_ALWAYS_SOFTWARE=1`) |
| **Shot Animation (Lip-Sync & Motion)** | **MiniMax H3 FL2VA** (`INT8 ConvRot` + `8-step Turbo LoRA`) running locally in **ComfyUI v0.45.0** on a single **RTX 4090 (24 GB)** at `768×448` `24 fps` (`~48 s` median/shot) | Full checkpoint list, launch flags, VRAM strategy & sampler specs in Section 2 below (or substitute any open video model / 2D-3D animation) |
| **Voice Acting** | Auditioned **100% open-weights `$0` cast stack**: **Qwen3-TTS-1.7B-VoiceDesign** (Apache-2.0: Prescott, Bram, Kiran, Tavi, Ori), **Chatterbox** (MIT prompted from open `audio/voice_refs/*.wav`: Hank, Linnea, Seren), and **Kokoro-82M** (Apache-2.0: Thal, Vorn + CPU fallback for all 10 roles) | [`docs/VOICES.md`](./VOICES.md), [`audio/voices.json`](../audio/voices.json), [`audio/voice_refs/`](../audio/voice_refs/README.md), [`starter-kit/generate_voices.py`](../starter-kit/generate_voices.py) |
| **Original Background Music** | **ACE Music V1 Flash** generating 8 custom lossless 48 kHz stereo orchestral-synth `.flac` cues | All 8 original lossless `.flac` cues included under MIT in [`audio/music/`](../audio/music/) |
| **5-Bus Audio Mastering & Subtitles** | **FFmpeg** 5-bus mix (`-16.0 ±0.2 LUFS`, `<= -1.5 dBTP`, `0` clipped samples, `0`-sample WAV drift) + `libass` `1–2` line subtitles (`<= 42` chars/line) | Exact FFmpeg filter graph & audit targets documented below |
| **Canonical 1080p Upsampling** | **Pure CPU FFmpeg `Lanczos + CAS 0.18`** (`$0` GPU/cloud cost, ~10 min full episode) + native `1920×1080` title/credits & subtitles | Exact script included in [`starter-kit/upscale_1080p.sh`](../starter-kit/upscale_1080p.sh) |

---

## 2. Exact RTX 4090 Video Model & ComfyUI Setup (`MiniMax H3 FL2VA`)

Every animated shot of *Episode 1: The Glass Garden* was rendered locally on a **single consumer NVIDIA RTX 4090 (24 GB VRAM)** with `64 GB` system RAM using **MiniMax H3** (`MiniMaxAI/MiniMax-H3`, ComfyUI repackaging `Comfy-Org/MiniMax-H3`) via its **First-and-Last-Frame-to-Video-with-Audio (`FL2VA`)** checkpoint and official **8-step Turbo LoRA**.

### Checkpoints & Quantization
All model files come from `Comfy-Org/MiniMax-H3` (verified against official sizes and SHA-256 hashes):

| Component | Exact Checkpoint Filename | Size / Precision | Role |
|---|---|---|---|
| **Video/Audio Diffusion Model** | `minimax_h3_fl2va_pruned_int8_convrot.safetensors` | `21.0 GB` (`INT8` Hadamard-rotated "ConvRot" weights, `bf16` compute) | Primary FL2VA audio-guided animation model for every shot |
| **8-Step Turbo LoRA** | `minimax_h3_fl2v_turbo_8step_v1.0_comfyui_bf16.safetensors` | `1.96 GB` (`bf16`, model-only, strength `1.0`) | Enables crisp 8-step inference without CFG overhead |
| **Text Encoder** | `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` | `15.7 GB` (`NVFP4` AWQ quantized Qwen3-VL-32B) | Prompt encoding |
| **Video VAE** | `minimax_h3_video_vae_fp16.safetensors` | `fp16` | Video frame encoding / decoding |
| **Audio VAE** | `minimax_h3_audio_vae_fp32.safetensors` | `fp32` | Injects the 48 kHz guide WAV for frame-accurate lip-sync |
| **ControlNet Patch** *(optional)* | `minimax_h3_fun_controlnet_union_pruned_int8_convrot.safetensors` | `2.3 GB` (`INT8 ConvRot`, `MiniMaxH3FunControlNetApply`) | Used **only** on Blender 3D physical choreography shots (never on dialogue or rigid shuttles) |

### Software Stack & 24 GB VRAM Launch Flags
- **Runner:** **ComfyUI `v0.45.0`** (all MiniMax H3 nodes ship natively in ComfyUI core—**zero** third-party custom nodes required).
- **Runtime:** Python `3.12`, PyTorch `2.12+cu130` (CUDA `13.0`, native PyTorch SDPA—no `xformers` or `SageAttention` required), `transformers`, `safetensors`, `comfy-kitchen`, `av`.
- **Launch Command (Single RTX 4090, 24 GB VRAM):**
  ```bash
  CUDA_VISIBLE_DEVICES=0 python main.py \
    --reserve-vram 2.0 \
    --use-pytorch-cross-attention \
    --disable-pinned-memory
  ```
- **How It Fits in 24 GB VRAM:** Runs in ComfyUI's **normal VRAM mode** (no `--lowvram` or `--novram` needed, no tiled VAE decode required). ComfyUI's built-in async weight offloading (2 streams) automatically stages the NVFP4 text encoder, `INT8 ConvRot` video model, and VAEs onto `cuda:0` one stage at a time and offloads back to system RAM (`>= 48–64 GB` RAM recommended) between stages.

### Generation Parameters & Conditioning
- **Resolution & Frame Rate:** `768×448` at `24 fps` (post-production crops `768×432` and upscales via CPU `Lanczos + CAS 0.18` to `1920×1080`).
- **Exact Frame Grid:** `5 + 17k` frames per render, capped at `209` frames (`107`, `124`, `141`, `158`, `175`, `192`, `209`). Longer shots (`215–455` frames) chain `2–3` parts, starting each subsequent part from the previous part's last clean frame at a quiet audio valley.
- **Sampler & Guidance:** `res_multistep` sampler, `simple` scheduler, **`8` steps**, `denoise = 1.0`, `BasicGuider` (effectively `CFG = 1`, single positive prompt, no negative prompt).
- **Visual & Audio Conditioning:** Keyframe resized cleanly via Lanczos to `768×448` as Frame 0; 48 kHz mono WAV dialogue track (or silence for wordless shots) injected at Frame 0 via `MiniMaxH3AddGuide` + the Audio VAE. Only the rendered video stream is kept; final audio is mastered separately on 5 buses.
- **ControlNet Strengths (Blender Previs Shots Only):** Depth (`0.25–0.40`, typical `0.30`) + Pose (`0.28–0.34`, typical `0.34`) applied across `0.0–1.0` on Part 1 only. Zero ControlNet on all dialogue, close-ups, group runs, and rigid vehicle shots.

### Measured Render Times on One RTX 4090 (129 Recorded Renders)

| Shot Type | Recorded Renders | Frame Range | Median Wall Time | Range | Time / Frame |
|---|---:|---|---:|---|---:|
| **Single render (first-frame-only, no ControlNet)** | `60` | `107–209 f` | **`48 s`** | `20–85 s` | `~0.37 s` |
| **Single render (with Blender Fun ControlNet)** | `18` | `107–209 f` | **`65 s`** | `55–123 s` | `~0.54 s` |
| **Chained shot (`2–3` parts, static-camera lock)** | `51` | `215–455 f` | **`105 s`** | `82–180 s` | `~0.39 s` |

*(Excluding cold-start model loading of a few tens of seconds per batch, a full 74-shot, 11-minute episode represents roughly **1.5–2 hours of single-4090 render time** before retakes.)*

---

## 3. The 8-Phase Production Pipeline

### Phase 0 — Single Source of Truth (SSOT) & Anti-AI Dialogue Linter
Instead of scattering prompts, dialogue, subtitles, and shot lengths across spreadsheets, every episode lives in **one Python file** (`starter-kit/episode_template.py`). Running it asserts:
- Every shot's keyframe setup exists (`0` orphaned setups).
- Every spoken line is referenced (`0` unused dialogue).
- Every shot stays within natural pacing caps (`<= 8 s` per single segment; longer speeches chain cleanly across silence valleys).
- **Anti-AI Dialogue Linter** exits with `0` hits—blocking em-dashes, semicolons, overused LLM words (`delve`, `tapestry`, `beacon`, `testament`, `resonate`, `whispers`, `unwavering`), and cliché contrast constructions (`"not X, it's Y"`, `"wasn't just"`, `"instead of"`).

### Phase 1 — Gate 1: Blind Script Reader (Before Spending Any Art or Render Time)
Most indie and AI-assisted projects fail because of **author blindness**: the writer knows the plot in their head, so they skip visual orientation, capture discovery beats, or room transitions.
- We hand **only** the exported `SCRIPT.md` (zero Show Bible, zero pitch notes) to a fresh blind reviewer.
- They must retell the entire episode in their own words and flag every moment a first-time viewer or 10-year-old asks *"Who is that?"*, *"Where are we?"*, *"How did they get there?"*, or *"Why do they already know that?"*.
- **Pass bar:** Cold-Viewer Clarity `>= 9.0/10` and `0` blocking narrative jumps. *(Episode 1 took three full script passes—going from `6.5` → `8.5` → `9.0+`—before we painted a single keyframe.)*

### Phase 2 — Parallel Asset Creation (Art + Voices + Music)
1. **Pass-1 Locks First:** Never generate a recurring character or vehicle from text alone across scenes. Our earliest test let the *Kestrel* shuttle morph between a sleek dart and a boxy van until we locked [`art/vehicles/kestrel_shuttle.png`](../art/vehicles/kestrel_shuttle.png) and attached it to every exterior shot.
2. **Reference Budgeting (`<= 5` attachments):** Attach `1` established room/vehicle lock + up to `4` speaking character sheets per keyframe. If combining with a Blender spatial previs frame, reserve 1 slot for previs (`<= 4` character/vehicle sheets).
3. **Mandatory Frame-0 Animation Rules:**
   - **Closed lips on everyone** so audio-guided lip-sync opens only the active speaker's mouth.
   - **Zero lens stare** — angle speakers `35°–45°` toward their scene partner.
   - **All named characters present on Frame-0** — never start an empty hallway expecting characters to walk in on-model.
   - **Clear floor paths** — remove low curbs/ridges on Frame-0 in sprint shots so characters run naturally instead of hopping.
4. **Audio QA:** Normalize all dialogue to `-23 LUFS` 48 kHz mono WAV with a `-3 dBFS` safety limiter, verify trailing `100 ms` silence (preventing clipped final consonants), and verify pronunciation word-for-word.

### Phase 3 — Gate 2: Blind Storyboard & Continuity Check
Build ordered contact sheets of every keyframe alongside subtitles and inspect every single frame before animating: confirm zero horn/ear/hair/uniform drift (especially Seren vs. Linnea), consistent planet color from orbit through bridge windows, and zero unshown major plot beats.

### Phase 4 — Animation & Motion Craft (What Worked vs. What Failed)
We learned several decisive technical lessons across 74 shots:
- **First-Frame-Only Beats Heavy ControlNet for Dialogue & Rigid Vehicles:** Depth/pose ControlNet caused glossy 3D mannequin drift on faces and morphed rigid shuttles; first-frame-only FL2VA kept Style A gouache brushwork and rigid hulls intact. Reserve Blender 4.5 LTS CPU-only previs strictly for complex 3D physical trajectories (vertical shaft rappels, trapdoor drops, heavy hatch prying).
- **Exact `5 + 17k` Frame Grid & Natural `1.0×` Pacing:** Never speed up dialogue to cram a clip (`1.0×` natural speed, `0.15 s` audio lead). For lines over `~8.2 s` (`209` frames at `24 fps`), split at the quietest silence valley (`< -42 dBFS`) and chain 2–3 parts with a strict static-camera prompt lock.
- **Anti-Lens-Stare Prompting:** Never write `"turns forward"` in motion prompts (video models pull characters' eyes dead into the camera lens). Always specify `"in three-quarter profile angled toward screen-right/screen-left"` and lock non-speaking characters' eyelines too. If a character must address someone located physically *behind* the camera (like the helm), split the shot and cut to a side angle showing the recipient visibly in frame.
- **Literal Visual Physics Only:** Never put abstract metaphors (`"312 Hz counter-ring pulsing"`) into motion prompts—video models will turn a rusty pipe neon cyan! Describe only what the camera literally sees.

### Phase 5 — 5-Bus Audio Mastering & Subtitle Architecture
All audio mixes into 5 dedicated buses in FFmpeg (always using `apad=whole_dur=T` before `amix`/`atrim` so no bus truncates early):

| Bus | Target Level | Purpose |
|---|---|---|
| **1. Dialogue** | `-23 LUFS` on-screen / `-26 LUFS` off-screen | Natural `1.0×` pacing, `0.15 s` lead |
| **2. Ambience** | `-45 LUFS` | Subtle room tone / canyon wind / tunnel hum |
| **3. General SFX** | `-27 LUFS` | Footsteps, scanners, impacts (peaks `<= -2.2 dBTP`) |
| **4. Music** | `-26 LUFS` bed / `-20 LUFS` soar | Ducked `-10.0 dB` automatically under dialogue |
| **5. Dedicated Vehicle / Shuttle Bus** | `-25` to `-16 LUFS` per item | Keeps shuttle dives, cockpit beds, and lift-offs `6–15 LU` above music instead of disappearing inside general SFX |

- **Hard Master Audit Bar:** `24 fps CFR`, `-16.0 ±0.2 LUFS` integrated loudness, `<= -1.5 dBTP` true peak, `0` clipped samples on decoded AAC, and **`0`-sample WAV drift** (`wav_samples == video_frames * 2000` at 48 kHz / 24 fps).
- **Subtitles:** Strictly `1–2` lines per card, `<= 42` characters per line, anchored low so faces are never covered.

### Phase 6 & 7 — Gate 3 (Blind External Video Watcher) & Gate 4 (Surgical Retakes)
A fresh reviewer who has **never seen the script or prompts** inspects only the finished subtitled video across every cut boundary. Any `HIGH` narrative or continuity flaw is fixed surgically (preserving MD5 hashes of every passing shot so nothing regresses) until Cold-Viewer Clarity hits `>= 9.0/10` with `0` HIGH defects.

---

## 4. Why Pure CPU `Lanczos + CAS 0.18` Beat AI Video Upscalers (Real Benchmark)

When mastering *Episode 1: The Glass Garden* from native `768×432` renders to `1920×1080`, we ran a controlled 5-way A/B/C comparison—both objective metrics (across 4 peak-motion shots, 72 highest-motion frames each) and full 11:06 watchable 1080p masters:

| Upscaling Method | Motion Shimmer (`hf_t`, lower = calmer) | Flicker Ratio | Faithfulness (`PSNR` vs native `768×432`) | Brightness Shift (`dL`) | Verdict |
|---|---:|---:|---:|---:|---|
| 720p Lanczos Baseline → 1080 | `1.112` | `0.625` | `40.50 dB` | `−0.03` | Warm, soft, rock-solid reference |
| **Pure CPU `Lanczos + CAS 0.18`** *(LOCKED)* | `1.262` | `0.636` | **`42.23 dB`** | `−0.21` | **WINNER:** Highest faithfulness to painterly gouache brushwork, clean edge lift with zero halos, `$0` GPU cost (~10 min CPU) |
| Motion-Adaptive Hybrid (SeedVR2 35%→0% + Lanczos) | `1.134` | `0.631` | `39.45 dB` | `−0.17` | Calm motion, but required hours of GPU pre-rendering for inferior crispness |
| `realesr-animevideov3` (4× deterministic anime SR) | `1.474` | `0.654` | `34.41 dB` | `−0.08` | **Rejected:** Erased gouache brushwork into flat cel-shaded anime with higher line shimmer |
| SeedVR2 7B Int8 (video diffusion SR) | `1.588` | `0.676` | `30.72 dB` | `−1.27` | **Rejected:** Worst motion boil (`+27%` to `+73%`), invented photoreal hair/grit, darkened every shot |

**Key Takeaway for Indie Creators:** Don't burn GPU hours running photoreal diffusion upscalers over stylized painterly animation—they mistake intentional brushwork and motion blur for "noise" and make action scenes boil. Upscaling native clips cleanly in YUV via `Lanczos + CAS 0.18` and rendering **native 1080p title/credits cards and `libass` subtitles** on top looks dramatically better and costs `$0`.
