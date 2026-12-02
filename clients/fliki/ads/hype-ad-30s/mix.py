"""Mixes voiceover, ducked music and timed sound effects, then muxes them onto the rendered video.

Usage: python3 mix.py <audio_dir> <silent_video.mp4> <out.mp4>
<audio_dir> must contain: vo.mp3 music.mp3 whoosh.mp3 impact.mp3 typing.mp3 chime.mp3 glitch.mp3 riser.mp3
"""
import subprocess
import sys

AUDIO, VIDEO, OUT = sys.argv[1:4]
DUR = 29.5
VO_OFFSET = 0.35  # the visuals assume the voiceover starts 0.35s in

# (file, start second in the final video, volume)
CUES = [
    ("glitch", 0.45, 0.8), ("impact", 0.50, 1.0), ("impact", 0.83, 0.5),
    ("whoosh", 1.72, 0.8), ("whoosh", 3.82, 0.45), ("whoosh", 5.26, 0.45),
    ("whoosh", 6.47, 0.8), ("impact", 6.63, 0.7), ("impact", 7.59, 0.7), ("impact", 8.55, 0.7),
    ("whoosh", 9.91, 0.8), ("typing", 10.07, 0.55), ("chime", 11.60, 0.45),
    ("whoosh", 11.87, 0.8), ("chime", 12.70, 0.45),
    ("riser", 14.27, 0.8), ("impact", 16.27, 1.0),
    ("chime", 17.07, 0.4), ("chime", 17.79, 0.4), ("chime", 18.51, 0.4), ("chime", 19.39, 0.9),
    ("whoosh", 19.93, 0.8), ("whoosh", 21.11, 0.5), ("whoosh", 21.87, 0.5), ("whoosh", 22.63, 0.5),
    ("glitch", 24.63, 0.6), ("whoosh", 24.85, 0.8), ("impact", 25.23, 0.9), ("chime", 26.27, 0.7),
]

names = ["vo", "music", "whoosh", "impact", "typing", "chime", "glitch", "riser"]
idx = {n: i + 1 for i, n in enumerate(names)}  # input 0 is the video
cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", VIDEO]
for n in names:
    cmd += ["-i", f"{AUDIO}/{n}.mp3"]

f = []
f.append(f"[{idx['vo']}:a]aformat=sample_rates=48000:channel_layouts=stereo,adelay={int(VO_OFFSET*1000)}:all=1,"
         f"apad,atrim=0:{DUR},asplit=2[vo][vosc]")
f.append(f"[{idx['music']}:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{DUR},apad,atrim=0:{DUR},"
         f"volume=0.55,afade=t=in:d=0.25,afade=t=out:st={DUR-1.6}:d=1.6[mus]")
f.append("[mus][vosc]sidechaincompress=threshold=0.025:ratio=7:attack=15:release=280:makeup=1[duck]")

uses = {}
for n, _, _ in CUES:
    uses[n] = uses.get(n, 0) + 1
for n, k in uses.items():
    outs = "".join(f"[{n}{j}]" for j in range(k))
    f.append(f"[{idx[n]}:a]aformat=sample_rates=48000:channel_layouts=stereo,asplit={k}{outs}")
seen, labels = {}, []
for i, (n, t, v) in enumerate(CUES):
    j = seen.get(n, 0)
    seen[n] = j + 1
    f.append(f"[{n}{j}]volume={v},adelay={int(t*1000)}:all=1[c{i}]")
    labels.append(f"[c{i}]")

f.append(f"[vo][duck]{''.join(labels)}amix=inputs={2+len(labels)}:normalize=0:dropout_transition=0,"
         f"atrim=0:{DUR},alimiter=limit=0.95,loudnorm=I=-14:TP=-1.5:LRA=11[aout]")

cmd += ["-filter_complex", ";".join(f), "-map", "0:v", "-map", "[aout]",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", "-t", str(DUR), OUT]
subprocess.run(cmd, check=True)
print("wrote", OUT)
