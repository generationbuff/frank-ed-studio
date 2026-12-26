from pathlib import Path
import soundfile as sf,numpy as np,subprocess as sp
from scipy.signal import butter,sosfilt,resample_poly
root=Path('../Bark-v2')
v,r=sf.read(root/'dry.wav')
s=(root/'sound.py').read_text('utf-8-sig')
exec(s[s.index('rng='):s.index('for a in [2.13')])
fx*=.16
for a in [2.85,5.55,27.38,27.76]:cue(a,.316,bark)
for a in [31.45,31.505,31.56,31.63]:cue(a,.09,lambda t,u:np.exp(-6*u)*(.155*noise(t,550,7250)+.045*noise(t,205,2210)))
voice=v+fx
exec(Path('../Window-v5/instruments.py').read_text('utf-8-sig'))
s=Path('../Window-v5/sound.py').read_text('utf-8-sig')
exec(s[s.index('for i in range(51)'):s.index('for i,t,g,p')])
x=(bed[:len(v)]*.66+room[:len(v)]+voice[:,None])
gaps=[(216,222),(309,314),(409,414),(473,478),(516,520),(641,645),(698,703),(729,733),(778,783)]
for a,b in reversed(gaps):
 i,j=a*1600,b*1600
 w=np.linspace(0,1,384)[:,None]
 x[i-384:i]=x[i-384:i]*(1-w)+x[j-384:j]*w
 x=np.concatenate([x[:i],x[j:]])
x=x[:910*1600]
def lay(file,start,duration,at,gain,pan=0,low=3300,fade=.065):
 a,sr=sf.read(file,start=0)
 if a.ndim==2:a=a.mean(1)
 a=resample_poly(a[int(start*sr):int((start+duration)*sr)],48000,sr)
 a=sosfilt(butter(2,[70,low],fs=48000,btype='bandpass',output='sos'),a)
 a*=gain/max(.00001,np.std(a))
 ramp=np.minimum(1,np.arange(len(a))/(48000*fade))
 i=round(at*48000)
 x[i:i+len(a)]+=(a*ramp*ramp[::-1])[:,None]*[1-pan,1+pan]
folder=Path('../SFX')
pump=folder/'stavgag-diesel-pump-206708.mp3'
hyd=folder/'freesound_community-homemade-hydraulic-hoist-30527.mp3'
pix=Path('../Window-v4/SFX-Pixabay')
lay(pix/'6.wav',.21,.34,3.21,.017,0,4500,.005)
lay(pix/'2.wav',.48,.54,5.45,.013,.07,2300,.012)
lay(pix/'0.wav',.48,.17,10.74,.013,0,3500,.006)
lay(pump,8.4,2.07,11.46,.012,.1,540,.18)
lay(hyd,1.15,1.77,13.29,.019,-.12,1800)
lay(hyd,6.27,1.91,16.52,.021,-.17,2360)
lay(pump,23.46,2.4,18.13,.023,.18,1600,.105)
lay(hyd,13.2,.94,22.31,.016,0,1700)
lay(pump,14.55,1.22,24.71,.015,.05,1280)
x[-1200:]*=np.linspace(1,0,1200)[:,None]
x=np.tanh(x*1.39)*.9
sf.write('audio.wav',x,48000)
p=Path('../Bark-v3')
Path('English.srt').write_text((p/'English.srt').read_text().split('\n35\n')[0].replace('30,347','30,333').strip()+'\n')
Path('Upload.txt').write_text((p/'Upload.txt').read_text().replace('The sounds are recreated for the story.', 'Sound design includes industrial recordings, not live aircraft audio.')+'\n\nSound effects from Pixabay\nhttps://pixabay.com/sound-effects/technology-homemade-hydraulic-hoist-30527/\nhttps://pixabay.com/sound-effects/technology-diesel-pump-206708/\n')
Path('Plan.md').write_text('Frank feeds the floor. Ed distracts him and takes the biscuit at 10.74. The bite answers the question. Cut before the explanation. Keep V3c picture through frame 909.')
