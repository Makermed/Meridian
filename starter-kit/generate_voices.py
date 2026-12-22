#!/usr/bin/env python3
"""MERIDIAN Open-Source Cast Voice Generator (100% Open-Weights + Cloud Fallback).

Supports five synthesis modes (default: --engine auto):
  1. --engine auto       : Recommended! Uses each character's auditioned primary_engine
                           from audio/voices.json (Qwen3-TTS VoiceDesign + Chatterbox MIT
                           + Kokoro-82M — 100% open-weights, $0 cloud cost).
  2. --engine qwen3_tts  : Local Apache-2.0 Qwen3-TTS-12Hz-1.7B-VoiceDesign.
  3. --engine chatterbox : Local MIT Chatterbox TTS prompted from audio/voice_refs/*.wav.
  4. --engine kokoro     : 100% CPU-friendly Apache-2.0 Kokoro-82M ($0 cost, lightweight).
  5. --engine minimax    : Optional MiniMax Speech cloud API (speech-02-hd / speech-2.6-hd).

Automatically post-processes every line with FFmpeg to match MERIDIAN broadcast specs:
  - 48 kHz mono 16-bit PCM WAV
  - Optional semitone shift (e.g., Vorn -2.5st, Bram/Kiran/Tavi Kokoro fallback shifts)
  - Subtle Ori harmonic sheen (aphaser speed <= 2.0)
  - Integrated loudness normalization to -23.0 LUFS with -3.0 dBFS safety limiter
  - Trailing 80 ms clean silence pad + trailing 100 ms RMS cutoff guard warning

Usage:
  python3 starter-kit/generate_voices.py --spec starter-kit/out/audio_spec.json --voices audio/voices.json --engine auto --out-dir starter-kit/out/voices
  python3 starter-kit/generate_voices.py --spec starter-kit/out/audio_spec.json --voices audio/voices.json --engine kokoro --dry-run
"""
import argparse
import json
import math
import os
import pathlib
import struct
import subprocess
import sys
import tempfile
import urllib.request
import wave


def semitone_filter(semitones: float, base_sr: int = 48000) -> str | None:
    if abs(semitones) < 0.05:
        return None
    factor = 2.0 ** (semitones / 12.0)
    inv = 1.0 / factor
    return f"asetrate={int(round(base_sr * factor))},aresample={base_sr},atempo={inv:.5f}"


def postprocess_wav(
    raw_path: pathlib.Path,
    out_path: pathlib.Path,
    semitones: float = 0.0,
    fx: str | None = None,
    target_lufs: float = -23.0,
    trailing_pad_ms: int = 80,
) -> None:
    """Normalize, polish, and limit a raw synthesized clip into broadcast 48 kHz mono WAV."""
    filters = ["aresample=48000", "aformat=channel_layouts=mono"]
    st = semitone_filter(semitones, base_sr=48000)
    if st:
        filters.append(st)
    if fx == "harmonic_robot":
        filters.append("aphaser=in_gain=0.6:out_gain=0.7:delay=2.5:decay=0.35:speed=1.6:type=t")
    filters.append(f"loudnorm=I={target_lufs}:TP=-3.0:LRA=7")
    filters.append(f"apad=pad_dur={trailing_pad_ms / 1000.0:.3f}")

    cmd = [
        "ffmpeg", "-y", "-v", "error",
        "-i", str(raw_path),
        "-af", ",".join(filters),
        "-ar", "48000", "-ac", "1", "-c:a", "pcm_s16le",
        str(out_path),
    ]
    subprocess.run(cmd, check=True)


def check_trailing_cutoff(wav_path: pathlib.Path, threshold_dbfs: float = -28.0) -> tuple[bool, float]:
    """Verify the last 100 ms before the silence pad doesn't cut off mid-consonant."""
    with wave.open(str(wav_path), "rb") as wf:
        sr = wf.getframerate()
        n = wf.getnframes()
        raw = wf.readframes(n)
    samples = struct.unpack(f"<{n}h", raw)
    pad_samples = int(sr * 0.08)
    win = int(sr * 0.10)
    end = max(0, len(samples) - pad_samples)
    start = max(0, end - win)
    chunk = samples[start:end]
    if not chunk:
        return True, -99.0
    rms = math.sqrt(sum(s * s for s in chunk) / len(chunk)) / 32768.0
    dbfs = 20.0 * math.log10(max(rms, 1e-9))
    return (dbfs <= threshold_dbfs), dbfs


_KOKORO_CACHE: dict[str, object] = {}
_QWEN_MODEL: object | None = None
_CHATTERBOX_MODEL: object | None = None


def synth_kokoro(text: str, cfg: dict, raw_wav: pathlib.Path) -> None:
    try:
        from kokoro import KPipeline  # type: ignore
        import numpy as np  # type: ignore
        import soundfile as sf  # type: ignore
    except ImportError as exc:
        raise SystemExit(
            "Kokoro-82M dependencies missing. Install with:\n"
            "  pip install kokoro soundfile numpy\n"
            f"(Original error: {exc})"
        )

    lang_code = cfg.get("lang_code", "a")
    voice = cfg["voice"]
    speed = float(cfg.get("speed", 1.0))

    if lang_code not in _KOKORO_CACHE:
        _KOKORO_CACHE[lang_code] = KPipeline(lang_code=lang_code)
    pipeline = _KOKORO_CACHE[lang_code]
    chunks = []
    for _gs, _ps, audio in pipeline(text, voice=voice, speed=speed):
        chunks.append(audio)
    if not chunks:
        raise RuntimeError(f"Kokoro returned empty audio for text: {text!r}")
    full_audio = np.concatenate(chunks)
    sf.write(str(raw_wav), full_audio, 24000)


def synth_qwen3_tts(text: str, cfg: dict, raw_wav: pathlib.Path) -> None:
    global _QWEN_MODEL
    try:
        import soundfile as sf  # type: ignore
        import torch  # type: ignore
        from qwen_tts import Qwen3TTSModel  # type: ignore
    except ImportError as exc:
        raise SystemExit(
            "Qwen3-TTS dependencies missing. Install with:\n"
            "  pip install qwen-tts soundfile torch\n"
            f"(Original error: {exc})"
        )

    model_id = cfg.get("model", "Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign")
    if _QWEN_MODEL is None:
        device = "cuda:0" if torch.cuda.is_available() else "cpu"
        dtype = torch.bfloat16 if torch.cuda.is_available() else torch.float32
        _QWEN_MODEL = Qwen3TTSModel.from_pretrained(model_id, device_map=device, dtype=dtype)

    seed = int(cfg.get("seed", 4242))
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)

    wavs, sr = _QWEN_MODEL.generate_voice_design(
        text=text,
        language=cfg.get("language", "English"),
        instruct=cfg["instruct"],
    )
    sf.write(str(raw_wav), wavs[0], sr)


def synth_chatterbox(text: str, cfg: dict, raw_wav: pathlib.Path, repo_root: pathlib.Path) -> None:
    global _CHATTERBOX_MODEL
    try:
        import soundfile as sf  # type: ignore
        import torch  # type: ignore
        from chatterbox.tts import ChatterboxTTS  # type: ignore
    except ImportError as exc:
        raise SystemExit(
            "Chatterbox TTS dependencies missing. Install with:\n"
            "  pip install chatterbox-tts soundfile torch\n"
            f"(Original error: {exc})"
        )

    ref_path = pathlib.Path(cfg["ref_audio"])
    if not ref_path.is_absolute():
        ref_path = repo_root / ref_path
    if not ref_path.exists():
        raise SystemExit(f"Missing Chatterbox reference WAV: {ref_path}")

    if _CHATTERBOX_MODEL is None:
        device = "cuda" if torch.cuda.is_available() else "cpu"
        _CHATTERBOX_MODEL = ChatterboxTTS.from_pretrained(device=device)

    seed = int(cfg.get("seed", 4242))
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)

    wav = _CHATTERBOX_MODEL.generate(
        text,
        audio_prompt_path=str(ref_path),
        exaggeration=float(cfg.get("exaggeration", 0.55)),
        cfg_weight=float(cfg.get("cfg_weight", 0.5)),
    )
    audio_np = wav.squeeze().detach().cpu().numpy()
    sf.write(str(raw_wav), audio_np, _CHATTERBOX_MODEL.sr)


def synth_minimax(text: str, cfg: dict, raw_audio: pathlib.Path) -> None:
    api_key = os.environ.get("MINIMAX_API_KEY")
    if not api_key:
        raise SystemExit("MINIMAX_API_KEY environment variable is required for --engine minimax.")

    base_url = os.environ.get("MINIMAX_API_URL", "https://api.minimax.io/v1/t2a_v2")
    payload = {
        "model": cfg.get("model", "speech-02-hd"),
        "text": text,
        "stream": False,
        "voice_setting": {
            "voice_id": cfg["voice_id"],
            "speed": float(cfg.get("speed", 1.0)),
            "vol": 1.0,
            "pitch": int(cfg.get("pitch", 0)),
        },
        "audio_setting": {
            "sample_rate": 44100,
            "bitrate": 128000,
            "format": "wav",
            "channel": 1,
        },
    }
    if cfg.get("emotion"):
        payload["voice_setting"]["emotion"] = cfg["emotion"]

    req = urllib.request.Request(
        base_url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    audio_hex = data.get("data", {}).get("audio")
    if not audio_hex:
        raise RuntimeError(f"MiniMax API returned no audio payload: {data}")
    raw_audio.write_bytes(bytes.fromhex(audio_hex))


def resolve_engine(ccfg: dict, requested: str) -> tuple[str, dict]:
    eng = ccfg.get("primary_engine", "kokoro") if requested == "auto" else requested
    if eng not in ccfg:
        # Clean fallback to kokoro if a guest character has no qwen3_tts/chatterbox entry
        eng = "kokoro"
    return eng, ccfg[eng]


def describe_voice(eng: str, ecfg: dict) -> str:
    if eng == "kokoro":
        return f"{ecfg['voice']} (lang={ecfg.get('lang_code','a')}, spd={ecfg.get('speed',1.0)})"
    if eng == "qwen3_tts":
        return f"VoiceDesign (seed={ecfg.get('seed',4242)})"
    if eng == "chatterbox":
        return f"{pathlib.Path(ecfg['ref_audio']).name} (exag={ecfg.get('exaggeration',0.55)}, cfg={ecfg.get('cfg_weight',0.5)})"
    return ecfg["voice_id"]


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Synthesize MERIDIAN cast dialogue via Qwen3-TTS, Chatterbox, Kokoro-82M, or MiniMax Speech."
    )
    parser.add_argument("--spec", type=pathlib.Path, required=True, help="Path to audio_spec.json")
    parser.add_argument("--voices", type=pathlib.Path, required=True, help="Path to audio/voices.json")
    parser.add_argument(
        "--engine",
        choices=["auto", "qwen3_tts", "chatterbox", "kokoro", "minimax"],
        default="auto",
        help="TTS engine (default: auto uses each character's locked open-weights primary_engine)",
    )
    parser.add_argument("--out-dir", type=pathlib.Path, required=True, help="Output directory for 48 kHz WAV lines")
    parser.add_argument("--dry-run", action="store_true", help="Validate mappings and print plan without synthesizing")
    args = parser.parse_args()

    spec = json.loads(args.spec.read_text(encoding="utf-8"))
    voice_db = json.loads(args.voices.read_text(encoding="utf-8"))
    repo_root = args.voices.resolve().parent.parent
    cast = voice_db["cast"]
    target = voice_db.get("audio_target", {})
    target_lufs = float(target.get("target_lufs", -23.0))
    cutoff_db = float(target.get("cutoff_rms_threshold_dbfs", -28.0))
    pad_ms = int(target.get("trailing_pad_ms", 80))

    lines = spec.get("lines", [])
    if not lines:
        print("No dialogue lines found in spec.")
        return 0

    if not args.dry_run:
        args.out_dir.mkdir(parents=True, exist_ok=True)

    for item in lines:
        lid = item["id"]
        who = item["who"]
        text = item["text"]
        if who not in cast:
            raise SystemExit(f"Unknown speaker {who!r} on line {lid!r} (not in {args.voices})")

        ccfg = cast[who]
        eng, ecfg = resolve_engine(ccfg, args.engine)
        fx = ccfg.get("fx")
        semitones = float(ecfg.get("semitone_shift", 0.0)) if eng == "kokoro" else 0.0
        voice_label = describe_voice(eng, ecfg)
        out_wav = args.out_dir / f"{lid}.wav"

        if eng == "chatterbox":
            ref_path = pathlib.Path(ecfg["ref_audio"])
            if not ref_path.is_absolute():
                ref_path = repo_root / ref_path
            if not ref_path.exists():
                raise SystemExit(f"Missing Chatterbox reference WAV for {who!r}: {ref_path}")

        if args.dry_run:
            print(f"[DRY-RUN] {lid:18s} | {who:8s} | {eng:10s} | {voice_label:42s} | shift={semitones:+.1f}st | fx={fx}")
            continue

        with tempfile.TemporaryDirectory() as td:
            raw_path = pathlib.Path(td) / f"{lid}_raw.wav"
            if eng == "kokoro":
                synth_kokoro(text, ecfg, raw_path)
            elif eng == "qwen3_tts":
                synth_qwen3_tts(text, ecfg, raw_path)
            elif eng == "chatterbox":
                synth_chatterbox(text, ecfg, raw_path, repo_root)
            else:
                synth_minimax(text, ecfg, raw_path)
            postprocess_wav(raw_path, out_wav, semitones=semitones, fx=fx, target_lufs=target_lufs, trailing_pad_ms=pad_ms)

        ok_tail, tail_db = check_trailing_cutoff(out_wav, threshold_dbfs=cutoff_db)
        status = "OK" if ok_tail else f"WARN hot tail ({tail_db:.1f} dBFS — consider adding trailing pause)"
        print(f"[{eng}] {lid:18s} -> {out_wav.name} ({status})")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
