#!/usr/bin/env python3
"""MERIDIAN — Single Source of Truth (SSOT) Episode Starter Template.

Copy this file to start a brand-new MERIDIAN episode. Keeping your keyframe setups,
dialogue lines, SFX, music cues, and shot timeline in one file prevents orphaned art,
broken audio IDs, and AI-cliché dialogue before you spend a single render minute.

Outputs written to starter-kit/out/ (or --out-dir):
  - SCRIPT.md       (Formatted shooting script ready for Gate 1 Blind Review)
  - shots.json      (Shot timeline & Style A keyframe job manifest)
  - audio_spec.json (Cast voice & SFX spec ready for starter-kit/generate_voices.py)

Usage:
  python3 starter-kit/episode_template.py
"""
import argparse
import json
import pathlib
import sys

# Allow importing sibling lint_dialogue.py from any working directory
THIS_DIR = pathlib.Path(__file__).resolve().parent
REPO_ROOT = THIS_DIR.parent
sys.path.insert(0, str(THIS_DIR))
from lint_dialogue import lint_line  # noqa: E402

# =============================================================================
# 1. EPISODE METADATA
# =============================================================================
EPISODE_CODE = "EP_SAMPLE"
EPISODE_TITLE = "The Prime-Number Moon (Starter Sample)"
EPISODE_NUMBER = "Community Sample"

# =============================================================================
# 2. LOCKED STYLE A PROMPT PREFIXES (Warm Painterly 2.5D — ZERO glossy 3D CGI!)
# =============================================================================
STYLE_25D = (
    "Warm painterly 2.5D stylized animated feature film still: rich hand-painted visible brushwork, "
    "gouache and watercolor canvas texture, sunlit warm palettes, expressive hand-drawn linework and "
    "silhouettes, cinematic lighting, crisp readable faces and uniforms "
    "(STRICTLY hand-painted 2.5D illustration look, NEVER smooth plastic 3D CGI dolls). Zero readable text, "
    "no letters, no numbers, no watermarks, no UI labels. Landscape 16:9 framing (1536x896). "
    "Every character starts with lips strictly closed and angled 35-45 degrees off-camera (never staring into lens). "
)

SPACE_25D = (
    "Sweeping painterly 2.5D animated sci-fi feature film still: rich hand-painted gouache brushwork, "
    "atmospheric planetary clouds, crisp expressive spacecraft painting, cinematic "
    "warm-amber and turquoise-cyan lighting, dramatic scale. Zero readable text, no letters, no watermarks. "
    "Landscape 16:9 framing (1536x896). "
)

# Locked visual reference paths (relative to repository root; keep <= 5 refs per keyframe!)
REFS = {
    "meridian": "art/concept/mockup_meridian_hero.jpg",
    "kestrel": "art/vehicles/kestrel_shuttle.png",
    "compass_deck": "art/locations/compass_deck_briefing.png",
    "conservatory": "art/locations/conservatory_wide.png",
    "prescott": "art/characters/prescott.png",
    "seren": "art/characters/seren.png",
    "hank": "art/characters/hank.png",
    "lin": "art/characters/lin.png",
    "bram": "art/characters/bram.png",
    "kiran": "art/characters/kiran.png",
    "tavi": "art/characters/tavi.png",
    "ori": "art/characters/ori.png",
}

NAMES = {
    "prescott": "Capt. Will Prescott",
    "seren": "Cmdr. Seren Vael",
    "hank": "Dr. Hank Beaumont",
    "lin": "Lt. Cmdr. Linnea Sato",
    "bram": "Chief Bram Torv",
    "kiran": "Kiran Malik",
    "tavi": "Tavi Korr",
    "ori": "Ori (O.R.I.O.N.)",
}

# =============================================================================
# 3. KEYFRAME SETUPS (Pass-2 frames; max 5 reference attachments per setup!)
# =============================================================================
SETUPS = {
    "S1A_orbit_approach": {
        "prefix": "SPACE_25D",
        "refs": ["meridian"],
        "prompt": (
            "CSV Meridian (matching Picture 1 exactly, needle-prowed ivory hull and glowing cyan-copper "
            "Alcubierre Drive Ring) glides calmly in high orbit above a pale sapphire ice-moon surrounded "
            "by shimmering amber dust rings and distant golden starlight."
        ),
    },
    "S1B_bridge_briefing": {
        "prefix": "STYLE_25D",
        "refs": ["compass_deck", "prescott", "seren", "hank"],
        "prompt": (
            "Inside Meridian's sunlit timber-and-brass Compass Deck (matching Picture 1 architecture and "
            "hanging brass lamps), around the glowing central holographic star-chart of the ringed ice-moon: "
            "Cmdr. Seren Vael (left, Picture 3, jet-black bob, small tapered ears, midnight-cobalt/ivory/cyan "
            "uniform) holds a glowing spectral graph while Capt. Will Prescott (center, Picture 2) and "
            "Dr. Hank Beaumont (right, Picture 4, open ivory medical coat over emerald-teal tunic) lean in "
            "listening attentively. All three keep lips closed and gaze at the chart or each other."
        ),
    },
    "S1C_kiran_ori_console": {
        "prefix": "STYLE_25D",
        "refs": ["compass_deck", "kiran", "ori"],
        "prompt": (
            "Medium two-shot at a brass science desk along the edge of Meridian's sunlit Compass Deck "
            "(matching Picture 1): 12-year-old Kiran Malik (left, Picture 2, blue vest, open pencil "
            "sketchbook held up) points eagerly toward a prime-number harmonic chart while 4-foot ivory-and-brass "
            "robot Ori (right, Picture 3, clearly shorter than Kiran, glowing turquoise optic eyes) tilts its "
            "domed head studying the sketch. Lips closed, three-quarter angles toward each other."
        ),
    },
}

# =============================================================================
# 4. DIALOGUE LINES (id -> (speaker_key, direction_tag, spoken_text, subtitle_text))
#    NOTE: Human crew & Bram use natural contractions; Ori uses formal uncontracted speech!
# =============================================================================
LINES = {
    "s1_pres_log": (
        "prescott",
        "calm reflective Captain's Log",
        "Captain's log, Meridian. We're entering orbit around Kelva Nine, a frozen rim moon broadcasting a steady mathematical pulse from beneath three kilometers of ice.",
        "Captain's log, Meridian. We're orbiting\nKelva Nine, where a pulse rises under ice.",
    ),
    "s1_seren_brief": (
        "seren",
        "crisp analytical poise",
        "The signal repeats in prime intervals every eleven seconds, Captain. Natural geothermal vents do not count primes.",
        "The signal repeats in prime intervals.\nNatural vents do not count primes.",
    ),
    "s1_hank_reply": (
        "hank",
        "warm dry Southern humor",
        "Well, if somebody down there is knocking on the ceiling, let's check the ice thickness before we go kicking in their skylight.",
        "If somebody's knocking down there,\nlet's check the ice before we knock back.",
    ),
    "s1_ori_check": (
        "ori",
        "earnest polite synthetic cadence",
        "Kiran's sketch matches the third harmonic wave. It is either a distress signal or an exceptionally polite glacier.",
        "Kiran's sketch matches the third harmonic.\nEither a signal, or a polite glacier.",
    ),
}

# =============================================================================
# 5. SFX & MUSIC CUES (Reusable lossless FLACs in audio/music/)
# =============================================================================
MUSIC_CUES = {
    "meridian_theme": "audio/music/meridian_theme_s1.flac",
    "bridge_science_pulse": "audio/music/bridge_science_pulse.flac",
    "quiet_sun_wonder": "audio/music/quiet_sun_wonder.flac",
}

SFX = {
    "alcubierre_whoosh": (4, "Warm resonant low-frequency starship drive hum gliding gently in deep space"),
    "bridge_chime_soft": (2, "Soft warm brass harmonic scanner chime on a sunlit starship bridge"),
}

# =============================================================================
# 6. SHOT TIMELINE (Scenes -> List of shots)
#    Tuple: (shot_id, setup_id, seconds<=8, motion_prompt, on_screen_line_id_or_None, mix_directives)
# =============================================================================
SCENES = [
    (
        "S1",
        "ACT 1 · ORBITAL ARRIVAL & THE PRIME-NUMBER PULSE",
        "CSV Meridian arrives at ringed ice-moon Kelva Nine. Prescott logs the mystery while Seren, Hank, Kiran, and Ori verify that the subsurface signal counts prime numbers.",
        [
            (
                "EP-S1-01",
                "S1A_orbit_approach",
                8,
                "Slow majestic orbital glide: CSV Meridian drifts smoothly from left to right above sapphire ice-moon Kelva Nine while its cyan Alcubierre Drive Ring pulses softly. Static wide space framing, zero cuts.",
                None,
                ["line s1_pres_log off", "sfx alcubierre_whoosh", "music meridian_theme intro"],
            ),
            (
                "EP-S1-02",
                "S1B_bridge_briefing",
                7,
                "Static medium bridge three-shot around the holo-chart. Only Cmdr. Seren Vael (left) speaks crisply angled three-quarter toward Prescott; Prescott (center) and Hank (right) listen attentively with lips strictly closed throughout.",
                "s1_seren_brief",
                ["sfx bridge_chime_soft", "music bridge_science_pulse enter"],
            ),
            (
                "EP-S1-03",
                "S1B_bridge_briefing",
                7,
                "Static medium bridge three-shot around the holo-chart. Only Dr. Hank Beaumont (right) speaks warmly angled three-quarter toward Prescott and Seren with a wry half-smile; Prescott and Seren listen with lips strictly closed throughout.",
                "s1_hank_reply",
                ["music bridge_science_pulse bed"],
            ),
            (
                "EP-S1-04",
                "S1C_kiran_ori_console",
                7,
                "Static medium two-shot at the science desk. Ori (right) tilts its domed head politely while its turquoise optic eyes pulse softly in time with speech angled toward Kiran; Kiran (left) grins nodding over his sketchbook with lips strictly closed.",
                "s1_ori_check",
                ["music quiet_sun_wonder enter"],
            ),
        ],
    ),
]


def validate_all() -> None:
    # 1. Anti-AI Dialogue Linter
    lint_errors = []
    for lid, (who, _tag, spoken, _sub) in LINES.items():
        lint_errors.extend(lint_line(lid, who, spoken))
    if lint_errors:
        raise SystemExit("Anti-AI Dialogue Linter FAILED:\n  - " + "\n  - ".join(lint_errors))

    # 2. Setup reference budget & asset existence checks
    for sid, cfg in SETUPS.items():
        refs = cfg["refs"]
        assert 1 <= len(refs) <= 5, f"Setup {sid} has {len(refs)} refs (max 5 allowed)"
        for r in refs:
            assert r in REFS, f"Setup {sid} references unknown ref key {r!r}"
            full_path = REPO_ROOT / REFS[r]
            assert full_path.exists(), f"Missing reference asset for {r!r}: {full_path}"

    # 3. Shot timeline integrity (zero orphaned setups or unused lines)
    used_setups = set()
    used_lines = set()
    seen_shots = set()
    for _sc_id, _title, _summary, shots in SCENES:
        for shid, setup, sec, _motion, guide, mix in shots:
            assert shid not in seen_shots, f"Duplicate shot ID: {shid}"
            assert setup in SETUPS, f"Shot {shid} references unknown setup: {setup}"
            assert 1 <= sec <= 8, f"Shot {shid} duration {sec}s exceeds 8s single-clip cap (chain 2 parts instead)"
            seen_shots.add(shid)
            used_setups.add(setup)
            if guide:
                assert guide in LINES, f"Shot {shid} references unknown line: {guide}"
                used_lines.add(guide)
            for m in mix:
                if m.startswith("line "):
                    lid = m.split()[1]
                    assert lid in LINES, f"Shot {shid} mix references unknown line: {lid}"
                    used_lines.add(lid)

    unused_setups = set(SETUPS) - used_setups
    unused_lines = set(LINES) - used_lines
    assert not unused_setups, f"Unused SETUPS: {sorted(unused_setups)}"
    assert not unused_lines, f"Unused LINES: {sorted(unused_lines)}"


def export_artifacts(out_dir: pathlib.Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    voices_cfg = json.loads((REPO_ROOT / "audio/voices.json").read_text(encoding="utf-8"))

    # 1. Export SCRIPT.md
    md = [
        f"# MERIDIAN · {EPISODE_NUMBER} — *{EPISODE_TITLE}* (Shooting Script)",
        "",
        f"Generated from `{pathlib.Path(__file__).name}` (Anti-AI Dialogue Linter PASSED · Zero Orphan Setups).",
        "Visual Style: **Style A — Warm Painterly 2.5D Stylized Animation**.",
        "",
    ]
    total_sec = 0
    for sc_id, title, summary, shots in SCENES:
        md.extend([f"## {sc_id} · {title}", "", summary, ""])
        md.append("| Shot | Setup | s | Picture / Motion | Dialogue (On Screen) | Mix / Off-Screen |")
        md.append("|---|---|---:|---|---|---|")
        for shid, setup, sec, motion, guide, mix in shots:
            total_sec += sec
            on_screen = ""
            if guide:
                who, _tag, txt, _sub = LINES[guide]
                on_screen = f"**{NAMES[who]}:** {txt}"
            mix_parts = []
            for m in mix:
                if m.startswith("line "):
                    lid = m.split()[1]
                    who, _tag, txt, _sub = LINES[lid]
                    mix_parts.append(f"**{NAMES[who]} (off):** {txt}")
                else:
                    mix_parts.append(m)
            md.append(f"| {shid} | {setup} | {sec} | {motion} | {on_screen} | {'<br>'.join(mix_parts)} |")
        md.append("")
    md.append(f"**Estimated Picture Runtime:** `{total_sec}s` (`{total_sec // 60}m {total_sec % 60:02d}s`)")
    (out_dir / "SCRIPT.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    # 2. Export audio_spec.json (uses open-source Kokoro-82M & MiniMax presets from audio/voices.json!)
    audio_spec = {
        "episode_code": EPISODE_CODE,
        "episode_title": EPISODE_TITLE,
        "voices_source": "audio/voices.json",
        "voices": voices_cfg["cast"],
        "lines": [
            {"id": lid, "who": who, "direction": tag, "text": txt, "subtitle": sub}
            for lid, (who, tag, txt, sub) in LINES.items()
        ],
        "sfx": [{"id": sid, "seconds": s, "prompt": p} for sid, (s, p) in SFX.items()],
        "music_cues": MUSIC_CUES,
    }
    (out_dir / "audio_spec.json").write_text(json.dumps(audio_spec, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # 3. Export shots.json
    prefix_map = {"STYLE_25D": STYLE_25D, "SPACE_25D": SPACE_25D}
    shots_manifest = {
        "show": "MERIDIAN",
        "episode_code": EPISODE_CODE,
        "episode_title": EPISODE_TITLE,
        "fps": 24,
        "upscale_standard": "Lanczos + CAS 0.18 (1920x1080 CPU)",
        "keyframe_jobs": [
            {
                "setup": sid,
                "refs": [REFS[r] for r in cfg["refs"]],
                "prompt": prefix_map[cfg["prefix"]] + cfg["prompt"],
            }
            for sid, cfg in SETUPS.items()
        ],
        "scenes": [
            {
                "id": sc_id,
                "title": title,
                "summary": summary,
                "shots": [
                    {
                        "id": shid,
                        "setup": setup,
                        "seconds": sec,
                        "motion_prompt": motion,
                        "guide_line": guide,
                        "mix": mix,
                    }
                    for shid, setup, sec, motion, guide, mix in shots
                ],
            }
            for sc_id, title, summary, shots in SCENES
        ],
    }
    (out_dir / "shots.json").write_text(json.dumps(shots_manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(f"MERIDIAN SSOT PASSED & EXPORTED -> {out_dir}")
    print(f"  Setups: {len(SETUPS)} | Dialogue lines: {len(LINES)} | Shots: {sum(len(s[3]) for s in SCENES)} | Runtime: {total_sec}s")


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate and export a MERIDIAN SSOT episode script.")
    parser.add_argument("--out-dir", type=pathlib.Path, default=THIS_DIR / "out", help="Output directory")
    args = parser.parse_args()
    validate_all()
    export_artifacts(args.out_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
