import skia as sk,math,numpy as np,json,random
from math import sin,cos,pi
K='15141c';P='fff9e8';G='ffbc28';R='e8332c';dark='243045';D='334965';metal='9bb6b7'
def init(c):
 global v;v=c
def pen(c,w=0):
 if len(c)==6:c='ff'+c
 a=sk.Paint(Color=int(c,16),AntiAlias=True)
 if w:a.setStyle(sk.Paint.kStroke_Style);a.setStrokeWidth(w);a.setStrokeJoin(sk.Paint.kRound_Join);a.setStrokeCap(sk.Paint.kRound_Cap)
 return a
def path(c,s,w=9,k=K):
 p=sk.Path();p.moveTo(*s[0])
 for a in s[1:]:
  if len(a)==2:p.lineTo(*a)
  elif len(a)==4:p.quadTo(*a)
  else:p.cubicTo(*a)
 if c:p.close();v.drawPath(p,pen(c))
 if w:v.drawPath(p,pen(k,w))
def l(*s,w=8,c=K):path(None,s,w,c)
def e(x,y,a,b,c,w=8,k=K):
 r=sk.Rect.MakeLTRB(x-a,y-b,x+a,y+b)
 v.drawOval(r,pen(c))
 if w:v.drawOval(r,pen(k,w))
def box(x,y,w,h,c,b=7,r=10):
 q=sk.Rect.MakeXYWH(x,y,w,h);v.drawRoundRect(q,r,r,pen(c))
 if b:v.drawRoundRect(q,r,r,pen(K,b))
def begin(x,y,z=1,a=0,s=1):
 v.save();v.translate(x,y);v.scale(z*s,z);v.rotate(a)
def end():v.restore()
def arm(x,y,j,k,u,t,shirt,skin,point=False):
 l((x,y),(j,k),(u,t),w=80)
 l((x,y),(j,k),(u,t),w=63,c=shirt)
 angle=math.atan2(t-k,u-j)
 def wr(r,d):return (u-r*cos(angle)-d*sin(angle),t-r*sin(angle)+d*cos(angle))
 if abs(t-k)>66 and abs(x-u)<120:
  l((j,k),wr(16,0),w=73)
  l((j,k),wr(16,0),w=60,c=shirt)
 l(wr(42,0),wr(6,0),w=54,c=shirt)
 l(wr(44,-29),wr(44,29),w=6)
 e(u,t,37,34,skin)
 if point:
  l((u+4,t-8),(u+59,t-39),w=33);l((u+2,t-8),(u+59,t-39),w=19,c=skin)
 for i in [0,1]:l((u-1+i*13,t+27),(u+i*13,t+17),w=4)
def mouth(x,y,m,smile):
 begin(x,y)
 if m=='M':l((-33,0),(-12,smile*14,29,-2),w=7)
 elif m in ['OO','OH']:e(4,5,13 if m=='OO' else 25,13 if m=='OO' else 29,'471e2c',6)
 elif m in ['EE','F']:box(-39,-7,72,21 if m=='EE' else 14,P,6,9);l((-29,3),(27,3),w=3)
 else:
  e(-4,8,38,28,'471e2c',6);e(-6,19 if m=='AH' else 9,23,10,'df756e',0);box(-31,-14,51,10,P,0,4)
 end()
def ease(t,a,b):
 u=max(0,min(1,(t-a)/(b-a)));return u*u*(3-2*u)
def beat(t,a,b,c,d):return ease(t,a,b)-ease(t,c,d)
def man(x,y,z,ed,t,act,m,talk,focus,point=False):
 s=1;skin='d59363' if ed else 'efac83';sh='6c382b' if ed else 'aa5143'
 jacket='4c7186' if ed else 'a14132';hat='30475b' if ed else 'df862b'
 panic=beat(t,2.85,3.14,5.55,5.94)+beat(t,8.96,9.25,9.96,10.21)+beat(t,28.23,28.55,31.35,31.74)
 release=0
 sway=(6*sin(t*4)+33*beat(t,0,.6,2.8,3.27)+47*beat(t,9.7,10.52,11.25,11.8)-16*ease(t,31.4,32)) if ed else (9*sin(4*t)+15*panic*sin(t*8)-19*beat(t,0,.64,2.68,3.03)+23*beat(t,9.98,10.51,11.18,11.6))
 rise=6*sin(t*5)+9*talk*sin(t*10) if ed else (5*sin(t*4)-28*panic+10*panic*sin(t*9))
 begin(x,y,z,0,s)
 v.translate(0,420);v.skew(-sway/420,0);v.scale(1,1-rise/420);v.translate(0,-420)
 # high vis jacket and plaid work shirt
 path(jacket,[(-189,440),(-215,247,-164,154,-81,143),(73,136),(165,158,190,284,171,444)],11)
 if not ed:
  for i in range(-2,3):l((i*62,164),(i*72,425),c='732f30',w=15)
  for i in range(3):l((-162,212+i*69),(151,223+i*69),c='722d32',w=13)
  for i in [-118,-57,5,67,128]:l((i,180),(i+6,406),c='c26849',w=4)
 else:
  for i in [-122,92]:
   box(i-30,167,61,263,'e59d26',7,15);box(i-28,275,57,35,'e4e8c4',0,0)
  box(-183,345,351,42,'e4e8c4',6,1)
 path('eee4cc',[(-87,149),(82,144),(19,308)],8)
 if ed:
  path('6e2131',[(1,174),(36,170),(22,200),(32,283),(18,306),(-1,277),(10,201)],6)
 for side in [-1,1]:path(jacket,[(side*63,131),(side*100,158),(side*77,225),(10,181)],7)
 for j in [328,380]:e(20,j,6,6,P,3)
 if not (13.81<=t<15.86 or 17.31<=t<21.49 or 23.42<=t<27.73):
  l((-162,405),(0,456,160,405),w=43)
  l((-162,405),(0,456,160,405),w=31,c='45566c')
  box(-39,403,83,53,'c3d1d5',6);box(-21,415,44,27,'647d8a',4)
 # free hand grips the belt, then opens to object
 ask=(beat(t,.12,.48,1.7,2.5)+beat(t,5.9,6.31,7.13,7.48)+beat(t,21.42,21.89,22.75,23.45)+ease(t,31.6,32.37)) if ed else beat(t,15.8,16.17,16.82,17.3)+beat(t,21.41,21.8,22.92,23.3)+ease(t,28.52,29.3)
 hx=-115+30*ask;hy=361-112*ask
 if not ed:
  hx=-147+17*sin(t*3)-27*beat(t,9.1,10.1,10.89,11.55)
  hy=355+140*beat(t,-1,0,3.1,3.71)+8*sin(t*6)-112*ask
 if ed:
  snag=beat(t,9.92,10.91,11.27,11.77)
  bite=ease(t,31.14,31.41)-.55*ease(t,31.54,31.97)
  if t<2:bite=.46+.52*ease(t,.27,.56)-.98*ease(t,.62,1.15)
  X=114+101*snag-40*ease(t,11.03,11.35)-38*bite;Y=358-212*bite-19*snag
  if 13.81<=t<15.86 or 17.31<=t<21.49 or 23.42<=t<27.73:
   arm(135,221,212,130,206+31*sin(t*4),-138+18*sin(t*6),jacket,skin,True)
  else:arm(135,221,173,305-102*bite,X,Y,jacket,skin)
 else:
  woof=0
  down=beat(t,-1,0,3.11,3.73)+beat(t,4.62,5,5.62,6.22)+beat(t,28,28.51,30,30.59)
  lift=beat(t,3.12,3.6,4.39,4.85)+beat(t,7.54,8,10,10.38)+beat(t,30.1,30.5,31.44,31.84)
  if not 3.39<t<4.54:arm(135,221,179,300,120+61*down+35*lift,362+54*down-lift*(195+22*sin(t*14)),jacket,skin,False)
  if lift>.25 and not 3.39<t<4.54:
   xx=120+61*down+35*lift;yy=362+54*down-lift*(195+22*sin(t*14))
   begin(xx,yy,lift,17*sin(t*16) if t>30 else -8)
   for w,col in [(23,K),(12,skin)]:
    for ii in range(-2,2):l((ii*13,-17),(ii*17,-62+ii*ii*5),w=w,c=col)
    l((-18,-4),(-52,-34),w=w,c=col)
   end()
  v.save();v.translate(25*down,55*down+woof*12*sin(t*26));v.rotate(26*down)
 lean=beat(t,0,.45,2.6,3.12)+beat(t,9.7,10.6,11.1,11.55) if ed else beat(t,4.12,4.48,5.3,5.81)
 drop=0
 jerk=0 if ed else beat(t,2.82,2.99,3.21,3.44)+beat(t,9.18,9.44,9.95,10.1)+beat(t,30.1,30.46,31.2,31.48)
 begin(36*lean-29*jerk,17*lean+28*drop-18*jerk,1,8*lean+11*drop-10*jerk+(-6 if act=='shock' else 4 if act=='flat' else -1)+sin(t*4)*1.4+(sin(t*9)*2 if talk else 0))
 path('8f4539',[(-72,91),(81,81),(57,165),(20,189),(-60,163)],7)
 if ed:
  path(skin,[(-119,-39),(-134,-145,109,-153,120,-49),(117,45),(142,56,122,119,79,145),(39,174,-44,158,-84,105),(-109,73)],10)
 else:path(skin,[(-139,-35),(-153,-124,102,-151,123,-52),(137,17),(197,113,118,161,32,162),(-84,168,-128,101,-131,30)],11)
 path('2c2425' if ed else '693927',[(-132,-64),(-80,-87),(-63,-25),(-76,12),(-93,26),(-124,32)],6)
 e(-106,33,29,37,skin,7);l((-116,30),(-97,15,-96,42),w=5)
 if not ed:
  path('c3816b',[(-59,68),(11,55,100,57,128,77),(156,126,108,154,37,154),(-38,156,-67,98)],0)
  for i in range(11):
   q=pi*i/10;u=31+85*cos(q);r=87+53*sin(q);l((u,r),(u+3,r-6),w=3,c='713e38')
 else:
  path('47332c',[(-79,33),(-35,91),(-14,123),(67,131),(121,94),(103,162,32,166),(-48,152,-80,84)],4)
 # eyes
 blink=any(abs(t-b)<.067 for b in ([2.73,5.9,15.46,21,24.85,33.36,39.98,43.7] if ed else [.74,4.14,8.7,18.9,23.84,29.71,36.2,40.31,42.42]))
 for side in [-1,1]:
  a=41+side*41;b=-10+side*3
  h=38 if act=='shock' else 24 if act=='flat' else 32
  if ed and (10<t<11.52 or 16.57<t<17.31 or 38<t<38.89):h=15
  if not ed and (35.14<t<36.23 or 39<t<39.57):h=17
  if blink:l((a-27,b),(a+25,b),w=7)
  else:
   e(a,b,32,h,P,6);e(a+focus[0]*14,b+focus[1]*h*.51,8,10,K,0)
  if ed:e(a,b,40,40,'1188caff',6)
  u=side*(12 if ed and 16.34<t<18.85 else 9 if not ed and 19<t<20.7 else 0)-h+b-(25 if act=='shock' else 14)
  l((a-27,u+side*6),(a-4,u-7,a+23,u+(-side*7 if act!='flat' else 1)),w=10)
 if ed:l((-38,-7),(-90,-1),w=6)
 path(skin,[(45,2),(63,19,108,23,96,44),(85,60,42,48,35,42)],6)
 if not ed:path('713823',[(-17,69),(-6,40,39,47,53,52),(66,44,104,55,112,71),(61,74,53,65),(23,75,-17,69)],6)
 mouth(51,91 if not ed else 87+(4*sin((t-31.74)*36) if ed and t>31.74 else 0),m,1 if act=='happy' else -1)
 if not ed and 0<=t<9.48:
  begin(-73,5+46*(t%1.28))
  path('9ad8ef',[(0,-15),(-20,16,18,16,0,-15)],3)
  end()
 # distinctive cap
 if not ed:
  path(hat,[(-147,-64),(-152,-188,-15,-185),(85,-187,104,-144,119,-101),(-11,-105,-147,-64)],10)
  l((-52,-172),(-36,-156,-47,-109),w=5,c='8a4b24')
  e(-30,-183,15,8,K,4)
  path('efaa37',[(-100,-83),(10,-109,183,-129,189,-103),(209,-73,42,-90,-100,-83)],9)
  box(10,-157,65,36,C,5,7);l((24,-137),(45,-149),(61,-137),w=6)
 else:
  path('2c2425',[(-129,-62),(-149,-98,-106,-154,-57,-146),(-53,-172,1,-161,13,-156),(47,-179,162,-151,132,-94),(89,-79,13,-112,-63,-73),(-84,-20),(-121,-24)],9)
  l((-78,-116),(-37,-148,13,-136),w=7,c='715043')
  l((-117,-55),(-96,-78),w=8,c='bea597')
 end()
 if not ed:v.restore()
 if not ed:
  if 3.39<t<4.54:
   q=beat(t,3.39,3.67,4.19,4.54)
   arm(135,221,159,241,143-66*q,194-30*q,jacket,skin)
   l((143-66*q,176-30*q),(143-66*q,176-108*q),w=32)
   l((143-66*q,176-30*q),(143-66*q,176-108*q),w=18,c=skin)
 if ed and (31.47<=t<31.99 or .58<t<.91):
  for i in range(7):
   j=(i*37)%59
   e(26+j,124+i*4+((t-31.47)*153+i*11)%129,5,4,'fac269',2)
 face=0
 hx+=face*114;hy-=face*334;ask+=face
 arm(-142,220,-160+8*ask+face*95,335+11*ask-face*152,hx,hy,jacket,skin)
 if not ed and t<11.03 and t>3.25:cookie(hx-22,hy-28,False)
 if ed and 11.03<=t<11.84:cookie(X+16,Y-29,False)
 if ed and t<1.16:
  begin(X-16,Y-32,1-ease(t,.52,.66),0)
  if t<.66:cookie(0,0,True)
  end()
 if ed and t>31.18:cookie(X-16,Y-32,t>=31.47)
 if ask>.05:
  l((hx+20,hy+8),(hx+20+25*ask,hy+8-24*ask),w=23)
  l((hx+19,hy+8),(hx+20+25*ask,hy+8-24*ask),w=14,c=skin)
  for j in range(-2,2):
   u=hx+14*j;h=hy-13
   l((u,h),(u+j*9*ask,h-(45-abs(j)*9)*ask),w=21)
   l((u,h+4),(u+j*9*ask,h-(45-abs(j)*9)*ask),w=12,c=skin)
 end()
C='fff5cc'


def cookie(x,y,bitten):
 begin(x,y,1,-13)
 for dy,col in [(9,'a7572d'),(0,'ffbe5c')]:
  pts=[]
  for j in range(72):
   a=j*pi/36
   if bitten and 44<j<64:continue
   r=59+2*sin(12*a);pts.append((r*cos(a),dy+r*sin(a)))
  if bitten:pts[45:45]=[(-29,dy-22),(-12,dy-25),(-3,dy-11),(11,dy-19),(26,dy-17),(31,dy-31)]
  path(col,pts,5)
 for a,b in [(-31,4),(-25,-32),(2,-38),(26,-28),(32,10),(-5,31),(-2,0),(-35,27),(21,32)]:
  if not bitten or b>=0:e(a,b,7,6,'75381c',2)
 l((-46,-5),(-41,-26,-33,-28),w=4,c='fff1ad')
 begin(49,29,1,0,-1)
 grip('d59363')
 end()
 end()
def grip(col):
 path(col,[(-10,14),(-16,-7,1,-15),(19,-24,30,-15),(37,-6,25,0),(14,5,10,14),(4,21,-9,18)],4.5)
 l((15,-13),(20,-16,25,-12),w=3,c='ffd2a3')
 for i in range(3):
  begin(11+11*i,18+7*i,1,-30)
  box(-7,-10,14,23,col,3.4,7)
  end()
