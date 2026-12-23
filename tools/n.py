from PIL import Image, ImageDraw, ImageFont
import math,subprocess,random
def font(s):
    p=subprocess.run(['fc-match','-f','%{file}','Poppins:bold'],capture_output=True,text=True).stdout
    return ImageFont.truetype(p,s)
W,H,FPS=1080,1920,24
DARK=(40,33,31);GT=(70,135,90);RED=(218,75,75);HOOD=(78,140,90);SH=(46,100,62);HEAD=(170,174,180);HI=(200,204,210);BG=(241,232,215);BG2=(234,222,200);WHITE=(255,252,245)
def ease(x): x=max(0,min(1,x));return 1-(1-x)**3
def limb(d,pts,w,c):
    d.line(pts,fill=c,width=w,joint='curve')
    for x,y in (pts[0],pts[-1]): d.ellipse([x-w/2,y-w/2,x+w/2,y+w/2],fill=c)
def hand(d,x,y): d.ellipse([x-48,y-48,x+48,y+48],fill=HEAD,outline=(120,124,130),width=5)
def man(d,t,pose):
    b=math.sin(t*2.5)*7;cx,cy=540,1330+b;tilt=14*math.sin(t*9) if pose=='stress' else 0
    d.ellipse([cx-215+tilt,cy-265,cx+215+tilt,cy+200],fill=HOOD)
    d.ellipse([cx-168+tilt,cy-220,cx+168+tilt,cy+175],fill=SH)
    d.rounded_rectangle([cx-330,cy+120,cx+330,2100],170,fill=HOOD)
    d.ellipse([cx-185,cy+95,cx+185,cy+225],fill=SH)
    d.ellipse([cx-135+tilt,cy-205,cx+135+tilt,cy+155],fill=HEAD,outline=(120,124,130),width=6)
    d.ellipse([cx-90+tilt,cy-165,cx+5+tilt,cy-55],fill=HI)
    for s in (-1,1):
        limb(d,[(cx+s*65,cy+215),(cx+s*75,cy+420)],14,WHITE)
    d.rounded_rectangle([cx-185,cy+500,cx+185,cy+660],55,outline=SH,width=12)
    for s in (-1,1):
        sh=(cx+s*265,cy+260)
        if pose=='stress': el=(cx+s*380,cy+150);h=(cx+s*155+tilt,cy-70)
        elif pose=='write' and s==1: el=(cx+360,cy+390);h=(cx+180+math.sin(t*11)*35,cy+420)
        elif pose=='wave' and s==1: el=(cx+390,cy+180);h=(cx+375+math.sin(t*7)*35,cy-90)
        else: el=(cx+s*350,cy+490);h=(cx+s*230,cy+610)
        limb(d,[sh,el,h],105,HOOD);hand(d,*h)
def text(d,y,s,size,c): d.text((540,y),s,font=font(size),fill=c,anchor='mm')
def card(d,x,y,s,label,size=36):
    w=font(size).getlength(label)+70
    d.rounded_rectangle([x-w/2*s,y-42*s,x+w/2*s,y+42*s],20,fill=WHITE,outline=SH,width=4)
    if s>.7: d.text((x,y),label,font=font(size),fill=DARK,anchor='mm')
random.seed(3)
tabs=['exam?','reply to Sam','dinner','that song','gym','money','emails','what did I say?','homework','phone']
pos=[(190,520),(820,500),(500,600),(200,720),(880,700),(170,900),(890,900),(520,760),(270,1030),(830,1060)]
S=[(3.5,'hook'),(3.5,'why'),(5,'dump'),(4.5,'pick'),(3,'end')]
n=0;T=0
for dur,k in S:
    for i in range(int(dur*FPS)):
        t=i/FPS;T+=1/FPS;p=t/dur
        im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
        d.ellipse([-250,300,650,1200],fill=BG2);d.ellipse([650,100,1350,800],fill=BG2)
        if k=='hook':
            text(d,250,'Your brain has',78,DARK);text(d,355,'47 tabs open',94,RED)
            man(d,T,'stress')
            for j,(x,y) in enumerate(pos): 
                s=ease((t-.15*j)*4)
                if s>0: card(d,x,y+math.sin(T*3+j)*10,s,tabs[j])
        elif k=='why':
            text(d,250,"That's why",78,DARK);text(d,355,"you can't focus",86,RED)
            man(d,T,'stress')
            d.ellipse([390,500,690,800],outline=RED,width=22)
            a=T*5;d.arc([430,540,650,760],a*57,a*57+260,fill=DARK,width=20)
            text(d,880,'loading...',48,DARK)
        elif k=='dump':
            text(d,250,'Write every one',78,DARK);text(d,355,'down on paper',86,GT)
            text(d,460,'2 minutes. No order.',46,DARK)
            d.rounded_rectangle([290,540,790,1000],25,fill=WHITE,outline=SH,width=6)
            for j in range(10):
                x,y=pos[j];q=ease((t-.3-.38*j)*2.5);ty=590+j*40
                if q<1: card(d,x+(540-x)*q,y+(ty-y)*q,1-.25*q,tabs[j])
                else: d.text((340,ty),'• '+tabs[j],font=font(30),fill=DARK,anchor='lm')
            man(d,T,'write')
        elif k=='pick':
            text(d,250,'Now circle',78,DARK);text(d,355,'just ONE',100,GT)
            text(d,460,'The rest can wait. It\'s saved.',44,DARK)
            d.rounded_rectangle([250,560,830,990],25,fill=WHITE,outline=SH,width=6)
            for j,s in enumerate(['reply to Sam','homework','gym','emails','dinner']):
                d.text((540,625+j*75),s,font=font(44),fill=DARK if (j==1 or p<.4) else (185,175,160),anchor='mm')
            if p>.25: d.arc([360,655,720,745],-90,-90+360*ease((p-.25)*4),fill=RED,width=10)
            man(d,T,'idle')
        else:
            text(d,280,'Close the tabs.',82,DARK);text(d,390,'Start one.',100,GT)
            d.ellipse([410,540,670,800],outline=GT,width=18);d.line([(470,675),(525,730),(620,615)],fill=GT,width=26,joint='curve')
            d.rounded_rectangle([220,865,860,955],45,fill=GT);text(d,910,'Save this for later',46,WHITE)
            man(d,T,'wave')
        im.save(f'g/{n:04d}.png');n+=1
