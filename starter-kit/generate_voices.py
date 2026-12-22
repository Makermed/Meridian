#!/usr/bin/env python3
"""MERIDIAN Open-Source Cast Voice Generator (Kokoro-82M & MiniMax Speech).

Supports two standardized cast voice engines:
  1. --engine kokoro  : 100% local, open-weights Apache-2.0 Kokoro-82M ($0 cost)
  2. --engine minimax : MiniMax Speech cloud API (speech-02-hd / speech-2.6-hd)

Automatically post-processes every line with FFmpeg to match MERIDIAN broadcast specs:
  - 48 kHz mono 16-bit PCM WAV
  - Optional semitone shift (e.g., Bram rumble, Kiran/Tavi youthful lift)
  - Subtle Ori harmonic sheen (aphaser speed <= 2.0)
  - Integrated loudness normalization to -23.0 LUFS with -3.0 dBFS safety limiter
  - Trailing 90 ms gentle fade-out + 80 ms clean silence pad
  - Trailing 100 ms RMS cutoff guard warning if speech ends hot (> -28 dBFS)

Usage:
  python3 starter-kit/generate_voices.py --spec starter-kit/out/audio_spec.json --voices audio/voices.json --engine kokoro --out-dir starter-kit/out/voices
  python3 starter-kit/generate_voices.py --spec starter-kit/out/audio_spec.json --voices audio/voices.json --engine kokoro --dry-run
"""
import argparse
import json
import math
import os
import pathlib
import subprocess
import sys
import tempfile
import urllib.request
import wave
import struct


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
    # Inspect window ending 80 ms before EOF (just before our added silence pad)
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

    pipeline = KPipeline(lang_code=lang_code)
    chunks = []
    for _gs, _ps, audio in pipeline(text, voice=voice, speed=speed):
        chunks.append(audio)
    if not chunks:
        raise RuntimeError(f"Kokoro returned empty audio for text: {text!r}")
    full_audio = np.concatenate(chunks)
    sf.write(str(raw_wav), full_audio, 24000)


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


def main() -> int:
    parser = argparse.ArgumentParser(description="Synthesize MERIDIAN cast dialogue via Kokoro-82M or MiniMax Speech.")
    parser.add_argument("--spec", type=pathlib.Path, required=True, help="Path to audio_spec.json")
    parser.add_argument("--voices", type=pathlib.Path, required=True, help="Path to audio/voices.json")
    parser.add_argument("--engine", choices=["kokoro", "minimax"], default="kokoro", help="TTS engine")
    parser.add_argument("--out-dir", type=pathlib.Path, required=True, help="Output directory for 48 kHz WAV lines")
    parser.add_argument("--dry-run", action="store_true", help="Validate mappings and print plan without synthesizing")
    args = parser.parse_args()

    spec = json.loads(args.spec.read_text(encoding="utf-8"))
    voice_db = json.loads(args.voices.read_text(encoding="utf-8"))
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
        ecfg = ccfg[args.engine]
        fx = ccfg.get("fx")
        semitones = float(ecfg.get("semitone_shift", 0.0)) if args.engine == "kokoro" else 0.0
        voice_label = ecfg["voice"] if args.engine == "kokoro" else ecfg["voice_id"]
        out_wav = args.out_dir / f"{lid}.wav"

        if args.dry_run:
            print(f"[DRY-RUN] {lid:18s} | {who:8s} | {args.engine:7s}:{voice_label:26s} | shift={semitones:+.1f}st | fx={fx} -> {out_wav}")
            continue

        with tempfile.TemporaryDirectory() as td:
            raw_path = pathlib.Path(td) / f"{lid}_raw.wav"
            if args.engine == "kokoro":
                synth_kokoro(text, ecfg, raw_path)
            else:
                synth_minimax(text, ecfg, raw_path)
            postprocess_wav(raw_path, out_wav, semitones=semitones, fx=fx, target_lufs=target_lufs, trailing_pad_ms=pad_ms)

        ok_tail, tail_db = check_trailing_cutoff(out_wav, threshold_dbfs=cutoff_db)
        status = "OK" if ok_tail else f"WARN hot tail ({tail_db:.1f} dBFS — consider adding trailing pause)"
        print(f"[{args.engine}] {lid:18s} -> {out_wav.name} ({status})")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
