import sys,math,subprocess,re,numpy as np,soundfile as sf
from PIL import Image,ImageDraw
from kokoro_onnx import Kokoro
exec(open('n.py').read().split("random.seed(3)")[0])
# each line: (spoken, title1, title2, color, prop, data, pose)
V={
'phone':[
("Your phone is stealing your focus, even when you don't touch it.","Even face down","it steals focus",RED,'phone',[],'stress'),
("It sits right there on your desk. Silent. Face down.","It just","sits there",RED,'phone',[],'idle'),
("But part of you is still waiting for it. Did someone reply? Did I miss something?","Part of you","is waiting",RED,'cards',['new reply?','missed call?','group chat','one like','what if?'],'stress'),
("And the more notifications you get, the more your brain learns to expect the next one.","It learns to","expect more",RED,'bars',['1 alert','5 alerts','20 alerts'],'stress'),
("So every few minutes, you check. Just for a second.","Just a","second",RED,'clock',['0:01'],'stress'),
("But coming back takes much longer than a second. You have to find your place again.","Coming back","costs more",RED,'bars',['check phone','find your place','refocus'],'stress'),
("Here's the fix. Put your phone in another room. Not in your pocket. Not face down. Another room.","Put it in","another room",GT,'list',['pocket','face down','another room'],'idle'),
("Need it for a timer? Use a clock. Waiting for a call? Turn on the ringer for that one person only.","No","excuses",GT,'list',['timer: use a clock','one contact rings','everything else waits'],'idle'),
("Now try twenty five minutes. It may feel strange at first. That's the habit talking.","Try","25 minutes",GT,'clock',['25:00'],'write'),
("Then take five minutes, and check everything at once.","Then","5 minutes",GT,'clock',['5:00'],'idle'),
("Tonight, try it once. Save this, and follow for daily focus tips.","Try it","tonight",GT,'end',[],'wave')],
'start':[
("You're not lazy. You just can't start. And there's a fix for that.","You're not lazy","you're stuck",RED,'cards',['later','tomorrow','after lunch','one more video','Monday'],'stress'),
("The task looks huge. Write the whole essay. Study all five chapters.","The task","looks huge",RED,'bars',['whole essay','all 5 chapters','the entire project'],'stress'),
("Your brain sees a mountain, so it looks for something easier. Like your phone.","So you","escape",RED,'phone',[],'stress'),
("And the longer you wait, the heavier it feels. Now you're tired, and you haven't done anything yet.","Waiting","makes it heavier",RED,'bars',['morning','afternoon','night'],'stress'),
("Use the two minute start. Shrink the task until it takes two minutes to begin.","The 2 minute","start",GT,'clock',['2:00'],'idle'),
("Not, write the essay. Just, write one bad sentence.","Write one","bad sentence",GT,'swap',['Write the essay','One bad sentence'],'write'),
("Not, study the chapter. Just, read the first page.","Read","one page",GT,'swap',['Study the chapter','Read page one'],'write'),
("Not, clean your room. Just, pick up one thing.","Pick up","one thing",GT,'swap',['Clean your room','Pick up one thing'],'idle'),
("After two minutes, you're allowed to stop. Really. No guilt.","You may","stop",GT,'list',['started','no guilt','that counts'],'idle'),
("Want to make it even easier? Prepare tonight. Leave the book open on your desk, at the right page.","Prepare","tonight",GT,'list',['open the book','clear the desk','phone away'],'idle'),
("But starting is usually the hardest part. Once you're moving, keeping going feels easier.","Starting is","the hard part",GT,'bars',['starting','minute 5','minute 10'],'write'),
("And if you stop after two minutes, you still win. You showed up, and tomorrow is easier.","You still","win",GT,'clock',['2:00'],'idle'),
("Pick one task right now. Save this, and follow for daily focus tips.","Start","right now",GT,'end',[],'wave')],
'recall':[
("Stop rereading your notes. It feels like studying, but it can fool you.","Stop","rereading",RED,'paper',['chapter 3','chapter 3 again','and again...'],'stress'),
("You read a page, and it looks familiar. So you think, I know this.","It looks","familiar",RED,'bars',['read once','read twice','read 3 times'],'idle'),
("Then the exam asks a question, and your mind goes blank.","Then the","exam",RED,'cards',['???','blank','I saw this','page 42?','um...'],'stress'),
("Recognizing something is not the same as remembering it.","Seeing is not","remembering",RED,'swap',['I recognize it','I can explain it'],'idle'),
("That's why you can read for hours, and still feel unprepared the night before.","Hours of","reading",RED,'clock',['3:00:00'],'stress'),
("Try the blank page method. Read one section, then close the book.","The blank","page method",GT,'list',['read a section','close the book'],'idle'),
("On an empty paper, write everything you remember. In your own words.","Write it","from memory",GT,'paper',['main idea','two examples','why it matters','what comes next'],'write'),
("It will feel hard. Good. That effort is what helps it stick.","Hard is","good",GT,'clock',['3:00'],'write'),
("No notes. No peeking. Even a messy, half finished page is useful, because it shows what you really know.","No","peeking",GT,'list',['no notes','no phone','messy is fine'],'write'),
("Now open the book, and mark what you missed. That's your real study list.","Check the","gaps",GT,'list',['got it','got it','missed: study this'],'idle'),
("Tomorrow, try again from a blank page, before you read anything.","Repeat","tomorrow",GT,'list',['day 1','day 2','day 4'],'write'),
("It takes less time than rereading the whole thing, and you know exactly where to work.","Study","smarter",GT,'bars',['reread all','test yourself','fix the gaps'],'idle'),
("Use it on your next chapter. Save this, and follow for daily focus tips.","Your next","chapter",GT,'end',[],'wave')]}
V.update({'reset':[
("2027 is almost here. Please don't try to change your whole life in one night.","2027 is coming","slow down",RED,'cards',['5 AM club','gym daily','50 books','new me','no phone'],'stress'),
("Wake at five. Read fifty books. Gym every day. Study four hours. It sounds exciting.","The 2027","rebrand",RED,'list',['wake at 5','50 books','gym every day'],'idle'),
("Then one bad day arrives, you miss everything, and you feel like you failed.","Then one","bad day",RED,'bars',['day 1','day 4','day 9'],'stress'),
("Try a soft reset instead. Choose just one habit.","Try a","soft reset",GT,'swap',['Change everything','Change one thing'],'idle'),
("Make it small. Ten minutes of study. Two pages of a book. One short walk.","Make it","small",GT,'list',['10 minutes','2 pages','1 short walk'],'idle'),
("Then attach it to something you already do. After breakfast, open the book.","Attach it","to a routine",GT,'swap',['Someday','After breakfast'],'write'),
("Set it up the night before, so your morning self has nothing to decide.","Prepare","the night before",GT,'paper',['book on desk','page marked','phone elsewhere'],'write'),
("And plan for the bad day now. If you miss one day, just return the next.","Missed a day?","come back",GT,'list',['day 1','missed: it happens','day 3: back'],'idle'),
("Don't measure a perfect streak. Measure how quickly you come back.","Count the","comebacks",GT,'clock',['10:00'],'idle'),
("What's your one habit for 2027? Write it in the comments, and follow for daily focus tips.","Your one","habit?",GT,'end',[],'wave')],
'inouts':[
("Study ins and outs for 2027. Save this before your next exam.","Study","ins and outs",GT,'cards',['IN','OUT','2027','exams','focus'],'wave'),
("Out. Studying with your phone next to you.","OUT","phone on desk",RED,'phone',[],'stress'),
("In. Phone in another room, for twenty five minutes.","IN","another room",GT,'clock',['25:00'],'write'),
("Out. Reading the same chapter again and again.","OUT","rereading",RED,'paper',['chapter 3','chapter 3','chapter 3'],'stress'),
("In. Closing the book, and writing what you remember.","IN","blank page",GT,'paper',['main idea','an example','one question'],'write'),
("Out. A to do list with twenty tasks.","OUT","20 tasks",RED,'bars',['to do','still to do','never done'],'stress'),
("In. Three tasks, with the most important one first.","IN","3 tasks",GT,'list',['1. exam topic','2. homework','3. review'],'idle'),
("Out. One huge session the night before.","OUT","all nighters",RED,'clock',['3:00 AM'],'stress'),
("In. Shorter sessions, spread over several days.","IN","spaced study",GT,'list',['Monday','Wednesday','Friday'],'write'),
("Out. Skipping sleep to study more.","OUT","no sleep",RED,'bars',['sleep','memory','focus'],'stress'),
("In. Sleeping well, because sleep helps your brain keep what you learned.","IN","real sleep",GT,'list',['same bedtime','screen away','rest'],'idle'),
("Out. Waiting until you feel motivated.","OUT","waiting",RED,'cards',['later','not in the mood','tomorrow'],'stress'),
("In. Starting for just two minutes, even when you don't feel like it.","IN","2 minutes",GT,'clock',['2:00'],'write'),
("Which one are you dropping in 2027? Comment below, and follow for daily focus tips.","What's your","OUT?",GT,'end',[],'wave')]})
exec(open('more.py').read())
name=sys.argv[1];L=V[name]
def outline(d,y,s,size,c,sw=8): d.text((540,y),s,font=font(size),fill=c,anchor='mm',stroke_width=sw,stroke_fill=DARK)
def box(d,x0,y0,x1,y1,c=SH,f=WHITE,r=35): d.rounded_rectangle([x0,y0,x1,y1],r,fill=f,outline=c,width=8)
def prop(d,kind,data,p,t,c):
    if kind=='phone':
        x=540+(math.sin(t*40)*10 if (t%1.4)<.35 else 0)
        box(d,x-170,490,x+170,1040,DARK,(60,56,66),55)
        for j,s in enumerate(['1 new message','3 likes','group chat (12)','reminder']):
            if t>.25+j*.6: box(d,x-140,560+j*105,x+140,645+j*105,RED,WHITE,20);d.text((x,602+j*105),s,font=font(30),fill=DARK,anchor='mm')
    elif kind=='cards':
        for j,(s,(x,y)) in enumerate(zip(data,[(290,560),(780,640),(330,780),(770,880),(520,1000)])):
            q=ease((t-.3*j)*5)
            if q>0: card(d,x,y+math.sin(t*3+j)*14,q,s,46)
    elif kind=='clock':
        cx,cy,r=540,765,260;d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=WHITE,outline=SH,width=10)
        d.arc([cx-r+25,cy-r+25,cx+r-25,cy+r-25],-90,-90+360*max(.02,1-p*.9),fill=c,width=36)
        d.text((cx,cy),data[0],font=font(120),fill=DARK,anchor='mm')
    elif kind=='bars':
        for j,s in enumerate(data):
            y=540+j*170;q=ease((p-j*.2)*3)
            d.text((170,y),s,font=font(46),fill=DARK,anchor='lm')
            box(d,170,y+40,910,y+100,SH,WHITE,28)
            if q>.03: d.rounded_rectangle([180,y+50,180+720*q*(.45+.25*j),y+90],18,fill=c)
    elif kind=='list':
        for j,s in enumerate(data):
            q=ease((p-.05-j*.27)*6)
            if q>0:
                y=580+j*180;x=540+(1-q)*900;bad=c==GT and data[0]=='pocket' and j<2
                k=RED if bad or s.startswith('missed') else GT
                box(d,x-390,y-70,x+390,y+70,k)
                d.text((x,y),s,font=font(48),fill=DARK,anchor='mm')
                if bad: d.line([(x-300,y),(x+300,y)],fill=RED,width=12)
    elif kind=='swap':
        box(d,160,540,920,700,RED);d.text((540,620),data[0],font=font(52),fill=DARK,anchor='mm')
        if p>.3: d.line([(220,620),(220+640*ease((p-.3)*5),620)],fill=RED,width=14)
        if p>.5:
            s=ease((p-.5)*5);d.polygon([(490,740),(590,740),(540,810)],fill=GT)
            box(d,540-380*s,850,540+380*s,1010,SH,GT)
            if s>.8: d.text((540,930),data[1],font=font(54),fill=WHITE,anchor='mm')
    elif kind=='paper':
        box(d,210,500,870,1060)
        for j in range(8): d.line([(260,590+j*60),(820,590+j*60)],fill=BG2,width=4)
        for j,s in enumerate(data):
            q=ease((p-.08-j*.2)*4)
            if q>0: d.text((270,625+j*110),s[:max(1,int(len(s)*q))],font=font(48),fill=DARK,anchor='lm')
    else:
        r=150+math.sin(t*5)*8;d.ellipse([540-r,660-r,540+r,660+r],outline=GT,width=22)
        d.line([(470,660),(525,720),(625,600)],fill=GT,width=30,joint='curve')
        box(d,200,880,880,1000,SH,GT,55);d.text((540,940),'Save this video',font=font(56),fill=WHITE,anchor='mm')
k=Kokoro('k.onnx','voices.bin');aud=[];info=[]
spd=float(sys.argv[2]) if len(sys.argv)>2 else .97
for row in L:
    a,sr=k.create(row[0],voice='am_michael',speed=spd,lang='en-us')
    d=math.ceil((len(a)/sr+.22)*FPS)/FPS
    w=row[0].split();chunks=[]
    for x in w:
        if chunks and len(chunks[-1])<3 and not chunks[-1][-1].endswith(('.','?','!',',')): chunks[-1].append(x)
        else: chunks.append([x])
    chunks=[' '.join(c) for c in chunks];tot=sum(len(c)+2 for c in chunks);acc=0;ct=[]
    for c in chunks: acc+=(len(c)+2)/tot*len(a)/sr;ct.append((acc,c))
    info.append((d,ct));aud.append(np.concatenate([a,np.zeros(round(d*sr)-len(a))]))
total=sum(x[0] for x in info)
assert total>50,total;print(name,total)
sf.write(name+'.wav',np.concatenate(aud),sr)
ff=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',str(FPS),'-i','-','-i',name+'.wav','-c:v','libx264','-preset','veryfast','-crf','23','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-af','loudnorm=I=-14:TP=-1.5','-ar','48000','-shortest','-movflags','+faststart',f'/mnt/user-data/outputs/{name}.mp4'],stdin=subprocess.PIPE)
T=0
for idx,((_,t1,t2,c,kind,data,pose),(dur,ct)) in enumerate(zip(L,info)):
    for i in range(round(dur*FPS)):
        t=i/FPS;T+=1/FPS;p=t/dur
        im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
        d.ellipse([-250,300,650,1200],fill=BG2);d.ellipse([650,100,1350,800],fill=BG2)
        pop=1+.12*(1-ease(t*5))
        d.text((540,235),t1,font=font(int(78*pop)),fill=DARK,anchor='mm')
        d.text((540,355),t2,font=font(int(100*pop)),fill=c,anchor='mm')
        prop(d,kind,data,p,t,c);man(d,T,pose)
        cap=next((s for e,s in ct if t<e),ct[-1][1])
        fs=68
        while font(fs).getlength(cap)>880: fs-=4
        outline(d,1545,cap,fs,(255,226,90))
        d.rectangle([0,0,W*T/total,12],fill=c)
        if idx==0:
            z=1+.08*(1-ease(t*2.5))
            if z>1.002:
                cw,ch=W/z,H/z;im=im.resize((W,H),Image.BILINEAR,box=((W-cw)/2,(H-ch)/2,(W+cw)/2,(H+ch)/2))
        ff.stdin.write(im.tobytes())
ff.stdin.close();ff.wait();print('done')
