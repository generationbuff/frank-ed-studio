# Frank & Ed Studio

Local production snapshot for the 30.53-second Airbus barking episode, V5.

## Start here

- [Story and acting notes](work/Bark-v5/Plan.md)
- [Character drawing](work/Bark-v5/cast.py) and [opening animation](work/Bark-v5/opening.py)
- [Sound edit](work/Bark-v5/sound.py), [captions](work/Bark-v5/English.srt) and [publishing copy](work/Bark-v5/Upload-Tags.txt)

## Windows quick start

Use Python 3.12 with FFmpeg and FFprobe on PATH.

```powershell
python -m pip install -r requirements.txt
python render.py
python render.py --width 1080
```

The first render writes small.mp4. The second writes Barking-V5.mp4. Both run the cut checker. Source projects stay untouched. To draw an opening contact sheet without the media library, run python opening.py from work/Bark-v5. That preview uses a silent placeholder if speech is missing. It uses Arial Bold when ArchivoBlack.ttf is unavailable.

## Local inputs

The renderer reads the adjacent production work folder. Pass --source with another work folder if needed. The V5 edit uses the rendered V4 body, so this snapshot alone cannot rebuild every earlier scene.

- Bark-v2/dry.wav
- Bark-v4/Frank-Ed-Barking-V4.mp4
- Bark-v5/mix.flac

Optional --mix rebuilds the mix from the original recordings. It also needs the four numbered WAVs 0, 2, 4 and 6 in Window-v4/SFX-Pixabay and the six original MP3s in Downloads. See render.py for IDs and the publishing notes for sources. Older source files in work support this episode. Use render.py as the entry point.

Media, fonts, temporary files and credentials are excluded. Keep distribution rights for recordings and third-party assets separate from project code.
