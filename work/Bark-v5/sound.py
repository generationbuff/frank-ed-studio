from pathlib import Path
import re
src=Path('../Bark-v4/build.py').read_text('utf-8-sig')
src=src.replace('sf.read(file,start=0)','sf.read(file,start=0,frames=int((start+duration+.05)*sf.info(file).samplerate))')
exec(src[:src.index('for a in [2.85')])
# Retain the recorded acting, automate emphasis per line
for a,b,g in [(3.91,5.45,1.14),(6.1,7.16,.95),(9.35,10.2,1.08),(10.49,11.4,.98),(28.8,29.42,.96),(30.07,31.3,1.07)]:
 v*=1+(g-1)*np.clip(np.minimum(T-a,b-T)*16,0,1)
exec(src[src.index('voice=v+fx'):src.index('lay(pump,8.4')])
exec(src[src.index('lay(hyd,1.15'):src.index('x[-1200:')])
get=lambda k:next(folder.glob('*%s.mp3'%k))
ptu=get(297945)
jet=get(6753)
cab=get(630924)
cr=get(46724)
lay(ptu,3.88,.34,2.843,.093,.09,4900,.025)
lay(ptu,4.27,.35,5.565,.092,.14,5100,.021)
lay(ptu,5.301,.79,25.925,.101,-.06,5600,.025)
lay(cab,4.0,11.67,0,.013,0,2850,.16)
lay(cab,16.3,1.58,15.08,.013,0,2200,.14)
lay(cab,20.6,2.04,20.39,.013,0,2700,.13)
lay(cab,28.2,3.79,26.54,.013,0,1900,.09)
lay(jet,1.45,.67,10.99,.014,.29,680,.13)
lay(jet,2.0,2.16,11.394,.058,.09,4000,.20)
lay(jet,3.86,.67,13.24,.015,-.12,610,.18)
lay(pix/'4.wav',.43,1.12,11.06,.009,-.13,3300,.05)
lay(cr,1.61,.25,.487,.047,.07,8300,.012)
# Wrap one continuous recording from the end of the film to the beginning
x=np.concatenate((np.zeros((9600,2)),x))
p0=len(x)
x=np.vstack((x,np.zeros((20000,2))))
lay(cr,.035,.614,30.17,.069,-.05,10400,.022)
x[:20000]+=x[p0:]
x=x[:p0]
lay(cab,3.75,.38,0,.011,0,2550,.03)
x=np.tanh(x*1.36)*.895
sf.write('mix.flac',x,48000)
old=Path('../Bark-v4')
def inc(m):
 ms=int(m[1])*1000+int(m[2])+200
 return '00:00:%02d,%03d'%divmod(ms,1000)
Path('English.srt').write_text(re.sub(r'00:00:(\d+),(\d+)',inc,(old/'English.srt').read_text()))
urls=['nature-airbus-ptu-barking-dog-297945','film-special-effects-jet-engine-6753','film-special-effects-airplane-inside-cabin-engine-sound-calm-airplane-ambienc-630924','film-special-effects-cookie-crunch-46724','household-tapping-on-glass-31920','film-special-effects-click-seatbelt-4-cs-108194','people-running-shoes-toe-tap-amp-jumps-519451','film-special-effects-airbus-cabin-pa-beep-tone-passenger-announcement-chime-358248']
Path('Upload.txt').write_text((old/'Upload.txt').read_text('utf-8-sig').replace('Sound design includes industrial recordings, not live aircraft audio.','Sound design combines a recording labeled Airbus PTU with cabin, engine and industrial effects.')+'\n'.join('https://pixabay.com/sound-effects/'+u+'/' for u in urls)+'\n','utf8')
