# MERIDIAN — Cast Voice Guide (Kokoro-82M & MiniMax Speech)

*MERIDIAN* standardizes cast dialogue across two accessible voice tracks so any creator, student, or small studio can voice a full ensemble cleanly:

1. **Track A — Kokoro-82M (Open-Weights Local TTS, `$0` Cost):**
   - [`hexgrad/Kokoro-82M`](https://huggingface.co/hexgrad/Kokoro-82M) is an Apache-2.0 licensed, 82-million-parameter TTS model that runs fast on any modern CPU or consumer GPU—zero API keys, zero cloud cost, 100% reproducible locally.
   - All chosen IDs below are verified official voices from Kokoro-82M's `VOICES.md`, prioritizing the highest-trained Grade `A`, `A-`, `B-`, and `C+` voices.
2. **Track B — MiniMax Speech (`speech-02-hd` / `speech-2.6-hd` Cloud API):**
   - Uses verified official MiniMax English system `voice_id` presets (matching the exact casing from MiniMax's system catalog, including `English_Trustworth_Man` without the `y`) with built-in pitch, speed, and emotion controls.
3. **Synthetic Companion Option (Ori):**
   - For **Ori (`O.R.I.O.N.`)**, creators can use Kokoro-82M (`af_alloy`), MiniMax (`English_Soft-spokenGirl`), or **Chatterbox Turbo** (MIT open-weights TTS, which voiced Ori on Episode 1)—finished with the exact same subtle FFmpeg harmonic sheen (`aphaser`).

All machine-readable voice definitions live in [`../audio/voices.json`](../audio/voices.json) and run out-of-the-box via [`../starter-kit/generate_voices.py`](../starter-kit/generate_voices.py).

---

## Complete Cast Voice Roster

| Character | Vocal Direction & Cadence | Kokoro-82M (Local, `$0`) | MiniMax Speech (`voice_id`) | Optional FFmpeg Polish |
|---|---|---|---|---|
| **Capt. Will Prescott** | Warm, smooth, steady American baritone; quietly daring, calm command authority, natural contractions. | `am_michael` *(speed `0.98`, lang `a`)* | `English_Trustworth_Man` *(speed `0.98`, pitch `0`)* | Clean `-23 LUFS` |
| **Cmdr. Seren Vael** | Crisp, poised, velvety, articulate; cool Vaelari composure with razor-dry analytical punchlines. | `bf_emma` *(Grade `B-`, speed `0.96`, lang `b`)* | `English_CalmWoman` *(speed `0.96`, pitch `0`)* | Clean `-23 LUFS` |
| **Dr. Hank Beaumont** | Rich, warm, plainspoken Southern physician; big-hearted, candid, affectionate grit. | `am_fenrir` *(speed `0.98`, lang `a`)* | `English_Steadymentor` *(speed `0.99`; alt: `English_FriendlyPerson`)* | Clean `-23 LUFS` |
| **Lt. Cmdr. Linnea Sato** | Bright, crisp, confident test-pilot energy; quick smile in her voice, natural contractions. | `af_bella` *(Grade `A-`, speed `1.02`, lang `a`)* | `English_Upbeat_Woman` *(speed `1.02`, pitch `0`)* | Clean `-23 LUFS` |
| **Chief Bram Torv** | Deep, resonant, booming, comforting Korrak workshop baritone. | `bm_george` *(speed `0.95`, lang `b`)* | `English_ManWithDeepVoice` *(speed `0.96`, pitch `-1`)* | Kokoro: `-1.5` semitones warm rumble |
| **Kiran Malik (12)** | Bright, curious, observant 12-year-old boy; energetic when spotting patterns. | `am_puck` *(speed `1.04`, lang `a`)* | `English_SadTeen` *(emotion `neutral`/`happy`, speed `1.03`, pitch `+2`)* | Kokoro: `+2.0` semitones youthful lift |
| **Tavi Korr (11)** | Fearless, spunky, funny 11-year-old propulsion apprentice. | `af_heart` *(Grade `A`, speed `1.06`, lang `a`; alt: `af_nova`)* | `English_PlayfulGirl` *(speed `1.04`, pitch `+1`)* | Kokoro: `+2.0` semitones youthful lift |
| **Ori (`O.R.I.O.N.`)** | Earnest, polite, **strictly uncontracted** formal companion robot cadence. | `af_alloy` *(speed `0.96`, lang `a`)* or **Chatterbox Turbo** | `English_Soft-spokenGirl` *(speed `0.95`, pitch `+2`)* | `+1.0` semitone (Kokoro) + `aphaser=in_gain=0.6:out_gain=0.7:delay=2.5:decay=0.35:speed=1.6:type=t` |
| **Archon Thal** *(Guest)* | Serene, unhurried, formal, stately Keeper; uncontracted speech. | `bm_fable` *(speed `0.92`, lang `b`)* | `English_WiseScholar` *(speed `0.92`; alt: `English_Deep-VoicedGentleman`)* | Clean `-23 LUFS` |
| **Capt. Vorn** *(Guest)* | Gruff, commanding, proud Korrak salvage captain. | `bm_george` *(speed `0.94`, lang `b`)* | `English_PassionateWarrior` *(speed `0.96`, pitch `-2`)* | Kokoro: `-2.5` semitones |

*(Human voice actors are always welcome too! This roster ensures solo creators and small teams can voice an entire ensemble cleanly from day one.)*

---

## Mandatory Voice Audio QA Standards

Whether you record human actors, run Kokoro-82M locally, or call MiniMax Speech, apply these four broadcast checks (automated in [`../starter-kit/generate_voices.py`](../starter-kit/generate_voices.py)):

1. **Master Format:** Export every line as **48 kHz mono 16-bit PCM WAV**, normalized to **`-23.0 LUFS`** with a **`-3.0 dBFS` safety limiter** (`0` clipped samples).
2. **Natural `1.0×` Pacing:** Never time-compress dialogue to squeeze into a shorter animation shot—adjust the shot's frame count or chain two clips cleanly instead.
3. **Trailing Cutoff Guard:** Check the RMS energy of the final `100 ms` of every generated line. If speech runs hot (`> -28 dBFS`) at the very end, regenerate with a trailing pause or punctuation breath, then apply a gentle `80–100 ms` fade-out plus `80 ms` clean silence pad so final consonants never snap off.
4. **Seamless Mid-Line Splitting Across Cuts:** When one continuous sentence spans two camera angles, split only inside a natural dead-silence gap (`< -42 dBFS`, `>= 0.20 s`) with an `80 ms` fade-out and `10 ms` fade-in so voice timbre stays seamless across the cut.
