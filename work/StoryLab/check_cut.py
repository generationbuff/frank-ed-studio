"""Local CFR Short review. python work/StoryLab/check_cut.py path/to/cut.mp4"""
import json, re, subprocess, sys
from fractions import Fraction
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

def review(p):
    def run(*args):
        return subprocess.run(args, capture_output=True, check=True)
    stream=json.loads(run('ffprobe','-v','error','-select_streams','v:0','-show_streams','-of','json',p).stdout)['streams'][0]
    fps=float(Fraction(stream['avg_frame_rate']))
    result=run('ffmpeg','-hide_banner','-nostats','-xerror','-i',p,
               '-map','0:v:0','-vf','scale=108:192','-pix_fmt','rgb24','-f','rawvideo','pipe:1',
               '-map','0:a:0','-af','ebur128=peak=true','-f','null','-')
    log=result.stderr.decode(errors='replace').split('Summary:')[-1]
    frames=np.frombuffer(result.stdout,np.uint8).reshape(-1,192,108,3)
    cuts=p.with_name('film.py')
    match=re.search(r'^cuts\s*=\s*(\[.*?\])',cuts.read_text(encoding='utf8'),re.M) if cuts.exists() else None
    planned=json.loads(match[1]) if match else []
    gray=frames.mean(axis=3,dtype=np.float32)
    d=np.abs(np.diff(gray,axis=0)).mean(axis=(1,2))
    jumps=[]
    for i,x in enumerate(d):
        t=(i+1)/fps
        if x>max(12,3*np.median(d[max(0,i-10):i+11])+1) and all(abs(t-c)>1.5/fps for c in planned):
            jumps.append(round(t,3))
    still=np.flatnonzero(np.diff(np.r_[False,d<0.25,False])).reshape(-1,2)
    out=dict(frames=len(frames),fps=fps,planned_intervals=max(0,len(planned)-1),
             review_jumps_s=jumps,near_static_s=[[round(a/fps,2),round(b/fps,2)] for a,b in still if b-a>=fps],
             audio=dict(re.findall(r'(I|LRA|Peak):\s+([-\d.inf]+\s+\w+)',log)))
    words=p.with_name('words.jsonl')
    if words.exists():
        w=[json.loads(l) for l in words.read_text(encoding='utf8').splitlines() if l.strip()]
        out['max_word_gap_s']=max(((b['offset']-a['offset']-a['duration'])/1e7 for a,b in zip(w,w[1:])),default=None)
    ids=sorted(set([round(i*fps/2) for i in range(int(2*len(frames)/fps)+1) if round(i*fps/2)<len(frames)]+[len(frames)-1]))
    sheet=Image.new('RGB',(1080,210*((len(ids)+9)//10)))
    draw=ImageDraw.Draw(sheet)
    for k,i in enumerate(ids):
        x,y=k%10*108,k//10*210
        sheet.paste(Image.fromarray(frames[i]),(x,y))
        draw.text((x+2,y+192),f'{i/fps:.2f}s',fill='white')
    dest=Path(__file__).parent/'cut-review'
    dest.mkdir(exist_ok=True)
    sheet.save(dest/(p.stem+'.jpg'),quality=90)
    (dest/(p.stem+'.json')).write_text(json.dumps(out,indent=2),encoding='utf8')
    print(p.name,out,flush=True)

if __name__=='__main__':
    for name in sys.argv[1:]:
        review(Path(name))
