# Episode 1: *The Glass Garden* (Reference Episode)

*The Glass Garden* is the inaugural reference episode of **MERIDIAN**—produced end-to-end using the open pipeline documented in [docs/PRODUCTION_PROCESS.md](../../docs/PRODUCTION_PROCESS.md) and released under the [MIT License](../../LICENSE) so new creators can study a complete, blind-tested shooting script, subtitle track, and visual continuity contact sheet.

---

## Episode Specs
- **Runtime:** `11:06.0` (`666.042 s`, `15,985` frames at `24 fps CFR`)
- **Resolution & Upscaling:** `1920×1080` H.264 High (`CRF 16`, `bt709`), mastered from native `768×432` renders via pure CPU **`Lanczos + CAS 0.18`** + native 1080p title/credits cards and `libass` subtitles
- **Shot Count:** `74` animated shots + native `1080p` Opening Title (`156f`) and End Credits (`432f`)
- **Audio Master:** 5-bus FFmpeg mix (`-16.2 LUFS`, `-1.7 dBTP`, `0` clipped AAC samples, `0`-sample WAV drift)
- **Subtitles:** `165` timed cues (`1–2` lines, `<= 42` chars/line) in [`subtitles_en.srt`](./subtitles_en.srt)
- **Blind Review Outcome:** Passed Gate 1 (Blind Script Reader `>= 9.0/10`), Gate 2 (Visual Continuity), and Gate 3/4 (Blind External Video Watcher, `0` HIGH defects)

---

## Story & Allegory Notes

Tracking a 200-year-old distress ping from the lost survey ship *Horizon* to the orange volcanic ruins of **Veridia IV**, *CSV Meridian*'s away team springs a trap that drops Captain Will Prescott underground and locks *Meridian* in orbit. Beneath the stone, **Archon Thal** and the Keepers offer every crew member a tailored, painless memory illusion:
- **Will Prescott** back on his 2341 racing sloop *Northwind*—winning the regatta without tearing his shoulder to save three sailors (broken by testing the **bone-dry hemp rope**).
- **Seren Vael** back in the Vaelari High Lattice—applauded by elders who once demanded she round off an inconvenient drift error (broken by tapping a crystal column with her brass hammer and catching a **`312 Hz` vs. `314 Hz` acoustic flaw**).
- **Dr. Hank Beaumont** in a spotless Sol Orbital Triage Dock with zero coughing patients (broken by pulling a **physically warm monitor cable**).
- **Kiran & Tavi** in a sunny underground rose garden (broken by **wrong-way bench shadows**, **Ori's non-biological optical sensors**, and Kiran sketching the **narrowing load-truss pylon spacing**).

### Contemporary Allegory (Pillar #4)
Beneath its family-friendly adventure, *The Glass Garden* explores a deeply contemporary question: **the seduction of curated, frictionless comfort—whether algorithmic feeds, manufactured consensus, or comforting illusions—versus the messy, bruised autonomy of real life and real growth.** Archon Thal's tragedy isn't mustache-twirling evil; it is fear of grief curdled into control, hiding decades of rusting pipes behind a pretty wall.

---

## Files in This Folder
- [`ep01_the_glass_garden_ref.mp4`](./ep01_the_glass_garden_ref.mp4) — Complete playable reference copy of Episode 1 (`1280×720` 2-pass H.264 High, `24 fps CFR`, `11:06`, `~83.3 MiB`, derived from the canonical `Lanczos + CAS 0.18` 1080p subtitled master with `+faststart` and `-16.2 LUFS` stereo AAC audio)
- [`SCRIPT.md`](./SCRIPT.md) — Complete shooting script (scene summaries, shot durations, animation modes, visual descriptions, dialogue, and 5-bus audio cues)
- [`subtitles_en.srt`](./subtitles_en.srt) — Broadcast-timed English subtitles (`165` cues)
- **Full 74-Shot Contact Sheet:** [`../../art/locations/ep1_glass_garden_1080p_contact.jpg`](../../art/locations/ep1_glass_garden_1080p_contact.jpg)
