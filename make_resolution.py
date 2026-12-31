# Why New Year's resolutions are ancient: Babylon's promises, January 1 and Janus.
# Sources: history.com/articles/the-history-of-new-years-resolutions
#          theconversation.com/where-did-the-new-years-resolution-come-from-well-weve-been-making-them-for-4-000-years-196661
#          almanac.com/history-of-new-years-resolutions
src=open("make.py").read()
head,tail=src.split("scenes,a=voice()")
exec(head)
S=[("hook","Your resolution is ancient.","Your resolution is ancient."),
("gym","And it didn't start with the gym.","And it didn't start with the gym."),
("babylon","About four thousand years ago, Babylon marked New Year in spring, as crops were planted.","About 4,000 years ago, Babylon marked New Year in spring, as crops were planted."),
("promise","People promised to pay their debts, and return what they borrowed.","People promised to pay their debts and return what they borrowed."),
("caesar","In forty six B C, Julius Caesar's new calendar started the year on January first.","In 46 BC, Julius Caesar's new calendar started the year on January 1."),
("janus","January is linked to Janus, a god with two faces. One looks back, one looks ahead.","January is linked to Janus, a god with two faces. One looks back, one looks ahead."),
("roman","Romans made him promises for the year to come.","Romans made him promises for the year to come."),
("end","So tonight, when you make one,","So tonight, when you make one...")]
def voice():
    k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin");scenes=[];audio=[]
    for name,say,cap in S:
        s,sr=k.create(say,voice="am_michael",speed=1.14,lang="en-us")
        nz_=np.where(np.abs(s)>0.01)[0];s=s[nz_[0]:nz_[-1]+1]
        n=round((len(s)/SR+0.18)*FPS);a=np.zeros(int(n*SR/FPS));a[:len(s)]=s[:len(a)]
        scenes.append((name,cap,n,len(s)/SR));audio.append(a)
        print(name,round(len(s)/SR,2))
    return scenes,np.concatenate(audio)
def ease(u): u=max(0,min(1,u));return u*u*(3-2*u)
def night(g,t):
    bg(g,"0b1038","3b2a6e");rnd=random.Random(4)
    for i in range(90):
        ell(g,rnd.uniform(0,W),(rnd.uniform(0,1500)+t*25)%1500,4,4,"ffffff",.35+.35*math.sin(t*5+i),False)
def burst(g,x,y,t,off,c):
    u=(t*.8+off)%1
    for i in range(16):
        a=i*math.pi/8;r=40+300*ease(u)
        stroke(g,[(x+r*.6*math.cos(a),y+r*.6*math.sin(a)+90*u*u),(x+r*math.cos(a),y+r*math.sin(a)+90*u*u)],c,13,1-u)
def tablet(g,x,y,t,s=1):
    g.save();g.translate(x,y);g.rotate(.05*math.sin(t*4));g.scale(s,s)
    box(g,-300,-380,600,760,110,"c98d55");box(g,-260,-340,520,680,80,"dba468")
    rnd=random.Random(8)
    for r in range(8):
        for c in range(7):
            x0,y0=-215+c*68,-270+r*80
            stroke(g,[(x0,y0),(x0+rnd.choice((24,34,42)),y0+rnd.choice((0,18,-14)))],"7a4a28",13)
            stroke(g,[(x0,y0-12),(x0,y0+rnd.choice((14,26)))],"7a4a28",11)
    g.restore()
def coin(g,x,y,r):
    ell(g,x,y,r,r,"ffd23f");ell(g,x,y,r*.6,r*.6,"f2b82e")
def hoe(g,x,y,ang=0):
    g.save();g.translate(x,y);g.rotate(ang)
    box(g,-200,-16,400,32,14,"8a5a34");box(g,170,-20,50,150,12,"9aa0b8");g.restore()
def janus(g,x,y,t,s=1):
    g.save();g.translate(x,y);g.scale(s,s)
    box(g,-190,260,380,420,30,"b9bccb");box(g,-250,660,500,80,20,"9aa0b8")
    for d in (-1,1):
        g.save();g.scale(d,1)
        g.move_to(0,-250);g.curve_to(170,-260,265,-190,260,-75);g.line_to(250,-35);g.line_to(355,70)
        g.line_to(265,90);g.line_to(285,120);g.line_to(258,140);g.line_to(278,168)
        g.curve_to(270,250,170,285,90,265);g.line_to(0,265);g.close_path();fill(g,"d8dae6")
        ell(g,185,-35,34,24,"ffffff");ell(g,202+4*math.sin(t*3),-35,13,15,"1d1b2e",line=False)
        stroke(g,[(140,-85),(245,-80)],"1d1b2e",14);stroke(g,[(205,142),(262,140)],"1d1b2e",13)
        for i in range(5): ell(g,50+i*46,235+20*math.sin(i*1.7),38,46,"9aa0b8")
        ell(g,70,20,40,55,"d8dae6")
        g.restore()
    box(g,-12,-250,24,500,10,"b9bccb",1,False)
    for i in range(9): ell(g,-240+i*60,-230-55*math.sin(i/8*math.pi),50,50,"9aa0b8")
    g.restore()
def draw(g,name,t,d):
    p=t/d
    if name=="hook":
        night(g,t);burst(g,170,720,t,.35,"ff7ac8");burst(g,920,640,t,.75,"6fe3ff")
        tablet(g,540,1010+20*math.sin(t*5),t,.9+.12*ease(p))
        text(g,"A 4,000-YEAR-OLD",540,320,100);text(g,"HABIT?",540,500,200,"ffe14d")
    elif name=="gym":
        bg(g,"2b6f9e","7cc6b5","2d5f5d")
        y=900+25*math.sin(t*7)
        box(g,260,y-35,560,70,30,"c9ccd8")
        for x in (210,800):
            box(g,x-40,y-190,110,380,40,"353a5c");box(g,x-95 if x<500 else x+60,y-130,65,260,30,"50567c")
        u=ease((p-.3)*3)
        if u>0:
            stroke(g,[(230,600),(230+620*u,600+620*u)],"e0463e",60);stroke(g,[(850,600),(850-620*u,600+620*u)],"e0463e",60)
        text(g,"NOT THE",540,330,130);text(g,"GYM",540,500,200,"ffe14d")
    elif name=="babylon":
        bg(g,"6fc3ff","ffe2a8")
        ell(g,880,560,110+8*math.sin(t*5),110+8*math.sin(t*5),"ffd23f")
        for i,(w,h) in enumerate(((760,150),(580,140),(400,130),(230,120))):
            y=1180-sum((150,140,130,120)[:i+1])
            box(g,540-w/2,y,w,h,10,"d19a5e")
        g.move_to(480,1180);g.line_to(520,640);g.line_to(560,640);g.line_to(600,1180);g.close_path();fill(g,"b57b45")
        box(g,-20,1180,1120,760,4,"8a5a34")
        for r in range(3):
            for i in range(9):
                gr=ease(p*1.8-r*.15-i*.03);x=70+i*118+r*30;y=1260+r*85
                stroke(g,[(x,y),(x,y-90*gr)],"2f8f46",13)
                ell(g,x-22,y-75*gr,28*gr,13*gr,"4fc46a");ell(g,x+22,y-90*gr,28*gr,13*gr,"4fc46a")
        text(g,"BABYLON",540,290,150);text(g,"4,000 YEARS AGO",540,420,88,"ffe14d")
    elif name=="promise":
        bg(g,"c2556b","ffb06b","8a4d3e")
        mv=ease((p-.45)*2.5)
        person(g,270,1090,t,.85,shirt="3f7cd6",mood="idea",arm="hold")
        g.save();g.translate(1080,0);g.scale(-1,1);person(g,270,1090,t+1,.85,shirt="4fa36b",mood="ok",arm="hold");g.restore()
        if p<.5:
            u=ease(p*2.6);coin(g,460+170*u,1190-200*math.sin(math.pi*u),55)
            for i in range(3): coin(g,800,1210-i*26,45)
            text(g,"PAY YOUR",540,330,130);text(g,"DEBTS",540,500,190,"ffe14d")
        else:
            hoe(g,430+230*mv,1190-160*math.sin(math.pi*mv),.1*math.sin(t*6))
            text(g,"GIVE IT",540,330,150);text(g,"BACK",540,500,190,"ffe14d")
    elif name=="caesar":
        bg(g,"5a2a6e","c2416b","4a2450")
        box(g,190,620,700,720,50,"fffaf0");box(g,190,620,700,180,50,"e0463e")
        for x in (320,760): box(g,x-20,575,40,110,18,"c9ccd8")
        u=ease((p-.35)*3)
        if u<.5:
            g.save();g.translate(540,1070);g.scale(1,1-2*u);text(g,"MARCH",0,40,150,"1d1b2e",False);g.restore()
        else:
            text(g,"JANUARY",540,752,100);g.save();g.translate(540,1070);g.scale(1,2*u-1);z=1+.05*math.sin(t*8);text(g,"1",0,150,430*z,"1d1b2e",False);g.restore()
        text(g,"46 BC",540,420,210,"ffe14d")
    elif name=="janus":
        bg(g,"24356b","4d6fb3","3a3f63")
        janus(g,540,820+12*math.sin(t*3),t,1+.1*ease(p))
        text(g,"JANUS",540,380,200,"ffe14d")
        for i,(w,x) in enumerate((("LOOKS BACK",270),("LOOKS AHEAD",800))):
            if p>(.55,.77)[i]: box(g,x-235,1150,470,110,50,"e0463e");text(g,w,x,1228,58)
    elif name=="roman":
        bg(g,"1f7a8c","e8c39e","9c6b4a")
        janus(g,740,820,t,.7)
        person(g,290,1100,t,.95,shirt="fffaf0",mood="idea",arm="up")
        for i in range(3):
            u=(t*.7+i/3)%1;x=390+260*u;y=640-170*math.sin(math.pi*u)
            box(g,x-55,y-40,110,80,18,"fff3c4");stroke(g,[(x-28,y),(x-6,y+18),(x+32,y-18)],"2f8f46",14)
        text(g,"ROMAN",540,300,150);text(g,"PROMISES",540,450,150,"ffe14d")
    else:
        night(g,t);burst(g,230,700,t,.1,"ffe14d");burst(g,850,620,t,.55,"ff7ac8");burst(g,540,560,t,.8,"6fe3ff")
        tablet(g,540,1090,t,.65+.25*ease(p))
        text(g,"YOUR TURN",540,330,160,"ffe14d")
scenes,a=voice()
surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H)
print("seconds",len(a)/SR)
if sys.argv[1]=="stills":
    from PIL import Image
    sheet=Image.new("RGB",(360*8,640*3))
    for row,fr in enumerate((.15,.55,.92)):
        for k,sc in enumerate(scenes):
            frame(sc,int(sc[2]*fr),surf);surf.write_to_png("s.png");sheet.paste(Image.open("s.png").resize((360,640)),(k*360,row*640))
    sheet.save("sheet.jpg");frame(scenes[0],0,surf);surf.write_to_png("s.png");sys.exit()
exec("rng="+tail.split("rng=",1)[1].replace("Chocolate_Accident_Short.mp4","Resolutions_Short.mp4"))
