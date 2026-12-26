# Reel Motion

Create vertical motion graphics with original artwork, offline narration and a choice of three animation presets. The Python renderer uses Pillow and OpenCV for composition, Kokoro for speech and FFmpeg for encoding.

| [Editorial](reel-motion/gallery/editorial.mp4) | [Orbit](reel-motion/gallery/orbit.mp4) | [Cutout](reel-motion/gallery/cutout.mp4) |
| --- | --- | --- |
| ![Editorial](reel-motion/gallery/editorial.jpg) | ![Orbit](reel-motion/gallery/orbit.jpg) | ![Cutout](reel-motion/gallery/cutout.jpg) |

Open `reel-motion/gallery/index.html` locally to play the previews and prepare a Codex request. The [skill](reel-motion/SKILL.md) explains how to turn a new reference into a distinct preset. [STYLE.md](STYLE.md) records the first reference's measured timing and fitted curves.

## Render the coffee example

Use Python 3.12 and make sure `ffprobe` is on your PATH. Run these commands from the repository root in PowerShell.

```powershell
py -3.12 -m venv .venv
.venv/Scripts/python -m pip install -r reel-motion/scripts/requirements.txt
.venv/Scripts/python reel-motion/scripts/models.py
.venv/Scripts/python reel-motion/scripts/presets.py list
.venv/Scripts/python reel-motion/scripts/render.py output/coffee.mp4 --job reel-motion/assets/coffee-story.json --preset editorial
```

The model setup downloads the voice files once. Use `orbit` or `cutout` with a new output filename to try another direction. For a new subject, start with the [example job](reel-motion/assets/coffee-story.json) and supply original transparent PNGs.

## Saved preferences

Each preset has independent local revisions. Keep the MP4 beside the generated render receipt to approve its settings. Use `profiles.py history --preset editorial` to inspect revisions and `profiles.py rollback --preset editorial` to restore the parent revision. Render outputs, model files and personal approval history stay local.

The bundled Montserrat and Bodoni Moda fonts include their respective OFL licenses under `reel-motion/assets`.
