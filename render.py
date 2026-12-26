"""Render locally from sibling production files. Never stages assets in Git."""
import argparse, shutil, subprocess, sys, tempfile
from pathlib import Path

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument('--source', type=Path, default=root.parent/'work')
parser.add_argument('--width', type=int, choices=[270,1080], default=270)
parser.add_argument('--mix', action='store_true', help='Rebuild the audio from local recordings')
args = parser.parse_args()
with tempfile.TemporaryDirectory() as tmp:
    w = Path(tmp)/'work'
    shutil.copytree(root/'work',w,ignore=shutil.ignore_patterns('__pycache__','*.jpg','*.mp4','*.wav','*.flac'))
    cwd = w/'Bark-v5'
    for part in ['Bark-v2/dry.wav','Bark-v4/Frank-Ed-Barking-V4.mp4']:
        shutil.copyfile(args.source/part,w/part)
    font = Path.home()/'.codex/skills/directing-stickman-videos/assets/b6/studio/src/ArchivoBlack.ttf'
    if font.exists() and not (cwd/'ArchivoBlack.ttf').exists():
        shutil.copyfile(font,cwd/'ArchivoBlack.ttf')
    def run(*cmd):
        subprocess.run([sys.executable,'-X','utf8',*cmd],cwd=cwd,check=True)
    if args.mix:
        (w/'SFX').mkdir()
        for code in [30527,206708,297945,6753,630924,46724]:
            src=next((Path.home()/'Downloads').glob(f'*{code}.mp3'),None)
            if src is None:
                raise FileNotFoundError(f'Missing Pixabay MP3 ending in {code}')
            shutil.copyfile(src,w/'SFX'/src.name)
        for i in (0,2,4,6):
            path=Path('Window-v4/SFX-Pixabay')/f'{i}.wav'
            (w/path).parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(args.source/path,w/path)
        run('sound.py')
    else:
        shutil.copyfile(args.source/'Bark-v5/mix.flac',cwd/'mix.flac')
    run('export.py',str(args.width))
    movie='small.mp4' if args.width==270 else 'Barking-V5.mp4'
    run('../StoryLab/check_cut.py',movie)
    shutil.copyfile(cwd/movie,root/movie)
