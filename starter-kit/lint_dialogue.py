#!/usr/bin/env python3
"""MERIDIAN Anti-AI Dialogue Linter & Broadcast Subtitle Validator.

Checks shooting scripts, exported audio_spec.json files, or .srt subtitle files for:
1. Banned LLM cliché vocabulary & punctuation (em-dashes, semicolons, melodramatic filler).
2. Banned AI contrast templates ("not X, it's Y", "wasn't just", "instead of").
3. Parody catchphrases ("I am a doctor, not a...").
4. Ori's strict uncontracted speech cadence check (warning/error if Ori uses casual contractions).
5. Broadcast subtitle compliance (1-2 lines per cue, <= 42 chars per line).

Usage:
  python3 starter-kit/lint_dialogue.py starter-kit/out/audio_spec.json
  python3 starter-kit/lint_dialogue.py episodes/ep01_the_glass_garden/subtitles_en.srt
"""
import argparse
import json
import pathlib
import re
import sys

BANNED_SUBSTRINGS = [
    "—", "–", ";", ":",
    "delve", "tapestry", "testament", "beacon", "pivotal", "profound",
    "resonate", "cradle", "whispers", "etched", "unwavering", "symphony",
    "crucible", "gilded", "i am a doctor", "i am a physician",
    "share truth", "leave the sky", "left the lights on",
    "as you know", "listen to me", "you are hiding",
    "instead of", "more than just", "it is not about",
]

BANNED_REGEXES = [
    (r"\bnot\s+[a-z\s]{2,25},\s+(?:it\s+is|it's|but)\b", "AI contrast cadence ('not X, it's/but Y')"),
    (r"\bwasn't\s+just\b|\bwas\s+not\s+just\b|\bisn't\s+just\b|\bis\s+not\s+just\b", "AI hype cadence ('wasn't/isn't just')"),
]

FORMAL_NO_CONTRACTIONS_SPEAKERS = {"ori", "thal"}
CONTRACTION_RE = re.compile(
    r"\b(?:i'm|i'll|i've|i'd|you're|you'll|you've|we're|we'll|we've|they're|they'll|"
    r"can't|won't|don't|doesn't|didn't|isn't|aren't|wasn't|weren't|haven't|hasn't|hadn't|"
    r"that's|there's|here's|it's|what's|who's|let's)\b",
    re.IGNORECASE,
)


def lint_line(line_id: str, speaker: str, text: str) -> list[str]:
    errors = []
    lower = text.lower()
    for bad in BANNED_SUBSTRINGS:
        if bad in lower:
            errors.append(f"[{line_id}] ({speaker}) banned substring {bad!r} in: {text!r}")
    for pat, label in BANNED_REGEXES:
        if re.search(pat, lower):
            errors.append(f"[{line_id}] ({speaker}) {label} in: {text!r}")
    if speaker.lower() in FORMAL_NO_CONTRACTIONS_SPEAKERS:
        m = CONTRACTION_RE.search(text)
        if m:
            errors.append(
                f"[{line_id}] ({speaker}) formal speaker uses casual contraction {m.group(0)!r} in: {text!r}"
            )
    return errors


def lint_subtitle_block(cue_id: str, sub_text: str, max_lines: int = 2, max_chars: int = 42) -> list[str]:
    errors = []
    lines = [ln.strip() for ln in sub_text.strip().splitlines() if ln.strip()]
    if len(lines) > max_lines:
        errors.append(f"[SUB {cue_id}] has {len(lines)} lines (max {max_lines}): {sub_text!r}")
    for i, ln in enumerate(lines, 1):
        if len(ln) > max_chars:
            errors.append(f"[SUB {cue_id} L{i}] length {len(ln)} > {max_chars}: {ln!r}")
    return errors


def lint_audio_spec(path: pathlib.Path) -> tuple[int, list[str]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    lines = data.get("lines", [])
    errors = []
    for item in lines:
        lid = item.get("id", "?")
        who = item.get("who", "?")
        txt = item.get("text", "")
        errors.extend(lint_line(lid, who, txt))
        sub = item.get("subtitle")
        if sub:
            # Audio spec subtitles may be unwrapped full-line text; check per-line only if explicit newlines exist
            if "\n" in sub:
                errors.extend(lint_subtitle_block(lid, sub))
    return len(lines), errors


def lint_srt(path: pathlib.Path) -> tuple[int, list[str]]:
    raw = path.read_text(encoding="utf-8").strip()
    blocks = re.split(r"\r?\n\r?\n+", raw)
    errors = []
    checked = 0
    for blk in blocks:
        parts = [p for p in blk.splitlines() if p.strip()]
        if len(parts) < 3 or "-->" not in parts[1]:
            continue
        cue_id = parts[0].strip()
        text_lines = parts[2:]
        checked += 1
        errors.extend(lint_subtitle_block(cue_id, "\n".join(text_lines)))
    return checked, errors


def lint_markdown_script(path: pathlib.Path) -> tuple[int, list[str]]:
    """Extracts bolded speaker lines from a MERIDIAN Markdown shooting script table."""
    text = path.read_text(encoding="utf-8")
    pattern = re.compile(r"\*\*([^*]+?):\*\*\s*([^|<]+)")
    errors = []
    checked = 0
    for idx, m in enumerate(pattern.finditer(text), 1):
        speaker_raw = m.group(1).strip()
        spoken = m.group(2).strip()
        who = "ori" if "ori" in speaker_raw.lower() else ("thal" if "thal" in speaker_raw.lower() else speaker_raw)
        checked += 1
        errors.extend(lint_line(f"MD-{idx}", who, spoken))
    return checked, errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Lint MERIDIAN dialogue or subtitles.")
    parser.add_argument("target", type=pathlib.Path, help="Path to audio_spec.json, SCRIPT.md, or subtitles.srt")
    args = parser.parse_args()

    if not args.target.exists():
        print(f"ERROR: file not found: {args.target}", file=sys.stderr)
        return 2

    suffix = args.target.suffix.lower()
    if suffix == ".json":
        count, errors = lint_audio_spec(args.target)
        kind = "dialogue lines"
    elif suffix == ".srt":
        count, errors = lint_srt(args.target)
        kind = "subtitle cues"
    elif suffix == ".md":
        count, errors = lint_markdown_script(args.target)
        kind = "script dialogue lines"
    else:
        print(f"ERROR: unsupported file type {suffix} (expected .json, .srt, or .md)", file=sys.stderr)
        return 2

    if errors:
        print(f"FAILED: {len(errors)} issue(s) across {count} {kind} in {args.target}:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(f"PASSED: 0 issues across {count} {kind} in {args.target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
