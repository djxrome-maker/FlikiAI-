# REVIEW: pass 1 (25 s hook preview)

Rendered: `renders/I_Dont_F_With_Keys_hook_preview_1080x1920_30fps.mp4` (local only, see README).
1080 x 1920, H.264 yuv420p, 30/1 fps, 750 frames, 25.000 s, AAC 48 kHz stereo, 26.0 MB,
-14.7 LUFS integrated, LRA 1.7 LU. `hyperframes check`: 0 errors, 0 warnings, 0 info.

## Creative calls

- **Built the brief as written**, not the skill's three alternative storylines. The brief named
  the shot order (buttons -> boards -> car -> truck hero, plus a lean-in and one actresses-only
  cutaway). Storylines not built: a one-world performance piece in the quarry; a "keyless" heist
  told in order (tunnel, car, button, drive-off); a world-hopping montage cut every beat.
- **Hook window**: song 78.032 -> 103.032 s, the first of two identical 8-line hooks (78.07 and
  183.60 s). It starts on the beat-return after a 1.5 s drop-out, so frame 0 hits hard.
- **Hero stage** = IMG_4213 (truck roof): opens, returns at the start of the hook's second half,
  closes. Each return hits harder: push, then a +9% punch on the hand-down, then a slam held 1.6 s.
- **Moving transition** = IMG_4214 (silver car) between two whips built from the registry's
  `whip-pan-cut`. Both whips travel left, the way the car is driving. Peak velocity lands on b16
  and b20.
- **Breathing room**: one actresses-only hold (73DBD861, 3.23 s, dead still) at the top of the
  hook's second half, and a still lean-in (IMG_4209). Both are marked `data-hold`.
- **Kept out**: grades, grain, vignettes, glow, text, lip-sync. The colour is the stills' own.
- **Extra performance shots** (not named in the brief), used so the second half has a new picture
  on every strong accent: IMG_4215, 7848BF0A, 3C2607DE, 78FD6665.

## Measured vs looked at

- **Measured**: song sections, beat grid (149.6 BPM), onsets, and a vocal-only repetition
  analysis (REPET-SIM stem). It shows hook line N matching line N of the second hook at
  0.36-0.72 similarity, against 0.2 or less for other pairs. Output loudness was measured. In the
  rendered file the onsets fall at 1.595 / 2.43 / 6.46 / 16.915 / 17.72 s, within 3-13 ms of the
  planned cut, punch and whip frames. Cut frames were decoded on both sides (47/48, 95/96,
  289/290, 531/532): exact.
- **Looked at**: review beat sheets, all 13 seam strips, phone-width sheet, punch frames before
  and after, and a 100% face crop at the tightest scale (1.31x source): sharp.
- **Not checked**: the sound was measured, not heard. **The lyrics were not transcribed.** No
  speech model could load here (model hosts are blocked by the network policy), so the
  "I only use buttons" and kickflip cues are inferred placements.

## Notes

- P1 · t=1.60 s · s02-buttons · "I only use buttons" placed at 79.63 s (2nd half of hook line 1)
  from syllable density and the line's strongest onset → confirm the timestamp; if it's line 2
  (81.24 s), move s02 to 3.20 s and s03 to 6.47 s.
- P1 · t=3.20 s · s03-skate · kickflip bar assumed to be hook line 2 (81.24 s) → confirm.
- P2 · t=0.00 s · s01-hero-a · the thumbnail frame is the wide roof shot; his face is small at
  phone size → if the thumbnail matters more than the hook order, open on s02 instead.
- P2 · t=24.6-25.0 s · audio · the 0.4 s fade trims the last ~0.4 s of hook line 8 → a 25.8 s
  cut would land the full hook (needs the length to move off 25 s).

## Weakest shot

s05-lean-in: it lands at the end of a whip and holds only 1.33 s, so the "lean-in" barely
registers before the hero returns. With more time: give it the full b20-b24 (1.6 s) by shortening
the car hold, or swap in the generated 4 s motion clips (prompts in `prompts/`) for the car, the
boards and the roof, which would carry the edit far more than stills.

## Warnings kept on purpose

None open. Six `container_overflow` infos (camera wrappers overhanging during pushes) were
resolved with `data-layout-allow-overflow` on the wrappers only.
