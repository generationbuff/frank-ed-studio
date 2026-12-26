from pathlib import Path
import numpy as np,sys
from PIL import Image,ImageFont,ImageDraw
src=Path('../Bark-v2/row.py').read_text('utf-8-sig').replace('"dry.wav"','"../Bark-v2/dry.wav"').replace('"Timing.json"','"../Bark-v2/Timing.json"')
src=src.replace('  talk=ed==','  talk=ed==').replace('  seat(a,0)','''  if ed and t>31:
   m='M' if t<31.99 else ['F','AH','EE','M','F','M'][min(5,int((t-31.99)*12))]
   look=(.3+.61*E(31.86,32.1),.1+.74*E(31.91,32.15));talk=False
  seat(a,0)''')
if not Path('../Bark-v2/dry.wav').is_file():
 src=src.replace('sf.read("../Bark-v2/dry.wav")[0]', 'np.zeros(34*48000)')
exec(src)
cams=[(31.76,32.5,[285,938,0,8.9,1,1410,2.42],[315,931,0,12,3,1610,1.57])]+cams
def make(n,W):
 t=31.766667+n/30 if n<13 else (n-6)/30
 im=row(t,W)
 if n>=6:
  q='Frank...' if n<33 else 'why are you'
  f=ImageFont.truetype(str(Path('ArchivoBlack.ttf')) if Path('ArchivoBlack.ttf').exists() else 'arialbd.ttf',round(.076*W))
  ImageDraw.Draw(im).text((W*.48,.164*im.height),q,font=f,anchor='mm',fill='#ffda51' if n<33 else 'white',stroke_width=max(1,round(W*.006)),stroke_fill='#10192a')
 return im
if __name__=='__main__':
 out=Image.new('RGB',(1080,320))
 for i,n in enumerate([0,6,12,13,22,29]):out.paste(make(n,180),(i*180,0))
 out.save('opening.jpg',quality=94)
