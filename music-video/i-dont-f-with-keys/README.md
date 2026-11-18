# "I Don't F With Keys": 25 s vertical hook preview (HyperFrames)

An editable HyperFrames timeline. 16 stills + the WAV become a 1080 × 1920, 30 fps music-video
preview: text-free, no lip-sync, hard cuts on the beat, subtle camera moves, deliberate holds.

- `index.html`: the root timeline (one scene host per shot + the song)
- `compositions/`: one scene per shot. Camera moves live inside each scene, so moving or trimming
  a scene keeps its move.
- `SPEC.md`: the plan with numbers. `REVIEW.md`: what was checked and the open notes.
- `exports/timeline.json`, `exports/cut-list.csv`: the cut list for other tools
- `prompts/image-to-video-prompts.md`: 4 s image-to-video prompts for IMG_4214, IMG_4210, IMG_4213

## Media is not in git

This repository is public, so the unreleased track, the stills and the renders are kept out
(`.gitignore`). To render, put them back at these exact paths:

- `assets/audio/I_Dont_F_With_Keys.wav`
- `assets/stills/` holds the 16 stills under their original names (`IMG_4209.png` … `IMG_4216.png`,
  `52BEF101-F5D7-4D79-ACE3-27B488EF8DD4.png`, `73DBD861-D301-4F7B-A4CC-35930B11C67B.png`,
  `3C2607DE-F600-43A5-A008-34DEF6A56BF6.png`, `7848BF0A-558A-41FA-8D58-12E69D35B043.png`,
  `78FD6665-6CDD-42B2-B54C-EE27A2F43148.png`; also present but unused in this cut:
  `056D0000-…`, `88DF4DCB-…`, `FFA68472-…`, `IMG_4211.png`, `IMG_4212.png`, `IMG_4216.png`)

## Key cut times

Song time = 78.032 s + preview time. Frames at 30 fps.

| # | Preview | Frame | Song | Shot | Source file | Lands on |
|---|---|---|---|---|---|---|
| 1 | 0:00.000 | 0 | 1:18.03 | Hero: truck roof | IMG_4213.png | hook downbeat after the drop |
| 2 | 0:01.600 | 48 | 1:19.63 | Push-button close-up | 52BEF101-F5D7-4D79-ACE3-27B488EF8DD4.png | "I only use buttons" (**proposed**) |
| · | 0:02.433 | 73 | 1:20.47 | punch-in on the press | same | press accent |
| 3 | 0:03.200 | 96 | 1:21.23 | Three boards, low track | IMG_4210.png | kickflip bar (**proposed**) |
| 4 | 0:06.467 | 194 | 1:24.50 | whip in (peak) → silver car | IMG_4210 → IMG_4214.png | b16 accent |
| 5 | 0:08.067 | 242 | 1:26.10 | whip out (peak) → lean-in | IMG_4214 → IMG_4209.png | b20 |
| 6 | 0:09.667 | 290 | 1:27.70 | Hero returns | IMG_4213.png | b24, line 4 |
| · | 0:11.333 | 340 | 1:29.37 | punch: hand down on the beat | same | b28 |
| 7 | 0:12.900 | 387 | 1:30.93 | Actresses-only hold | 73DBD861-D301-4F7B-A4CC-35930B11C67B.png | b32, hook 2nd half |
| 8 | 0:16.133 | 484 | 1:34.17 | Close-up, basalt coast | IMG_4215.png | b40 |
| 9 | 0:17.733 | 532 | 1:35.77 | Rocky shore | 7848BF0A-558A-41FA-8D58-12E69D35B043.png | b44, hardest hit |
| 10 | 0:19.300 | 579 | 1:37.33 | Blue-hour dance | 3C2607DE-F600-43A5-A008-34DEF6A56BF6.png | b48 |
| 11 | 0:20.933 | 628 | 1:38.97 | Salt flat, all five | 78FD6665-6CDD-42B2-B54C-EE27A2F43148.png | b52 |
| 12 | 0:22.567 | 677 | 1:40.60 | Hero closes | IMG_4213.png | b56, line 8 |
| · | 0:23.367 | 701 | 1:41.40 | slam, hold to end | same | b58 |
| end | 0:25.000 | 750 | 1:43.03 | 0.4 s audio fade | | |

**Proposed cues:** the lyric words were not transcribed. To shift a cue, drag that scene in the
HyperFrames desktop app, or tell the editor the timestamp and re-cut.

## Commands (run in this folder)

```bash
npx hyperframes preview --background   # editable preview at http://127.0.0.1:3002
npx hyperframes check --json           # lint + runtime + layout + craft
npx hyperframes render --quality looks --fps 30 -o renders/preview.mp4
```
