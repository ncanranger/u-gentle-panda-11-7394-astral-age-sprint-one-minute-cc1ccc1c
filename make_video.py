#!/usr/bin/env python3
"""Assemble the Astral Age pilot video (make.fun bounty
u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c).

Pipeline (run on the builder's own machine):
  1. Six 10-second vertical (720x1280, 24 fps, H.264) clips were
     generated with Muse's media pipeline from the prompts in
     CLIP_PROMPTS below. Every clip shows the same original
     character: a young hooded traveller in a deep violet cloak
     with silver star embroidery, carrying a glowing crystal orb.
     No borrowed footage, art, music, logos, or real people.
  2. This script upscales the clips to 1080x1920, concatenates
     them in story order (60 s total), and mixes an original
     ambient soundtrack synthesized from scratch with ffmpeg
     (layered sine drones + soft pink noise; no borrowed music).
  3. Output: video.mp4 — H.264 video + AAC sound, vertical
     1080x1920, 60 s, well under the 100 MiB cap.
  4. The judge sheet keyframes.jpg is then made from video.mp4
     with the exact commands published in the kit's RULES.txt
     (see make_keyframes.sh).

Usage: python3 make_video.py [clips_dir] [out_mp4]
Defaults: work/clips -> video.mp4 (repo root).
Requires: ffmpeg + ffprobe on PATH.
"""

import os
import subprocess
import sys

CLIP_PROMPTS = [
    # 1. Opening — the traveller is met in the first shot.
    "Vertical 9:16 video, 1980s New Age space magic fantasy. Opening "
    "shot: a young hooded traveller in a deep violet cloak with silver "
    "star embroidery stands on a cliff of glowing crystal under a vast "
    "violet nebula sky full of stars. She holds a small crystal orb that "
    "slowly ignites with warm golden light. She turns toward the camera.",
    # 2. The journey — neon starfield valley.
    "Vertical 9:16 video, 1980s New Age space magic fantasy. A young "
    "hooded traveller in a deep violet cloak with silver star embroidery "
    "walks slowly through a valley of floating crystal shards and glowing "
    "runes, pastel aurora ribbons drifting overhead, stars shimmering.",
    # 3. The magic — a galaxy blooms from the orb.
    "Vertical 9:16 video, 1980s New Age space magic fantasy. A young "
    "hooded traveller in a deep violet cloak with silver star embroidery "
    "raises her glowing crystal orb with both hands, and a spiral galaxy "
    "of golden and violet stars blooms and swirls above her palms.",
    # 4. The flight — riding a beam of light.
    "Vertical 9:16 video, 1980s New Age space magic fantasy. A young "
    "hooded traveller in a deep violet cloak with silver star embroidery "
    "glides across the horizon of a ringed planet, riding a beam of "
    "golden light like a comet trail, stars streaking past.",
    # 5. The wonder — a constellation whale.
    "Vertical 9:16 video, 1980s New Age space magic fantasy. A young "
    "hooded traveller in a deep violet cloak with silver star embroidery "
    "reaches out her hand toward a gentle giant whale made of "
    "constellations and starlight swimming slowly through a violet "
    "nebula sky.",
    # 6. Closing — the traveller is remembered by the last shot.
    "Vertical 9:16 video, 1980s New Age space magic fantasy. Closing "
    "shot: a young hooded traveller in a deep violet cloak with silver "
    "star embroidery stands on a cliff of glowing crystal at dawn over a "
    "calm crystal sea, the same cliff where her journey began. She turns "
    "back toward the camera as her crystal orb gently dims to a soft "
    "ember glow.",
]

CLIP_FILES = [
    "media-generation-clip1-opening-0-bd881c1f-92e5-479b-b8c5-c41079808cc6.mp4",
    "media-generation-clip2-valley-0-4ba1a2a2-3cd4-4a29-8d3f-00b9ee67158e.mp4",
    "media-generation-clip3-galaxy-0-343b4f36-ddd7-4bcf-a23b-3702c81963fe.mp4",
    "media-generation-clip4-comet-0-2513b33d-cd5d-4f6b-bccc-49a994ece85a.mp4",
    "media-generation-clip5-whale-0-195f4b31-da29-4103-8bea-43d1a6f67adb.mp4",
    "media-generation-clip6-closing-0-64e8c923-dde5-43e4-92b1-d2d40654417f.mp4",
]

# Original ambient soundtrack, synthesized from scratch:
# layered sine drones (E1/A1/E2/A2) with slow amplitude swells,
# plus a whisper of low-passed pink noise for air. No borrowed music.
DRONE_EXPR = (
    "0.12*sin(2*PI*55*t)*(0.7+0.3*sin(2*PI*0.05*t))"
    " + 0.10*sin(2*PI*82.41*t)*(0.7+0.3*sin(2*PI*0.07*t+1))"
    " + 0.08*sin(2*PI*110*t)"
    " + 0.05*sin(2*PI*220*t)*(0.5+0.5*sin(2*PI*0.03*t))"
)


def run(cmd):
    print("+", " ".join(cmd))
    subprocess.run(cmd, check=True)


def main() -> int:
    clips_dir = sys.argv[1] if len(sys.argv) > 1 else "work/clips"
    out_mp4 = sys.argv[2] if len(sys.argv) > 2 else "video.mp4"
    clips = [os.path.join(clips_dir, name) for name in CLIP_FILES]
    for path in clips:
        if not os.path.exists(path):
            raise SystemExit("missing clip: %s" % path)

    # Upscale each clip to 1080x1920 and concatenate, with the
    # synthesized soundtrack mixed in and faded at both ends.
    inputs = []
    for path in clips:
        inputs += ["-i", path]
    n = len(clips)
    # Build the concat filter: scale each input, then concat n parts.
    filt = "".join(
        "[%d:v]scale=1080:1920:flags=lanczos,setsar=1,fps=24[v%d];"
        % (i, i) for i in range(n)
    )
    filt += "".join("[v%d]" % i for i in range(n))
    filt += "concat=n=%d:v=1:a=0[vout]" % n
    cmd = [
        "ffmpeg", "-y",
        *inputs,
        "-f", "lavfi", "-i",
        "aevalsrc=%s:duration=60:sample_rate=48000" % DRONE_EXPR,
        "-f", "lavfi", "-i",
        "anoisesrc=color=pink:duration=60:sample_rate=48000",
        "-filter_complex",
        filt
        + ";[6:a]volume=1.0[drone];"
          "[7:a]volume=0.05,lowpass=f=400[noise];"
          "[drone][noise]amix=inputs=2:duration=first,"
          "afade=t=in:st=0:d=2,afade=t=out:st=56:d=4[aout]",
        "-map", "[vout]", "-map", "[aout]",
        "-c:v", "libx264", "-preset", "medium", "-crf", "20",
        "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "128k",
        "-movflags", "+faststart",
        "-t", "60",
        out_mp4,
    ]
    run(cmd)

    # Verify the result.
    probe = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries",
         "stream=codec_name,width,height",
         "-show_entries", "format=duration,size",
         "-of", "default=noprint_wrappers=1", out_mp4],
        check=True, capture_output=True, text=True,
    )
    print(probe.stdout)
    size = os.path.getsize(out_mp4)
    print("video.mp4: %d bytes (%.1f MiB)" % (size, size / 1048576))
    if size > 100 * 1024 * 1024:
        raise SystemExit("video over the 100 MiB cap")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
