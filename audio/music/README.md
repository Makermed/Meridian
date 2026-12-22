# MERIDIAN — Original Lossless Soundtrack & Cue Library

All 8 original background music tracks in this directory are **48 kHz, 2-channel stereo, lossless `.flac`** files created with **ACE Music V1 Flash** and released under the [MIT License](../../LICENSE) for anyone making *MERIDIAN* episodes, trailers, audio dramas, or remixes.

---

## Cue Sheet

| File | Duration | Format | Mood & Instrumentation | Recommended Scene Usage |
|---|---:|---|---|---|
| `meridian_theme_s1.flac` | `59.0 s` | 48 kHz Stereo FLAC | Warm optimistic orchestral-synth adventure theme (primary cut) | Opening Captain's Log, main title card, Conservatory epilogues, warp-away departures, end credits |
| `meridian_theme_s2.flac` | `59.9 s` | 48 kHz Stereo FLAC | Alternate soaring main theme arrangement | Extended credits, uplifting ship launches, triumphant crew reunions |
| `bridge_science_pulse.flac` | `84.4 s` | 48 kHz Stereo FLAC | Crisp, curious, rhythmic investigative synth-strings pulse | Compass Deck briefings, scanning anomalies, Kiran/Seren deductions, lab problem-solving |
| `quiet_sun_wonder.flac` | `84.6 s` | 48 kHz Stereo FLAC | Gentle, luminous, heartfelt discovery bed | Quiet wonder, emotional backstory reveals, cosmic awe, peaceful alien habitats |
| `veridia_glass_garden.flac` | `84.6 s` | 48 kHz Stereo FLAC | Eerie crystalline shimmer & restrained mystery tension | Ancient ruins, uncanny illusions, eerie stillness, tense diplomatic puzzles |
| `menagerie_escape_action.flac` | `89.0 s` | 48 kHz Stereo FLAC | Driving kinetic orchestral-percussion adventure score | Shuttle canyon dives, rappels, timed teamwork rescues, breakout climaxes |
| `korrak_standoff_tension.flac` | `84.5 s` | 48 kHz Stereo FLAC | Heavy low brass & rhythmic standoff tension | High-stakes bridge negotiations, Varkh/Korrak face-offs, ethical crossroads |
| `ocean_awakens_climax.flac` | `89.6 s` | 48 kHz Stereo FLAC | Sweeping emotional payoff & soaring harmonic swell | Planetary awakenings, miraculous scientific payoffs, emotional Act 3 climaxes |

---

## Mixing & Ducking Guidelines (5-Bus Standard)

- **Dialogue Beds:** Target **`-26 LUFS`** under scenes and duck automatically by **`-10.0 dB`** whenever a character speaks (`-23 LUFS` on-screen dialogue).
- **Action & Departure Swells:** Allow clean musical swells up to **`-20 LUFS`** on wordless establishing shots, shuttle launches, and end credits.
- **Keep Vehicles Separate:** Route shuttle engines and thruster dives onto a dedicated Vehicle Bus (`-25` to `-16 LUFS`) so spacecraft audio sits `6–15 LU` above the score rather than getting lost.
- **Seamless Looping:** For scenes longer than `85 s`, crossfade tail-to-head by `2.0–3.0 s` in FFmpeg (`acrossfade=d=2.5:c1=tri:c2=tri`).
