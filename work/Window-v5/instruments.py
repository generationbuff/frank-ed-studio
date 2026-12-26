import numpy as np
from numpy import sin,cos,pi,exp,sqrt
from scipy import signal as sig,ndimage
from scipy.io.wavfile import read,write
from pathlib import Path
S=48000; D=42; N=S*D
R=np.random.default_rng(60603);rand=R.uniform
bed=np.zeros((N,2));fx=bed.copy();room=bed.copy()
def T(length):return np.arange(round(length*S))/S
def f0(note):return 440*2**((note-69)/12)
def loc(x,k=.0006):return (1-exp(-x/k))
def noise(t,lo,hi):
 x=sig.sosfilt(sig.butter(2,(lo,hi),fs=S,btype='band',output='sos'),R.normal(size=len(t)))
 return x/(1.e-6+x.std())
def add(bus,t,y,g,pan=0,bias=.006):
 y=np.asarray(y,dtype=float)
 i=int(t*S);n=min(len(y),N-i);m=min(int(S*bias),n)
 if n<=0:return
 a=y[:n].copy()
 if m:a[-m:]*=np.linspace(1,0,m)
 if i<0:a=a[-i:];i=0
 bus[i:i+len(a)]+=g*a[:,None]*np.sqrt([1-pan,1+pan])[None,:]
def resonator(v,f,q):return sig.lfilter(*sig.iirpeak(f,q,fs=S),v)
def string(tm,note,g=.04,pan=0,bass=False,dec=.153):
 hz=f0(note)*rand(.997,1.003)
 t=T(dec*5+.06)
 x=hz*t+.023*(1-exp(-t/.015))
 y=0
 for i in range(1,round(min(25,12000/hz))):
  harmonic=sin(i*pi*.236)/i**1.16
  if bass and i>1:harmonic*=1.8
  y+=harmonic*exp(-t*(1+i*.276)/dec)*sin(2*pi*x*i*sqrt(1+i*i*.000059)+rand(-.32,.32))
 y*=loc(t,.0025)
 bow=noise(t,600,3800)*exp(-t/.01)*.048*loc(t)
 y+=bow+.10*noise(t,120,420)*exp(-t/.038)*loc(t)
 add(bed,tm,y,g,pan)
def reed(tm,note,g=.015,pan=.24,length=.212):
 hz=f0(note); t=T(length+.18)
 x=(t*hz+.065*exp(-t/.026)+.026*sin(2*pi*5.7*t)*loc(t,.16))*2*pi
 y=(sin(x)+.063*sin(2*x)+.36*sin(3*x+.118)+.11*sin(5*x)+.06*sin(7*x)+.026*noise(t,740,3700))
 env=loc(t,.018)*(.65+.5*exp(-t/.06))*exp(-np.maximum(0,t-length)/.04)
 add(bed,tm,env*y,g,pan)
def bar(tm,note,g=.018,pan=0,celeste=False):
 t=T(1.6); f=f0(note)
 y=sum(v*exp(-t/d)*sin(2*pi*f*r*t) for r,d,v in [(1,.34 if celeste else .155,1),(2.03,.079,.19),(3.97,.094,.30),(5.16,.068,.066),(9.21,.028,.105)])
 add(bed,tm,(y+.082*noise(t,500,3100)*exp(-t/.009))*loc(t,.0016),g,pan)
def hit(tm,g,hi=False):
 t=T(.24)
 if hi:
  y=(.41*sin(2*pi*t*188)*exp(-t/.035)+.27*noise(t,880,4440)*exp(-t/.038)+.25*sin(2*pi*t*459)*exp(-t/.012))
 else:
  y=sin(2*pi*(58*t+1.61*loc(t,.017)))*exp(-t/.065)+noise(t,260,850)*.17*exp(-t/.021)
 add(bed,tm,y*loc(t),g,-.10 if hi else 0)
def brush(tm,g):
 t=T(.11);a=noise(t,5900,12400)*exp(-t/.018)*loc(t,.003)
 add(bed,tm,a,g,.35)
def fly(tm,dur,lev,pan=0,bright=1):
 t=T(dur);u=t/dur
 a=sin(pi*u)**2
 y=loc(t)*a**1.5*(noise(t,66*bright,255*bright)*.76+noise(t,290*bright,1020*bright)*.34*(1-u)+noise(t,1150*bright,3610*bright)*.142*u)
 y+=sin(2*pi*(166*bright*t-65*bright*u*t))*a*.34
 add(fx,tm-dur/2,y,lev,pan)
def ping(tm,f,g,pan=0,d=.38):
 t=T(1.46)
 a=sum(amp*sin(2*pi*(t*f*rat))*exp(-t/(d*k)) for rat,k,amp in [(1,1,1),(1.004,.7,.412),(2.36,.36,.35),(3.31,.166,.135)])
 add(fx,tm,a*loc(t,.001),g,pan)
def snap(tm,f,g,pan=0,metal=True):
 t=T(.168)
 y=sin(2*pi*(t*f+.1*loc(t,.002)))*exp(-t/.012)+.82*sin(2*pi*f*t*1.47)*exp(-t/.019)
 y+=noise(t,1200,9950 if metal else 3600)*exp(-t/.0057)*1.11
 if metal:y+=sin(2*pi*f*3.46*t)*exp(-t/.026)*.43
 else:y+=.91*sin(t*2*pi*.48*f)*exp(-t/.022)
 add(fx,tm,y*loc(t,.00025),g,pan)
def clop(t,g=.07,p=.28):
 for d,f,a in [(0,479,1),(.022,341,.92),(.058,610,.42)]:snap(t+d,f*rand(.96,1.05),g*a,p,False)
def rub(tm,dur,lev,pan=0,paper=False):
 t=T(dur);u=t/dur
 r=noise(t,1170,8400 if paper else 4100)*.23+noise(t,310,1420)*.32+noise(t,90,475)*.4
 r*=sin(pi*u)**.75*(.4+.6*abs(noise(t,10,84 if paper else 25)))
 add(fx,tm,r,lev,pan)
