import numpy as np, soundfile as sf, subprocess, math, random, os
from kokoro_onnx import Kokoro
exec(open('n.py').read().split("random.seed(3)")[0])
L=[('hook',"Your brain has forty seven tabs open right now. And you wonder why you can't focus."),
('why',"Every unfinished thing keeps running in the background. The exam. The message you forgot. That song. Each one steals a little attention."),
('loop',"So you read the same page three times, and nothing stays. You're not lazy. You're overloaded."),
('dump',"Here's the fix. Grab a piece of paper, set a timer for two minutes, and write down everything on your mind. No order. No judging. Just empty it."),
('sort',"Now mark each line. Do it today. Do it later. Or let it go."),
('pick',"Then circle just one thing. Only one. The rest is safe on paper, so your brain can stop holding it."),
('tiny',"Make the first step tiny. Not, study biology. Just, open the book to page one."),
('go',"Now work on it for ten minutes. If a new thought pops up, write it down, and go back."),
('end',"Close the tabs. Start one. Save this video for your next study session, and follow for daily focus tips.")]
k=Kokoro('k.onnx','voices.bin');audio=[];durs=[]
for key,s in L:
    a,sr=k.create(s,voice='am_michael',speed=1.0,lang='en-us')
    d=math.ceil((len(a)/sr+.55)*24)/24;durs.append(d)
    audio.append(np.concatenate([a,np.zeros(int(round(d*sr))-len(a))]))
sf.write('a.wav',np.concatenate(audio),sr);print(sum(durs),[round(x,1) for x in durs])
random.seed(3)
tabs=['exam?','reply to Sam','dinner','that song','gym','money','emails','what did I say?','homework','phone']
pos=[(190,520),(820,500),(500,600),(200,720),(880,700),(170,900),(890,900),(520,760),(270,1030),(830,1060)]
def paper(d,h=1140): d.rounded_rectangle([230,560,850,h],25,fill=WHITE,outline=SH,width=6)
def title(d,a,b,c=GT): text(d,250,a,76,DARK);text(d,355,b,86,c)
def row(d,y,s,c=DARK,size=44): d.text((540,y),s,font=font(size),fill=c,anchor='mm')
os.system('rm -rf g; mkdir g');n=0;T=0
for (key,_),dur in zip(L,durs):
    for i in range(round(dur*FPS)):
        t=i/FPS;T+=1/FPS;p=t/dur
        im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
        d.ellipse([-250,300,650,1200],fill=BG2);d.ellipse([650,100,1350,800],fill=BG2);pose='idle'
        if key=='hook':
            title(d,'Your brain has','47 tabs open',RED);pose='stress'
            for j,(x,y) in enumerate(pos):
                q=ease((t-.25*j)*4)
                if q>0: card(d,x,y+math.sin(T*3+j)*10,q,tabs[j])
        elif key=='why':
            title(d,'Unfinished things','keep running',RED);pose='stress'
            for j,s in enumerate(['exam?','forgot to reply','that song','dinner?','money']):
                if p>j*.16:
                    y=540+j*125;card(d,540,y,1,s,44)
                    d.rounded_rectangle([340,y+52,740,y+68],8,fill=WHITE);d.rounded_rectangle([340,y+52,340+400*((T*.6+j*.23)%1),y+68],8,fill=RED)
        elif key=='loop':
            title(d,'Same page.','3 times.',RED);pose='stress'
            paper(d,1080);r=int(p*3*6)%6
            for j in range(6):
                d.rounded_rectangle([300,630+j*70,780-(j%3)*70,655+j*70],12,fill=RED if j==r else (210,200,185))
            if p>.65: d.rounded_rectangle([180,440,900,520],40,fill=DARK);row(d,480,"Not lazy. Overloaded.",WHITE,46)
        elif key=='dump':
            title(d,'Empty your head','onto paper');text(d,460,'2 minutes. No order.',46,DARK);pose='write'
            paper(d)
            for j,s in enumerate(tabs):
                if p>.25+j*.065: d.text((320,620+j*48),'•  '+s,font=font(34),fill=DARK,anchor='lm')
            sec=max(0,int(120*(1-p)));d.rounded_rectangle([780,500,990,590],45,fill=GT);d.text((885,545),f'{sec//60}:{sec%60:02d}',font=font(44),fill=WHITE,anchor='mm')
        elif key=='sort':
            title(d,'Mark each line','3 choices')
            for j,(a,b,c) in enumerate([('TODAY','homework',GT),('LATER','reply to Sam',(210,140,50)),('LET GO','that song',RED)]):
                q=ease((p-.2-j*.22)*6)
                if q>0:
                    y=630+j*190;x=540+(1-q)*900
                    d.rounded_rectangle([x-330,y-70,x+330,y+70],35,fill=WHITE,outline=c,width=8)
                    d.text((x-290,y),a,font=font(46),fill=c,anchor='lm');d.text((x+290,y),b,font=font(36),fill=DARK,anchor='rm')
        elif key=='pick':
            title(d,'Circle','just ONE');paper(d,1080)
            for j,s in enumerate(['reply to Sam','homework','gym','emails','dinner']):
                row(d,640+j*85,s,DARK if (j==1 or p<.3) else (185,175,160))
            if p>.15: d.arc([350,680,730,770],-90,-90+360*ease((p-.15)*4),fill=RED,width=10)
        elif key=='tiny':
            title(d,'Make step one','tiny')
            d.rounded_rectangle([200,580,880,700],60,fill=WHITE,outline=RED,width=7);row(d,640,'Study biology',DARK,50)
            if p>.4: d.line([(300,640),(300+480*ease((p-.4)*5),640)],fill=RED,width=12)
            if p>.6:
                d.rounded_rectangle([200,820,880,940],60,fill=GT);row(d,880,'Open the book: page 1',WHITE,46)
                d.polygon([(500,730),(580,730),(540,790)],fill=GT)
        elif key=='go':
            title(d,'Just','10 minutes');pose='write'
            cx,cy,r=540,800,250;d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=WHITE,outline=SH,width=10)
            d.arc([cx-r+25,cy-r+25,cx+r-25,cy+r-25],-90,-90+360*(1-p),fill=GT,width=34)
            s=int(600*(1-p));row(d,800,f'{s//60}:{s%60:02d}',DARK,100)
            if .4<p<.85: card(d,860,560,1,'new thought? write it',30)
        else:
            text(d,280,'Close the tabs.',82,DARK);text(d,390,'Start one.',100,GT);pose='wave'
            d.ellipse([410,540,670,800],outline=GT,width=18);d.line([(470,675),(525,730),(620,615)],fill=GT,width=26,joint='curve')
            d.rounded_rectangle([220,865,860,955],45,fill=GT);text(d,910,'Save this for later',46,WHITE)
            if p>.6: text(d,1030,'Follow @dailyfocus.tips',46,DARK)
        man(d,T,pose);im.save(f'g/{n:05d}.png');n+=1
