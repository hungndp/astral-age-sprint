#!/usr/bin/env python3
"""Build video.mp4 for 'Astral Age Sprint: One Minute of Star Magic'.

Assembles a 56.5s vertical (1080x1920, 30fps, H.264) video from the 8
generated stills in assets/ (one continuous 60s story arc, heroine Lyra),
each shot ~7.5s with a slow Ken Burns pan and a 0.5s crossfade into the
next shot, plus a fully synthesized original ambient soundtrack made with
ffmpeg sine sources only (no borrowed audio).

Run:  python3 build_video.py        (from this repo root)
Out:  video.mp4
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")
OUT = os.path.join(HERE, "video.mp4")

# The 8 stills, in story order. Filenames are the media-generation outputs.
SCENES = [
    "scene1-opening-medium-v2.1-grain.webp",
    "scene2-constellation-map-v2-grain.webp",
    "scene3-star-orb-v2-grain.webp",
    "scene4-neon-portal-v2-grain.webp",
    "scene5-temple-wide-v2-grain.webp",
    "scene6-star-whale-v2-grain.webp",
    "scene7-star-heart-v2-grain.webp",
    "scene8-dawn-closing-v2-grain.webp",
]

FPS = 30
SHOT = 7.5          # seconds per shot
FADE = 0.5          # crossfade seconds between shots
W, H = 1080, 1920
# Overscan canvas the pan moves inside (20% larger than the frame).
OW, OH = 1296, 2304

# Pan direction per scene: (x_expr, y_expr) over input frame index `n`
# (0..224). Alternating directions keep the sequence visually varied.
PANS = [
    ("(1296-1080)*n/224", "0"),                 # drift right
    ("(1296-1080)*(1-n/224)", "0"),             # drift left
    ("0", "(2304-1920)*n/224"),                 # drift down
    ("0", "(2304-1920)*(1-n/224)"),             # drift up
    ("(1296-1080)*n/224", "(2304-1920)*n/224"),          # diagonal down-right
    ("(1296-1080)*(1-n/224)", "(2304-1920)*(1-n/224)"),  # diagonal up-left
    ("(1296-1080)*n/224", "(2304-1920)*(1-n/224)"),      # diagonal up-right
    ("(1296-1080)*(1-n/224)", "(2304-1920)*n/224"),      # diagonal down-left
]


def run(cmd, **kw):
    print("+", " ".join(cmd))
    subprocess.run(cmd, check=True, **kw)


def build_video():
    """Render the 8 panned shots and crossfade them into one video stream."""
    n = len(SCENES)
    inputs = []
    for scene in SCENES:
        path = os.path.join(ASSETS, scene)
        if not os.path.exists(path):
            sys.exit(f"missing still: {path}")
        inputs += ["-loop", "1", "-t", str(SHOT), "-i", path]

    parts = []
    for i in range(n):
        x, y = PANS[i]
        parts.append(
            f"[{i}:v]scale={OW}:{OH}:force_original_aspect_ratio=increase,"
            f"crop={W}:{H}:x='{x}':y='{y}',fps={FPS},format=yuv420p,"
            f"setpts=PTS-STARTPTS[v{i}]"
        )
    # Chain the crossfades: shot i fades into shot i+1 at offset 7.0 + 7*i.
    cur = "v0"
    for i in range(1, n):
        offset = SHOT + (i - 1) * (SHOT - FADE) - FADE
        nxt = f"x{i}" if i < n - 1 else "vout"
        parts.append(
            f"[{cur}][v{i}]xfade=transition=fade:duration={FADE}:"
            f"offset={offset:.1f}[{nxt}]"
        )
        cur = nxt

    cmd = ["ffmpeg", "-v", "error", "-y"] + inputs + [
        "-filter_complex", ";".join(parts),
        "-map", "[vout]", "-c:v", "libx264", "-preset", "medium",
        "-crf", "20", "-pix_fmt", "yuv420p", "-r", str(FPS),
        "-an", os.path.join(HERE, "_video_only.mp4"),
    ]
    run(cmd)


def build_audio(duration):
    """Synthesize the original ambient soundtrack with ffmpeg sine sources.

    A major-add9 pad (A2/E3/A3/C#4/E4) with slow tremolo swells, a high
    shimmer layer, and soft bell-like chimes, run through echo + fades.
    Everything is generated here; no audio file is read.
    """
    pad_freqs = [110.00, 164.81, 220.00, 277.18, 329.63]
    chime_freqs = [880.00, 1108.73, 1318.51, 1760.00]
    inputs = []
    filters = []
    for j, f in enumerate(pad_freqs):
        inputs += ["-f", "lavfi", "-t", str(duration),
                   "-i", f"sine=frequency={f}:sample_rate=48000"]
        filters.append(
            f"[{j}:a]volume=0.16,tremolo=f=0.1:d=0.45,"
            f"lowpass=f=1200[p{j}]"
        )
    for k, f in enumerate(chime_freqs):
        idx = len(pad_freqs) + k
        inputs += ["-f", "lavfi", "-t", str(duration),
                   "-i", f"sine=frequency={f}:sample_rate=48000"]
        filters.append(
            f"[{idx}:a]volume=0.05,tremolo=f=0.15:d=0.7,"
            f"lowpass=f=3500[c{k}]"
        )
    mix = "".join(f"[p{j}]" for j in range(len(pad_freqs)))
    mix += "".join(f"[c{k}]" for k in range(len(chime_freqs)))
    mix += (f"amix=inputs={len(pad_freqs) + len(chime_freqs)}:normalize=0,"
            f"aecho=0.8:0.7:120|180:0.25|0.18,"
            f"afade=t=in:st=0:d=3,afade=t=out:st={duration - 4:.1f}:d=4,"
            f"volume=0.9,aresample=48000[aout]")
    filters.append(mix)
    cmd = ["ffmpeg", "-v", "error", "-y"] + inputs + [
        "-filter_complex", ";".join(filters),
        "-map", "[aout]", "-c:a", "aac", "-b:a", "128k",
        os.path.join(HERE, "_audio_only.m4a"),
    ]
    run(cmd)


def mux(duration):
    cmd = ["ffmpeg", "-v", "error", "-y",
           "-i", os.path.join(HERE, "_video_only.mp4"),
           "-i", os.path.join(HERE, "_audio_only.m4a"),
           "-map", "0:v", "-map", "1:a",
           "-c:v", "copy", "-c:a", "copy",
           "-shortest", "-movflags", "+faststart", OUT]
    run(cmd)
    for tmp in ("_video_only.mp4", "_audio_only.m4a"):
        os.remove(os.path.join(HERE, tmp))


def main():
    duration = len(SCENES) * SHOT - (len(SCENES) - 1) * FADE
    print(f"building {duration:.1f}s video from {len(SCENES)} stills")
    build_video()
    build_audio(duration)
    mux(duration)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
