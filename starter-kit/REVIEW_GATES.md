# MERIDIAN — Blind-Viewer Review Protocol (Gates 1–4 Prompt Templates)

Never trust your own eyes on a script or cut you just wrote—author blindness makes you fill in missing transitions from memory. Run these four sequential blind gates on every episode (using a human friend or a fresh LLM chat that has **zero** access to your Show Bible, outline, or prompts).

---

## Gate 1 — Blind Script Reader *(Pre-Production, Before Art or Audio)*
- **Pass Bar:** Cold-Viewer Clarity `>= 9.0/10` AND **`0` blocking jumps**.
- **Give Reviewer ONLY:** `SCRIPT.md` (no pitch, no Show Bible, no character notes).

### Copy-Paste Prompt
```text
You are a cold, first-time viewer (and an experienced children's sci-fi story editor)
reading this shooting script with ZERO prior knowledge of the show, characters, or lore.

1. Retell the entire episode plot in your own words strictly from what is on the page.
2. Flag EVERY moment where a first-time viewer or smart 10-year-old would ask:
   - "Who is that?"
   - "Where are we?"
   - "How did they get there?"
   - "Why do they already know that?"
   - "What is that object and why does it matter?"
3. Check whether every mystery, capture, or puzzle shows genuine discovery (confusion ->
   testing with senses/tools -> realization) rather than instant answers.
4. Check for robotic/AI-sounding dialogue or characters who all sound identical.
5. Score Cold-Viewer Clarity from 1 to 10, separating BLOCKING narrative jumps from MINOR polish.
```

---

## Gate 2 — Blind Storyboard & Visual Continuity Check *(Pre-Render, After Keyframes)*
- **Pass Bar:** **`0` continuity mismatches** AND **`0` unshown major plot events**.
- **Give Reviewer ONLY:** Labeled keyframe contact sheets in timeline order + subtitle list.

### Copy-Paste Prompt
```text
Inspect these ordered storyboard keyframes and subtitles as a first-time viewer.
1. Can you follow every major plot event purely from the pictures and subtitles?
   List any major beat that happens off-screen or feels skipped.
2. Audit character & vehicle continuity across every cut:
   - Seren (jet-black bob, small tapered ears, cobalt/ivory/cyan uniform) vs. Linnea
     (pale silver-white hair streak, buttoned blue/terracotta flight jacket)
   - Chief Bram (consistent curved ram horns on bare brow, NO helmet)
   - Ori (4-foot dome-headed robot, ALWAYS shorter than 12-year-old Kiran)
   - Kestrel shuttle silhouette, planet color through windows, and recurring props
3. Confirm ALL characters have closed lips and off-camera eyelines on Frame-0.
```

---

## Gate 3 — Blind External Video Watcher *(Post-Render, On Actual Rendered Footage)*
- **Pass Bar:** Cold-Viewer Clarity `>= 9.0/10`, Visual Continuity `>= 8.5/10`, **`0` HIGH defects**.
- **Give Reviewer ONLY:** Rendered subtitled `.mp4` + `.srt` (strictly NO scripts or prompts).

### Copy-Paste Prompt
```text
Watch this rendered subtitled episode cut strictly as a cold first-time viewer.
1. Inspect every cut boundary (last frame of Shot N -> first frame of Shot N+1). Flag
   any jarring spatial jump, missing visual bridge, or unearned reaction.
2. Verify physical motion in every action shot (no morphing hulls, phantom crowds,
   frozen frames, mid-air hopping, or lens-stare glitches).
3. Check character faces, hair, uniforms, lip-sync (no background mouths moving),
   and subtitle readability (1-2 lines, <= 42 chars, never covering faces).
4. Score Cold-Viewer Clarity (1-10) and Visual Continuity (1-10), categorizing findings
   as HIGH (blocking), MEDIUM (worth fixing), or LOW (minor).
```

---

## Gate 4 — Surgical Iteration Loop
1. Record `md5sum` hashes of all passing shot clips before changing anything so passing shots stay **100% byte-identical**.
2. Fix every `HIGH` and key `MEDIUM` defect (redraw a keyframe, insert a `107–175f` visual bridge shot, split an off-screen stare into a side angle, or retake one seed).
3. Re-assemble and re-submit to a fresh Gate 3 reviewer until `0` HIGH defects remain.
