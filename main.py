"""Best AI Video Formula for Animation - deterministic entry writer."""

import os

TEXT = (
    "AI ANIMATION FORMULA v1\n"
    "LOCKS: Character sheet (front+side) as Character Reference every scene. "
    "Fixed seed 424242. Style: 2D cozy anime, soft watercolor, blue-grey vs warm gold, "
    "same style ref + suffix. Sound: ElevenLabs fixed Voice ID + Suno 90bpm C-major loop, same files all scenes.\n"
    "TOOLS: Midjourney ref > Kling 1.6/Runway Gen-4 video > ElevenLabs voice > Suno music > CapCut edit > Topaz upscale 1080p.\n"
    "SETTINGS: 9:16, 24fps, 5s/clip, CFG 7.5, steps 30, motion 0.6, seed 424242.\n"
    "PROMPT: '[CHAR], [ACTION], [PLACE], [LIGHT], cozy 2D anime, soft watercolor, consistent character, seed 424242'\n"
    "WORKFLOW: 1 sheet 2 scene image 3 image-to-video 4 voice/music 5 upscale/export.\n"
    "APPLY Milo the Orange Cat and the Rain Lantern. CHAR=Milo, small orange tabby, big green eyes, blue knitted scarf.\n"
    "S1: Milo walks alone gentle rain, lantern unlit, grey-blue.\n"
    "S2: Lantern lights warm gold, rain=sparkles, same Milo ref/seed.\n"
    "S3: Milo carries lantern home through sparkling rain, warm ending."
)


def main():
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
