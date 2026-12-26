import numpy as np,soundfile as sf,json
from scipy.signal import butter,sosfilt,resample_poly
r=48000
v=resample_poly(sf.read('Scratch.wav')[0],2,1)
for a,b,_,q in json.load(open('Timing.json')):
 x=v[int(a*r):int(b*r)];x*=.117/(np.mean(x*x)**.5+.0001)
sf.write('dry.wav',v,r)
rng=np.random.default_rng(12)
T=np.arange(len(v))/r
def noise(t,a,b):
 x=sosfilt(butter(2,[a,b],fs=r,btype='bandpass',output='sos'),rng.standard_normal(len(t)));return x/np.std(x)
air=.015*noise(T,65,540)+.0028*noise(T,800,5500)
fx=air.copy()
def cue(a,d,f):
 t=np.arange(int(d*r))/r
 fx[int(a*r):int(a*r)+len(t)]+=f(t,t/d)*np.minimum(1,np.minimum(t,d-t)*100)
def wave(hz):return np.sin(2*np.pi*np.cumsum(hz)/r)
def bark(t,u):
 h=157+243*np.sin((u**.5)*np.pi)**1.2+9*np.sin(79*t)
 return np.sin(u*np.pi)**.54*(.103*wave(h)+.069*wave(h*2.02)+.048*wave(h*3)+.044*wave(h*.5)+.022*noise(t,480,2000))
def human(t,u):
 h=111+95*np.sin(u*np.pi)**.85
 return np.sin(u*np.pi)**.65*(.086*wave(h)+.095*wave(h*2)+.061*wave(h*3)+.028*wave(h*5)+.052*noise(t,300,830))
for a in [2.13,2.5,27.14,27.51]:cue(a,.31,bark)
for a in [.004,29.04]:cue(a,.27,lambda t,u:human(t,u)*(.53 if a<1 else 1))
cue(6.83,3.5,lambda t,u:np.sin(u*np.pi)*(.038*noise(t,33,395)+.012*wave(728-176*u)+.018*wave(95-28*u)))
for a in [11.52,15.32,17.6,21.5,24.36]:
 cue(a,.31,lambda t,u:np.exp(-13*u)*(.09*noise(t,180,3700)+.088*wave(280-100*u)))
cue(15.36,11.61,lambda t,u:np.minimum(u*9,1)*(.013*wave(146+7*np.sin(t*4))+.008*wave(294+11*np.sin(t*4))+.008*noise(t,250,1600)))
sf.write('mix.wav',np.tanh(1.36*(v+fx+np.roll(fx,3200)*.13))*.92,r)
