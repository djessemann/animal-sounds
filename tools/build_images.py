from PIL import Image,ImageDraw
import json
CUT='/home/claude/assets/cut/'
order=['dog','cat','cow','pig','sheep','rooster','duck','frog','owl','cardinal','bluejay','chickadee','robin','crow','dove','loon','turkey','horse','wolf','bear','bee','elephant','whale','dolphin']
ring=['#FF9EB5','#7CC8F2','#8FDDB0','#C6A6F5','#FFB880','#6FD3D0']
def tint(h,a=.62):
    r,g,b=int(h[1:3],16),int(h[3:5],16),int(h[5:7],16)
    return tuple(round(c+(255-c)*a) for c in (r,g,b))
# cx,cy = head center (fraction of image), s = crop size as fraction of min side
F={
 'dog':(.215,.27,.40),'cat':(.41,.20,.44),'cow':(.75,.25,.34),'pig':(.56,.42,.36),
 'sheep':(.31,.60,.34),'rooster':(.395,.31,.32),'duck':(.70,.37,.32),'frog':(.42,.31,.46),
 'owl':(.47,.33,.60),'cardinal':(.56,.30,.42),'bluejay':(.38,.29,.36),'chickadee':(.40,.19,.38),
 'robin':(.19,.21,.36),'crow':(.27,.18,.34),'dove':(.31,.17,.38),'loon':(.21,.25,.46),
 'turkey':(.49,.40,.50),'horse':(.44,.555,1.40),'wolf':(.64,.31,.40),'bear':(.655,.23,.40),
 'bee':(.37,.32,.52),'elephant':(.537,.32,.46),
 'whale':(.25,.61,.62),'dolphin':(.80,.67,.62),
}
SRC={'horse':CUT+'horse_f.png','whale':'/home/claude/assets/src/whale.webp','dolphin':'/home/claude/assets/src/striped.webp'}
N=320
for i,k in enumerate(order):
    im=Image.open(SRC.get(k,CUT+k+'.png')).convert('RGBA'); w,h=im.size
    cx,cy,s=F[k]; size=s*min(w,h); p=int(size)
    pad=Image.new('RGBA',(w+2*p,h+2*p),(0,0,0,0)); pad.paste(im,(p,p))
    x0=cx*w-size/2+p; y0=cy*h-size/2+p
    crop=pad.crop((round(x0),round(y0),round(x0+size),round(y0+size))).resize((N,N),Image.LANCZOS)
    bg=Image.new('RGBA',(N,N),tint(ring[i%6])+(255,)); bg.alpha_composite(crop)
    bg.convert('RGB').save(f'/home/claude/build/i/{k}.webp',quality=82)
T=170; sheet=Image.new('RGB',(6*T,4*T),'white'); mask=Image.new('L',(T,T),0); ImageDraw.Draw(mask).ellipse((4,4,T-4,T-4),fill=255)
for i,k in enumerate(order):
    sheet.paste(Image.open(f'/home/claude/build/i/{k}.webp').resize((T,T)),((i%6)*T,(i//6)*T),mask)
sheet.save('circles.png')
