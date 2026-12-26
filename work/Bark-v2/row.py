from cast import *
def hull(pts):
 pts=sorted(set(pts))
 def half(seq):
  r=[]
  for p in seq:
   while len(r)>1:
    a,b=r[-2:]
    if (b[0]-a[0])*(p[1]-a[1])>(b[1]-a[1])*(p[0]-a[0]):break
    r.pop()
   r.append(p)
  return r[:-1]
 return half(pts)+half(pts[::-1])
from PIL import Image
import soundfile as sf
snd=sf.read("dry.wav")[0]
times=json.load(open("Timing.json"))
def row(t,W):
 ss=sk.Surface(W,W*16//9);v=ss.getCanvas();init(v);v.scale(W/1080,W/1080)
 E=lambda a,b:ease(t,a,b)
 def grad(x,y,w,h,a,b):
  v.drawRect(sk.Rect.MakeXYWH(x,y,w,h),sk.Paint(Shader=sk.GradientShader.MakeLinear([(x,y),(x,y+h)],[int('ff'+a,16),int('ff'+b,16)])))
 # Camera target, yaw, elevation, distance, lens scale
 for start,stop,L,R in cams:
  if start<=t<stop:
   cam=np.array(L)+(np.array(R)-L)*E(start,stop);break
 x,y,z,a,b,D,F=cam;a*=pi/180;b*=pi/180
 right=np.array([cos(a),0,sin(a)]); back=np.array([-sin(a)*cos(b),-sin(b),cos(a)*cos(b)]);down=np.cross(back,right)
 M=np.stack([right*F*D-540*back,down*F*D-960*back,-back])
 O=np.array([540,960,1])*D-M@np.array([x,y,z])
 def uv(p):
  q=M@p+O;return tuple(q[:2]/max(2,q[2]))
 def face(o,du=(1,0,0),dv=(0,1,0)):
  q=np.column_stack([M@du,M@dv,M@o+O]);v.save();v.concat(sk.Matrix.MakeAll(*(q/q[2,2]).ravel()))
 def poly(points,c,w=0):
  path(c,[uv(p) for p in points],w)
 def front(z):face([0,0,z])
 def side(x,z=0):face([x,0,z],(0,0,1))
 def flat(y):face([0,y,0],(1,0,0),(0,0,1))
 v.clear(0xffc1d3df)
 front(-4100);grad(-8100,-2520,12400,6000,'a7bdce','38455a');v.restore()
 flat(1600);grad(-4500,-4000,6300,5300,'132539','374258')
 for x1 in range(-1900,1000,83):l((x1,-3600),(x1,1270),w=2,c='32506a')
 for z1 in range(-3300,1220,330):l((-2700,z1),(970,z1),w=3,c='25374a')
 for x1 in [-485,-434]:box(x1,-3800,9,5120,'f5c878',0)
 v.restore()
 flat(58);grad(-5500,-4100,6730,5550,'b4c3d2','fffbeb')
 for x1 in [-600,-192,614]:
  box(x1,-3880,42,5180,'657283',0);box(x1+4,-3880,34,5180,'fff8da',0)
 v.restore()
 side(920);grad(-4100,50,5560,1550,'778fa7','e4e0d2')
 for k in range(-4,2):
  box(760*k-378,436,753,1025,'ced4d7',3,21)
  box(760*k-374,441,744,1003,'ece8db',0,22)
  box(760*k-377,1390,752,64,'b5c1c6',0)
  if k==0:continue
  for r,col in [(0,'596878'),(10,'e2e4df'),(27,'7f97aa'),(34,'a7dbf9')]:box(760*k-198+r,505+r,396-2*r,538-2*r,col,0,128-r)
 v.restore()
 for n in range(12):
  def arc(n):return (580+340*sin(n*pi/24),58+393*(1-cos(n*pi/24)))
  q,r=arc(n);h,i=arc(n+1);g1=158+int(75*cos((n-4)*.22))
  poly([(q,r,-4080),(h,i,-4080),(h,i,1250),(q,r,1250)],'%02x%02x%02x'%(g1,g1+6,g1+9))
 for k in range(-4,2):
  j=760*k
  poly([(-68,102,j-373),(710,102,j-373),(724,290,j-373),(-40,317,j-373)],'708396')
  face([-42,317,j],(0.01,0,1),(1,-.03,0))
  box(-371,0,742,770,'bbc7cd',4,26);box(-315,171,630,401,'8b9fae',3,37)
  for a1 in (-194,0,194):
   for r,col in [(70,'536a7e'),(61,'e6e4dc'),(47,'263c51'),(32,'617584')]:e(a1,272,r,r,col,0)
   e(a1,465,51,51,'fffce4',5)
  box(-366,711,732,28,'fff0bc',0);v.restore()
  side(-43,j);box(-370,54,740,266,'f5f1e6',3,22);box(-92,209,184,49,'546375',0);v.restore()
 def seat(A,Z):
  flat(1598);e(A,Z,245,364,'76102132',0);v.restore()
  for j in [-124,124]:
   front(Z+58);box(A+j-19,1310,38,278,'65798b',5);box(A+j-15,1320,7,238,'aabeba',0);box(A+j-50,1562,101,36,'19283e',5);v.restore()
  side(A-193,Z);box(-227,546,128,810,'17293e',5,46);box(-147,1220,354,139,'1c334c',4,26);v.restore()
  flat(1220);box(A-191,Z-143,381,346,'487391',6,43);v.restore()
  front(Z+201);box(A-189,1227,378,136,'1c3351',6,41);box(A-178,1231,356,81,'487390',0,30);v.restore()
  for k1 in range(5):
   front(Z-160+17*k1);box(A-193,534,386,718,'223752' if k1!=4 else '365c79',4,76);v.restore()
  front(Z-90)
  for k1 in range(15):l((A-159+k1*23,668),(A-159+k1*23,1194),c='446b89',w=3)
  box(A-156,554,312,214,'fff2db',5,41);box(A-119,578,236,12,'cc6544',0)
  e(A,885,174,273,'410c1d32',0);v.restore()
  side(A-204,Z);box(-122,1087,325,45,'192837',6,16);box(104,1115,63,202,'667b91',5);v.restore()
  flat(1087);box(A-204,Z-120,46,321,'a3b2bc',3);v.restore()
  front(Z+202);box(A-204,1085,44,47,'8899ab',4);v.restore()
 for Z in [-3040,-2280,-1520,-760]:
  for A in [620,212,-196,-1110,-1518]:seat(A,Z)
 # Cut a real aperture. Far apron, terminal, jet bridge, traffic and near glass.
 def aperture(X,r):
  shape=sk.Path()
  for j1,(sx,sy) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]):
   for idx in range(17):
    theta=(j1+idx/16)*pi/2
    uv1=uv([X,776+sy*99+(102+r)*sin(theta),sx*27+(102+r)*cos(theta)])
    if j1+idx:shape.lineTo(*uv1)
    else:shape.moveTo(*uv1)
  shape.close();return shape
 v.drawPath(aperture(920,27),pen('b1b4b2'))
 v.drawPath(aperture(920,23),pen('fbf8ea'))
 v.save()
 v.clipPath(aperture(920,16),True)
 for depth in range(27):
  r=16-depth*.46;value=211-depth*2
  v.drawPath(aperture(920+depth,r),pen('%02x%02x%02x'%(value-5,value+1,value+4)))
 v.drawPath(aperture(946,5),pen('354458'))
 v.save();v.clipPath(aperture(946,0),True)
 v.drawPaint(sk.Paint(Shader=sk.GradientShader.MakeLinear([(0,70),(0,1500)],[0xff489ddb,0xffb6e3ff,0xffffebc0],[0,.6,1])))
 flat(1080);grad(-300,-17000,15000,17600,'98acbe','798b94')
 for m1 in range(24):
  box(1000+m1*380,-15900,5,16600,'788990',0)
  box(1200,-15200+m1*630,10500,6,'677d8d',0)
 box(2240,-9800,33,10300,'ffc156',0)
 for q in [1340,1510,1740,2210,2610,3000,4200,5350]:
  box(q,-16000,14,16460,'f8f2dd' if q!=1740 else 'ffc122',0)
 for q0 in range(-13500,700,460):
  q=q0-t*610%460
  box(1340,q,410,25,'eff1e9',0)
  box(2860,q,90,290,'eeeee8',0)
 v.restore()
 side(6690)
 for k1 in range(27):
  a1=-19800+740*k1;h1=835+122*sin(k1*17)
  box(a1,h1,739,1080-h1,'83a5bc',0)
  for j1 in range(2):box(a1+23,h1+21+j1*53,700,22,'a3bdd0',0)
 v.restore()
 side(4420)
 box(-6700,407,100,675,'788290',0);box(-6790,356,284,113,'293c58',0);box(-6773,372,245,47,'85c6eb',0);box(-6660,192,8,164,'2e4459',0)
 for i in range(-1,4):
  z1=-780-i*2350-((t*280)%2350)
  path('21639a',[(z1,945),(z1+103,530),(z1+250,539),(z1+412,934)],3)
  path('fbb142',[(z1+73,658),(z1+263,568),(z1+282,614),(z1+54,733)],0)
  path('eaf4ff',[(z1-460,925),(z1+460,793),(z1+555,821),(z1-230,989)],4)
  e(z1-411,927,800,90,'edf3f5',3)
  box(z1-1130,892,117,28,'213955',2)
  for q1 in (-865,-168):
   box(z1+q1,986,12,74,'24374d',0);e(z1+q1,1059,23,21,'162635',0)
  for j1 in range(17):box(z1-1120+62*j1,893,26,35,'335577',0)
  e(z1-224,1013,69,65,'43637d',2);e(z1-224,1014,49,50,'1e2e43',1)
 v.restore()
 for j1 in range(3):
  a1=-1210-(t-11.8)*520+221*j1
  flat(1079);e(2000,a1+109,139,151,'76132431',0);v.restore()
  def block(y1,width,h1,depth,col):
   poly([(1900,y1,a1),(1900+depth,y1,a1),(1900+depth,y1,a1+width),(1900,y1,a1+width)],'ffe8ac' if not j1 else 'dbe2e6')
   poly([(1900,y1,a1+width),(1900+depth,y1,a1+width),(1900+depth,y1+h1,a1+width),(1900,y1+h1,a1+width)],'725b46')
   side(1900,a1);box(0,y1,width,h1,col,4,5);v.restore()
  block(960,198,74,154,'ffb225' if not j1 else 'b5c4ce')
  side(1894,a1)
  if not j1:
   box(74,883,100,80,'183747',5);box(84,896,34,51,'9adeee',0);box(128,896,38,51,'67accc',0);box(124,865,19,19,'ff8935',1);box(5,975,20,14,'fffccb',0)
  else:
   for q1 in range(3):box(9+61*q1,914,54,52,['723a2c','254762','b47749'][q1],4)
  for k1 in [38,158]:
   e(k1,1049,30,30,'161d27',4);e(k1,1049,13,13,'c0cad5',0)
  l((186,1013),(225,1013),c='253746',w=6);v.restore()
 v.restore()
 side(946,-946)

 for a in (854,874):l((a,742),(a+97,609),w=9,c='48ffffff')
 if False:
  e(945,923,35,25,'46446377',0)
  for j in range(3):
   b=sin(j*1.14-1.25);d=cos(j*1.14-1.25)
   l((945+35*d,923+35*b),(945+(54+6*sin(t*10))*d,923+(54+6*sin(t*10))*b),w=6,c='ffffff')
 e(956,916,14,14,'122639',4);e(953,911,4,4,P,0)
 v.restore();v.restore()
 seat(-196,0)

 who=next((int(r=='M') for i,j,r,q in times if i<=t<j),-1)
 k=int(t*48000);amp=np.mean(abs(snd[k:k+2400])) if k<len(snd) else 0
 for ed,a in [(False,620),(True,212)]:
  talk=ed==(who==0) and amp>.009
  m=('OO' if amp<.03 else ['EE','OH','AH','F','AH'][int(t*12)%5]) if talk else 'M'
  act=('happy' if t>31.74 else 'shock' if t<1 else 'flat') if ed else 'shock' if t<5.96 or t>27 or 9<t<10.5 else 'flat'
  look=(.61,.91) if ed and (t<2.8 or 9.62<t<11.28) else (.99,.02) if ed else ((-.54,.87) if t<3.27 or 4.63<t<6 or 28<t<30.2 else (.99,0) if 10.28<t<11.8 else (-.99,.08))
  seat(a,0)
  front(0)
  box(a-154,1168,308,147,'1a293e',7,57)
  for j in [-1,1]:
   lift=(beat(t,1.42,1.69,1.93,2.14)+beat(t,15.8,16.3,16.7,17.1))*(j==-1) if ed else (beat(t,5.28,5.51,5.55,5.66)+beat(t,5.84,5.94,6,6.26))*(j==1)+beat(t,5.44,5.68,5.74,5.88)*(j==-1)+beat(t,28,28.47,28.95,29.3)*(j==1)
   knee=a+j*(88+3*lift);foot=a+j*93;base=1546-12*lift
   col='293b52' if ed else '365674'
   v.restore()
   flat(1599)
   for m1 in range(5):e(foot+10*j,284,103-7*m1,150-11*m1,'39061526',0)
   v.restore()
   # Shoe in world coordinates. Rotate about back edge of outsole.
   tilt=lift*.177;yaw=.22*j+.04
   def toe(u,h,d):
    d1=d*cos(tilt)-h*sin(tilt)
    return uv([foot+u*cos(yaw)+d1*sin(yaw),1599-h*cos(tilt)-d*sin(tilt),198-u*sin(yaw)+d1*cos(yaw)])
   rings=[(0,65,0,210,'111723'),(7,70,0,213,'1f2130'),(18,71,0,213,'151723'),(23,70,0,212,'d7b882'),(28,68,2,211,'58332b'),(40,67,3,209,'734029'),(53,65,4,202,'9c562d'),(63,63,5,187,'b56532'),(71,59,6,162,'c27a42'),(85,56,7,121,'995332'),(101,55,9,106,'864028'),(116,56,9,97,'4b2f28')]
   def ring(h,r,lo,hi):
    return [toe(r*cos(q),h,lo+(hi-lo)*(.5+.5*sin(q))) for q in np.linspace(0,2*pi,25)]
   shapes=[ring(*v1[:4]) for v1 in rings]
   path(K,hull(sum(shapes,[])),8)
   for k1,shape in enumerate(shapes):
    h,r,lo,hi,c=rings[k1]
    if ed and k1>3:c=['31232a','412c2c','533631','644335','765240','5c4033','50352c','2e2127'][k1-4]
    if k1:path(c,hull(shapes[k1-1]+shape),0)
    if k1==0:path(c,shape,2)
   # Continuous trouser mesh. Both cuffs share the heel pivot with the shoe.
   def joint(y0,rx,rz,cx,cz):
    return [uv([cx+rx*cos(q),y0,cz+rz*sin(q)]) for q in np.linspace(0,2*pi,33)]
   def cuff(h,r,depth):
    return [toe(r*cos(q),h,53+depth*sin(q)) for q in np.linspace(0,2*pi,33)]
   jointY=1303-8*lift
   thigh=joint(jointY,59,60,knee,246)
   hip=joint(1236,75,62,a+j*78,40)
   cap=joint(jointY-45,55,45,knee,238)
   clothHip=hull(hip+thigh+cap)
   path(col,clothHip,6)

   l(uv([a+j*105,1207,60]),uv([knee+j*35,jointY-49,226]),w=3,c='839eb4')
   shin=joint(1375,61,61,(knee+foot)/2,246)
   hem=cuff(110,63,55)
   edge=cuff(119,65,56)
   fold=cuff(140,65,56)
   mid=cuff(148,61,51)
   deep='1b2a40' if ed else '233f5a'
   light='405871' if ed else '527495'
   def cloth(P1,P2,shade,line=0):
    points=hull(P1+P2)
    path(shade,points,line)
    left=min(z[0] for z in points);right=max(z[0] for z in points)
    pp=sk.Path();pp.moveTo(*points[0])
    for z1 in points[1:]:pp.lineTo(*z1)
    pp.close()
    v.drawPath(pp,sk.Paint(Shader=sk.GradientShader.MakeLinear([(left,0),(right,0)],[0x41081829,0x10071b28,0x08daedff,0x23ffffff,0x17203957],[0,.24,.62,.92,1]),AntiAlias=True))
   arc=[uv([knee+60*cos(q),jointY+40*sin(q),246]) for q in np.linspace(pi,2*pi,17)]
   cap=arc+joint(jointY-21,56,34,knee,242)
   path(K,hull(hem+edge+fold+mid+shin+thigh+cap),6)
   cloth(hem,cap,col)
   cloth(hem,fold,deep,0)
   cloth(edge,fold,col,0)

   l(*edge[2:15],c='a591a7b9',w=2)
   l(*fold[:17],c='142235',w=4)
   l(*mid[3:13],c=deep,w=3)
   front(246)
   l((knee-32,jointY+14),(knee+2,jointY+20,knee+30,jointY+7),w=3.4,c='77122233')
   l((knee+12,jointY+22),(knee+34,jointY+16),w=2.8,c='55203344')
   l((knee+43,jointY+23),(foot+46,base-119),w=2.5,c='5ad7f1ff')
   v.restore()
   path('412a27' if ed else '784024',[toe(-34,104,99),toe(34,104,99),toe(31,71,151),toe(-31,71,151)],3)
   for k1 in range(4):
    d=109+k1*13;h=97-k1*7
    for u in [-26,26]:e(*toe(u,h,d),5,5,K,0)
    for col1,w1 in [(K,9),('f8d49f' if not ed else 'bfa591',5)]:l(toe(-26,h,d),toe(0,h+5,d+7),toe(26,h,d),c=col1,w=w1)
   l(*[toe(54*cos(q),65,159+24*sin(q)) for q in np.linspace(.25,2.9,12)],c='643d2d',w=3)
   front(0)

  v.restore();front(0)
  man(a,790 if not ed else 795+3*sin(t*4),1,ed,t,act,m,talk,look)
  v.restore()
 if t<=3.25:
  front(0)
  cookie(451+17*sin(t*3)+9*sin(4*t),1257+8*sin(t*6)+6*sin(t*4),False)
  v.restore()
 # sun through side windows and falloff towards aisle
 v.drawPaint(sk.Paint(Shader=sk.GradientShader.MakeLinear([(40,1540),(1110,550)],[0x33091732,0x00174865,0x32ffdb8e],[0,.56,1])))
 v.drawPaint(sk.Paint(Shader=sk.GradientShader.MakeRadial((546,902),1280,[0x0005142e,0x0005142e,0x5605162e],[0,.52,1])))
 return Image.frombytes("RGBA",(W,W*16//9),ss.makeImageSnapshot().tobytes(),"raw","BGRA").convert("RGB")

cams=[
(0,1.62,[457,1040,0,26,9,1870,.98],[472,1010,0,12,3,1780,1.09]),
(1.62,2.79,[461,1230,0,24,18,1300,2.25],[453,1225,0,8,8,1170,2.65]),
(2.79,3.25,[564,1511,232,22,14,1200,1.75],[578,1510,220,16,11,1100,1.93]),
(3.25,4.68,[658,813,0,18,-6,1530,1.91],[637,842,0,8,5,1560,1.63]),
(4.68,5.37,[453,1040,0,16,9,1860,.96],[482,1121,0,27,17,1860,.91]),
(5.37,6.02,[598,1487,231,18,8,1310,1.64],[666,1490,255,26,14,1250,1.72]),
(6.02,7.44,[234,824,0,3,1,1610,1.69],[206,866,0,13,5,1750,1.53]),
(7.44,9.16,[450,1006,0,22,7,1830,1.03],[469,962,0,8,2,1710,1.13]),
(9.16,10.31,[630,846,0,12,5,1660,1.46],[645,822,0,20,-6,1620,1.85]),
(10.31,11.37,[432,1004,0,17,7,1970,.98],[492,1003,0,32,10,1890,1.03]),
(11.37,11.84,[708,890,0,34,3,1660,1.32],[944,772,0,57,0,1110,2.91]),
(15.86,17.31,[475,1040,0,23,15,1950,.93],[581,904,0,11,4,1740,1.41]),
(21.49,23.42,[610,858,0,17,-4,1690,1.57],[483,1001,0,9,4,1780,1.03]),
(27.73,28.22,[592,1505,227,12,11,1200,1.58],[590,1513,240,22,9,1180,1.76]),
(28.22,29.52,[466,1117,27,27,12,1910,.89],[494,1011,0,9,3,1750,1.13]),
(29.52,30.19,[493,1040,0,18,14,1320,2.66],[477,1035,0,10,8,1370,3.03]),
(30.19,31.4,[598,859,0,22,-3,1500,1.46],[634,824,0,10,5,1450,1.79]),
(31.4,31.89,[285,916,0,5,0,1400,2.78],[285,940,0,9,1,1410,2.39]),
(31.89,34,[216,856,0,6,4,1610,1.61],[252,886,0,13,3,1710,1.44])]
