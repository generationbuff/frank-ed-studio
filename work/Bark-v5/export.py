from opening import *
import subprocess as sp
w=int(sys.argv[1])
h=w*16//9
cmd=f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {w}x{h} -r 30 -i pipe:0 -i ../Bark-v4/Frank-Ed-Barking-V4.mp4 -i mix.flac'.split()
graph=f'[0:v]scale=out_color_matrix=bt709,format=yuv420p,setsar=1[a];[1:v]trim=start_frame=34,setpts=PTS-STARTPTS,scale={w}:{h},setsar=1[b];[a][b]concat=n=2:v=1:a=0[out]'
p=sp.Popen(cmd+['-filter_complex',graph,'-map','[out]','-map','2:a','-c:v','libx264','-preset','veryfast','-threads','5','-r','30','-crf','19' if w==1080 else '24','-maxrate','4300k','-bufsize','4200k','-pix_fmt','yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart','Barking-V5.mp4' if w==1080 else 'small.mp4'],stdin=sp.PIPE)
for n in range(40):p.stdin.write(make(n,w).tobytes())
p.stdin.close();assert p.wait()==0
