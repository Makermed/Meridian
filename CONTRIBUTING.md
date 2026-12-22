# Contributing to *MERIDIAN*

*MERIDIAN* is an open-source animated sci-fi universe released under the [MIT License](./LICENSE). Whether you are a writer, illustrator, 3D/2D animator, composer, voice actor, open-source developer, teacher, or parent making an episode with your kids, you are welcome aboard *CSV Meridian*.

---

## Two Ways to Create With *MERIDIAN*

### 1. Fork & Publish Independently (Zero Gatekeepers)
Because the entire universe—characters, ship, lore, concept art, character sheets, music, and scripts—is MIT-licensed, you are always free to fork this repository and publish your own episodes, comics, audio dramas, games, or classroom projects anywhere (YouTube, PeerTube, festivals, podcasts, or commercial releases) simply by preserving the MIT copyright notice.

### 2. Contribute to the Official Community Repository
Want your episode script, character turnaround, new alien species, music cue, pipeline tool, or finished community episode linked or merged into the main repository? Open a Pull Request!

#### What We Love to Merge
- **Original Episode Scripts** (using `starter-kit/episode_template.py`) that pass `starter-kit/lint_dialogue.py` and Gate 1 Blind Script Review.
- **New Original Music Cues** (48 kHz stereo lossless `.flac` or `.wav`) written in the warm orchestral-synth sonic palette of *MERIDIAN* and contributed under MIT.
- **New Location References, Alien Cultures & Prop Sheets** painted in **Style A (Warm Painterly 2.5D)** with zero readable text/watermarks.
- **Pipeline Improvements** — better local Qwen3-TTS / Chatterbox / Kokoro-82M voice tooling, Blender previs rigs, FFmpeg 5-bus mixing templates, subtitle tools, or non-English subtitle translations!
- **Community Episode Index Entries** — links to completed fan/indie episodes that honor the Five Guidelines.

### 3. Join the Writers' Room (GitHub Discussions)
Have an idea for Episode 2+, a contemporary allegory, a lore question, or a work-in-progress animatic? Start a thread in **[GitHub Discussions](https://github.com/Makermed/Meridian/discussions)**:
- **Ideas (Plot Pitches):** Pitch episode concepts, STEM puzzles, and Three-Point Compass dilemmas using our structured Plot Pitch form.
- **Show and Tell:** Share finished cuts, fan art, voice reels, or music remixes.
- **Q&A:** Ask technical questions about Qwen3-TTS, Chatterbox, Kokoro-82M, the RTX 4090 ComfyUI setup, Blender previs, or FFmpeg mastering.

---

## Community Canon Checklist (Before Opening a PR)

Before submitting a story, script, or finished episode for the community index, please check:

1. **Five Creative Guidelines Check** ([docs/CREATIVE_GUIDELINES.md](./docs/CREATIVE_GUIDELINES.md)):
   - [ ] Solves the core problem through ethical teamwork and real scientific reasoning.
   - [ ] Celebrates curiosity and exploration of the unknown universe.
   - [ ] Appropriate for ages 8–12 and family co-viewing.
   - [ ] If tackling a contemporary political or social theme, handles it through thoughtful sci-fi allegory rather than partisan lecturing.
   - [ ] Keeps every recurring cast member consistent with [docs/CHARACTER_PROFILES.md](./docs/CHARACTER_PROFILES.md).
2. **Automated Checks:**
   - [ ] `python3 starter-kit/lint_dialogue.py <your_script_or_spec>` exits with `0` hits.
   - [ ] Every subtitle cue is `1–2` lines and `<= 42` characters per line.
3. **Blind-Viewer Review (Recommended):**
   - [ ] At least one fresh reader (who has *not* read your outline) reviewed the script using Gate 1 in [starter-kit/REVIEW_GATES.md](./starter-kit/REVIEW_GATES.md) and confirmed zero confusing plot jumps.
4. **Licensing & Attribution:**
   - [ ] All contributed assets (text, art, music, audio, code) are your original work or compatibly MIT/CC0-licensed so they can be shared under this repository's [MIT License](./LICENSE).
   - [ ] Disclose all tools and generative models used in a short `PRODUCTION_NOTES.md` inside your episode folder—radical transparency is part of *MERIDIAN*'s DNA.

---

## Respectful Collaboration

Model the Compass Deck: debate ideas candidly, critique the work rather than the person, welcome newcomers and young creators, and celebrate being wrong when better evidence shows up.
