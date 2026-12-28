# News explainer: the 1931 Dracula and Frankenstein films enter the US public domain on 1 Jan 2027.
# Sources: cspd.law.duke.edu/publicdomainday/2027 ; AP via abc7chicago.com/.../20157986 ; publicdomainreview.org/features/entering-the-public-domain/2027/
# Drawings are generic objects only (bat, bolt, reel, calendar); no film characters or likenesses.
src=open("make.py").read()
head,tail=src.split("scenes,a=voice()")
exec(head)
S=[("hook","You get Dracula Friday.","You get Dracula Friday."),
("both","The nineteen thirty one movie. And Frankenstein too.","The 1931 movie. And Frankenstein too."),
("remix","In America, anyone can copy it, share it, remix it.","In America, anyone can copy it, share it, remix it."),
("fee","No permission. No fee.","No permission. No fee."),
("why","Why? Copyright on these films lasts ninety five years,","Why? Copyright on these films lasts 95 years,"),
("up","and on January first, time is up.","and on January 1, time is up."),
("catch","The catch: only the old versions. Newer remakes stay locked.","The catch: only the old versions. Newer remakes stay locked."),
("end","So what will you make, when","So what will you make, when")]
def voice():
    k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin");scenes=[];audio=[]
    for name,say,cap in S:
        s,sr=k.create(say,voice="am_michael",speed=1.16 if name=="hook" else 1.1,lang="en-us")
        nz_=np.where(np.abs(s)>0.01)[0];s=s[nz_[0]:nz_[-1]+1]
        n=round((len(s)/SR+0.18)*FPS);a=np.zeros(int(n*SR/FPS));a[:len(s)]=s[:len(a)]
        scenes.append((name,cap,n,len(s)/SR));audio.append(a)
        print(name,round(len(s)/SR,2))
    return scenes,np.concatenate(audio)
def ease(u): u=max(0,min(1,u));return u*u*(3-2*u)
def rays(g,x,y,t,c="ffffff"):
    for i in range(14):
        a=i*math.pi/7+t*.5;g.move_to(x,y);g.line_to(x+1700*math.cos(a),y+1700*math.sin(a));g.line_to(x+1700*math.cos(a+.2),y+1700*math.sin(a+.2));g.close_path();fill(g,c,.08,False)
def bat(g,x,y,s,t):
    g.save();g.translate(x,y+22*math.sin(t*7));g.scale(s,s);f=math.sin(t*14)*60
    for d in (-1,1):
        g.move_to(d*30,-20);g.curve_to(d*140,-150-f,d*260,-120-f,d*340,-70-f)
        g.curve_to(d*280,-30-f/2,d*270,10,d*260,60-f/3);g.curve_to(d*210,0,d*170,20,d*150,70)
        g.curve_to(d*110,20,d*70,40,d*30,50);g.close_path();fill(g,"2a2140")
    ell(g,0,10,55,80,"2a2140")
    for d in (-1,1):
        g.move_to(d*12,-55);g.line_to(d*55,-125);g.line_to(d*58,-40);g.close_path();fill(g,"2a2140")
        ell(g,d*22,-18,13,15,"ffe14d",1,False)
    g.restore()
def bolt(g,x,y,s,c="ffe14d"):
    g.save();g.translate(x,y);g.scale(s,s);pts=[(40,-260),(-130,30),(-10,30),(-60,260),(140,-60),(20,-60),(110,-260)]
    g.move_to(*pts[0])
    for p in pts[1:]: g.line_to(*p)
    g.close_path();fill(g,c);g.restore()
def screen(g,x,y,w,h):
    box(g,x-w/2-30,y-h/2-30,w+60,h+60,30,"1d1b2e");box(g,x-w/2,y-h/2,w,h,14,"d9dbe8")
    for i in range(int((w+40)//90)):
        for yy in (y-h/2-23,y+h/2+7): box(g,x-w/2+i*90,yy,40,17,5,"d9dbe8",1,False)
def reel(g,x,y,r,a):
    ell(g,x,y,r,r,"c9ccd8")
    for i in range(5):
        q=a+i*2*math.pi/5;ell(g,x+r*.55*math.cos(q),y+r*.55*math.sin(q),r*.24,r*.24,"353a5c")
    ell(g,x,y,r*.13,r*.13,"1d1b2e")
def pill(g,s,y,c="e0463e",size=56,u=1):
    g.save();g.translate(540,y);g.scale(u,u);box(g,-430,-60,860,120,60,c);text(g,s,0,size*.36,size,"ffffff",False);g.restore()
def lock(g,x,y,s,open_=0):
    g.save();g.translate(x,y);g.scale(s,s)
    lift=open_*70
    stroke(g,[(-75,0-lift),(-75,-110-lift),(-40,-150-lift),(40,-150-lift),(75,-110-lift),(75,0 if not open_ else -70)],"c9ccd8",36)
    box(g,-125,-10,250,210,36,"d9a441");ell(g,0,75,28,28,"1d1b2e");box(g,-12,80,24,70,8,"1d1b2e")
    g.restore()
def cal(g,x,y,s,m,day,c="e0463e"):
    g.save();g.translate(x,y);g.scale(s,s);box(g,-220,-230,440,460,44,"fffaf0");box(g,-220,-230,440,130,44,c)
    text(g,m,0,-135,80,"ffffff",False);text(g,day,0,140,220,"1d1b2e",False);g.restore()
def draw(g,name,t,d):
    p=t/d
    if name=="hook":
        bg(g,"3a0d2e","b3243f");rays(g,540,880,t)
        screen(g,540,900,760,620)
        ell(g,540,830,210,210,"fff3c4");bat(g,540+40*math.sin(t*5),860,.95+.5*ease(p),t)
        text(g,"DRACULA",540,310,170,"ffffff");text(g,"FREE FRIDAY?",540,460,120,"ffe14d")
        pill(g,"1931 FILM, IN THE US",1360,"1d1b2e",62)
    elif name=="both":
        bg(g,"10245c","3f6fd0");rays(g,540,880,t)
        screen(g,540,700,700,360);bat(g,540,700,.75,t)
        u=ease((p-.5)*5)
        if u>0:
            screen(g,540,1190,700*u,360*u);bolt(g,540,1190,.62*u*(1+.08*math.sin(t*20)))
        text(g,"1931",540,330,220,"ffe14d")
        if u>0: text(g,"+ FRANKENSTEIN",540,460,90)
    elif name=="remix":
        bg(g,"134e5e","5aa57f");rays(g,540,880,t)
        k=min(2,int(p*3.2))
        if k==0:
            for i in range(3):
                x=330+i*150+10*math.sin(t*9+i);y=720+i*110
                screen(g,x,y,330,250);bat(g,x,y,.36,t)
        elif k==1:
            for i,(x,y) in enumerate(((230,640),(850,640),(230,1180),(850,1180))):
                stroke(g,[(540,900),(x,y)],"ffffff",14,.8);q=(t*2+i*.25)%1
                ell(g,540+(x-540)*q,900+(y-900)*q,26,26,"ffe14d");box(g,x-80,y-130,160,260,30,"1d1b2e");box(g,x-64,y-105,128,200,10,"8ecbff")
            bat(g,540,900,.55,t)
        else:
            screen(g,540,900,720,560);bat(g,540,900,1,t)
            cols=("ff5d5d","ffe14d","4da6ff")
            for i in range(9):
                a=t*3+i*2*math.pi/9;ell(g,540+330*math.cos(a),900+300*math.sin(a),40,40,cols[i%3])
            bolt(g,800,720,.5)
        text(g,("COPY","SHARE","REMIX")[k],540,330,190,"ffe14d");text(g,"IN THE US",540,450,80)
    elif name=="fee":
        bg(g,"6b3d0f","e09b3d");rays(g,540,880,t*2)
        lock(g,540,900,1.5,ease((p-.1)*4))
        text(g,"NO PERMISSION",540,330,110)
        if p>.5: pill(g,"NO FEE: $0",1250,"2fbf71",72,ease((p-.5)*6))
    elif name=="why":
        bg(g,"0b1233","243a7a")
        reel(g,250,720,170,t*4);reel(g,830,720,170,t*4)
        stroke(g,[(250,892),(830,892)],"c9ccd8",30)
        n=int(95*ease(p/.85))
        box(g,230,960,620,300,60,"fffaf0");text(g,str(n),540,1190,240,"1d1b2e",False)
        L=700*ease(p/.85);box(g,190,1310,700,60,30,"ffffff");box(g,190,1310,max(60,L),60,30,"e0463e")
        text(g,"COPYRIGHT",540,330,130,"ffffff");text(g,"95 YEARS",540,470,140,"ffe14d")
    elif name=="up":
        bg(g,"c01f3a","ff8a3d");rays(g,540,880,t*2)
        if p<.45: cal(g,540,900,1.25,"DEC","31","353a5c")
        else:
            cal(g,540,900,1.25+.25*(1-ease((p-.45)*5)),"JAN","1")
            rnd=random.Random(7)
            for i in range(60):
                x=rnd.uniform(40,1040);y=(rnd.uniform(-300,1500)+t*600*rnd.uniform(.6,1.4))%1500
                box(g,x,y,22,34,5,("ffe14d","ffffff","4da6ff","7ee081")[i%4],1,False)
        text(g,"TIME IS UP",540,330,150,"ffffff");text(g,"2027",540,470,130,"ffe14d")
    elif name=="catch":
        bg(g,"2b1b4d","6a4a9c")
        u=ease((p-.45)*4)
        screen(g,540,700,640,330);bat(g,400,700,.55,t);lock(g,720,720,.65,1)
        pill(g,"1931 VERSION: OPEN",950,"2fbf71",54)
        screen(g,540,1190,640,240);bolt(g,380,1190,.4,"9aa0b8")
        lock(g,700,1175,.62+.12*(1-u),0)
        pill(g,"NEW REMAKES: LOCKED",1400,"e0463e",54,max(.01,u))
        text(g,"THE CATCH",540,350,150,"ffe14d")
    else:
        bg(g,"3a0d2e","b3243f");rays(g,540,880,t)
        screen(g,540,900,760,620)
        ell(g,540,830,210,210,"fff3c4");bat(g,540,860,1.45-.5*ease(p),t)
        text(g,"WHAT WILL",540,310,140,"ffffff");text(g,"YOU MAKE?",540,460,140,"ffe14d")
        for i,(x,y) in enumerate(((180,1180),(900,1180),(180,620),(900,620))):
            text(g,"?",x,y+20*math.sin(t*9+i),150,"ffe14d")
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
exec("rng="+tail.split("rng=",1)[1].replace("Chocolate_Accident_Short.mp4","Public_Domain_2027_Short.mp4"))
