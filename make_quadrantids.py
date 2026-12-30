# Trending sky event: the Quadrantids and the constellation they are named after.
# Sources: science.nasa.gov/solar-system/meteors-meteorites/quadrantids/
#          earthsky.org/astronomy-essentials/everything-you-need-to-know-quadrantid-meteor-shower/
#          starwalk.space/en/news/quadrantid-meteor-shower
src=open("make.py").read()
head,tail=src.split("scenes,a=voice()")
exec(head)
S=[("hook","Your sky lost a constellation.","Your sky lost a constellation."),
("promise","But its meteor shower still shows up, and it's days away.","But its meteor shower still shows up, and it's days away."),
("tool","It was called Quadrans Muralis, after a tool for measuring stars.","It was called Quadrans Muralis, after a tool for measuring stars."),
("drop","In nineteen twenty two, astronomers left it off the official list.","In 1922, astronomers left it off the official list."),
("name","The meteors kept the name: Quadrantids.","The meteors kept the name: Quadrantids."),
("when","Look before dawn on January fourth, north of the equator.","Look before dawn on January 4th, north of the equator."),
("how","Go somewhere dark. The moon is just a thin sliver.","Go somewhere dark. The moon is just a thin sliver."),
("catch","Don't sleep in. The best part lasts only hours.","Don't sleep in. The best part lasts only hours."),
("end","Still showing up, even though,","Still showing up, even though...")]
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
PTS=[(250,1180),(250,620),(400,650),(560,720),(700,830),(800,990),(840,1180),(550,1180)]
def sky(g,t):
    bg(g,"050a24","24266a");rnd=random.Random(4)
    for i in range(130):
        x,y=rnd.uniform(0,W),(rnd.uniform(0,1500)+t*14)%1500
        ell(g,x,y,3.5,3.5,"ffffff",.35+.35*math.sin(t*4+i),False)
def meteor(g,x,y,ang,L,a=1):
    for k in range(8):
        stroke(g,[(x-L*(k/8)*math.cos(ang),y-L*(k/8)*math.sin(ang)),(x-L*((k+1)/8)*math.cos(ang),y-L*((k+1)/8)*math.sin(ang))],"bfe6ff",16*(1-k/9),a*(1-k/8))
    ell(g,x,y,13,13,"ffffff",a,False)
def shower(g,t,cx=540,cy=800,n=14,speed=.9):
    rnd=random.Random(9)
    for i in range(n):
        an=rnd.uniform(0,2*math.pi);u=(t*speed+rnd.random())%1;r=120+900*u
        meteor(g,cx+r*math.cos(an),cy+r*math.sin(an),an,90+200*u,math.sin(math.pi*u))
def constel(g,t,a=1,grow=1):
    pts=PTS+[PTS[0]];n=grow*(len(pts)-1)
    for i in range(len(pts)-1):
        if i>=n: break
        u=min(1,n-i);(x0,y0),(x1,y1)=pts[i],pts[i+1]
        stroke(g,[(x0,y0),(x0+(x1-x0)*u,y0+(y1-y0)*u)],"6fe3ff",10,.8*a)
    for i,(x,y) in enumerate(PTS):
        r=24+8*math.sin(t*6+i);ell(g,x,y,r*2,r*2,"ffe14d",.18*a,False);ell(g,x,y,r,r,"ffe14d",a,False)
def draw(g,name,t,d):
    p=t/d;sky(g,t)
    if name=="hook":
        out=ease((p-.3)/.55)
        g.save();g.translate(540,900);z=1+.12*p;g.scale(z,z);g.translate(-540,-900)
        constel(g,t,1-.85*out);g.restore()
        meteor(g,-100+1400*((t*.9)%1),300+500*((t*.9)%1),.35,330)
        text(g,"A CONSTELLATION",540,330,108);text(g,"VANISHED?",540,480,160,"ffe14d")
    elif name=="promise":
        shower(g,t,540,820,26,1.1);constel(g,t,.15)
        text(g,"BUT ITS",540,700,130);text(g,"METEORS",540,870,180,"ffe14d");text(g,"STILL COME",540,1030,130)
    elif name=="tool":
        box(g,120,500,840,820,24,"8a5a44")
        for r in range(8):
            for c in range(6): box(g,135+c*140-(r%2)*60,520+r*98,125,82,8,"a66c50",1,False)
        g.save();g.translate(270,1220);s=.8+.2*ease(p*3);g.scale(s,s)
        g.move_to(0,0);g.line_to(0,-600);g.arc(0,0,600,-math.pi/2,0);g.close_path();fill(g,"d9a441",.95)
        for i in range(19):
            a=-math.pi/2+i*math.pi/36;stroke(g,[(540*math.cos(a),540*math.sin(a)),(590*math.cos(a),590*math.sin(a))],"1d1b2e",9)
        a=-math.pi/2+math.pi/2*(.5-.4*math.cos(t*2.2))
        stroke(g,[(0,0),(640*math.cos(a),640*math.sin(a))],"e0463e",24);ell(g,0,0,30,30,"1d1b2e");g.restore()
        text(g,"QUADRANS",540,290,140,"ffe14d");text(g,"MURALIS",540,430,140)
    elif name=="drop":
        box(g,170,520,740,840,30,"f6e7c1")
        text(g,"OFFICIAL LIST",540,630,70,"1d1b2e",False)
        for i,w in enumerate(("Boötes","Draco","Hercules","Quadrans Muralis","Ursa Major")):
            y=750+i*130
            if i==3:
                u=ease((p-.4)*3)
                text(g,w,540,y,68,"c0392b",False)
                if u>0: stroke(g,[(240,y-22),(240+600*u,y-22)],"e0463e",20)
            else: text(g,w,540,y+4*math.sin(t*5+i),74,"1d1b2e",False)
        text(g,"1922",540,370,240,"ffe14d")
    elif name=="name":
        shower(g,t,540,860,22,1)
        s=max(.05,ease(p*4));g.save();g.translate(540,860);g.scale(s,s);box(g,-500,-130,1000,250,90,"e0463e");text(g,"QUADRANTIDS",0,40,130);g.restore()
    elif name=="when":
        box(g,230,480,620,520,50,"fffaf0");box(g,230,480,620,140,50,"e0463e")
        text(g,"JANUARY",540,582,88);z=1+.06*math.sin(t*8);text(g,"4",540,920,300*z,"1d1b2e",False)
        ell(g,540,1800,800,560,"0b0d1f")
        u=ease(p*1.5);stroke(g,[(120,1340),(960,1340)],"ffb02e",12)
        text(g,"NORTH OF THE EQUATOR",540,1420,62,"6fe3ff");
        stroke(g,[(540,1300),(540,1300-220*u)],"6fe3ff",30);stroke(g,[(480,1350-220*u),(540,1280-220*u),(600,1350-220*u)],"6fe3ff",30)
        text(g,"BEFORE DAWN",540,340,125,"ffe14d")
        meteor(g,100+900*((t*.8)%1),120+200*((t*.8)%1),.22,240)
    elif name=="how":
        shower(g,t,620,620,9,.7)
        g.new_path();g.arc(300,620,130,-math.pi/2,math.pi/2);g.curve_to(470,720,470,520,300,490);g.close_path();fill(g,"fff3c4",1,False)
        ell(g,200,1650,700,420,"10251c");ell(g,930,1700,600,440,"0b1a14")
        person(g,540,1130,t,.75,shirt="c2556b",mood="shock" if p>.5 else "ok",arm="up")
        text(g,"GO DARK",540,330,180,"ffe14d")
    elif name=="catch":
        shower(g,t,540,860,12,1.3)
        g.save();g.translate(540,900);g.rotate(.06*math.sin(t*7))
        for s in (-1,1):
            g.move_to(-250,s*380);g.line_to(250,s*380);g.line_to(30,0);g.line_to(-30,0);g.close_path();fill(g,"eaf6ff",.9)
            box(g,-290,s*380-35,580,70,30,"d9a441")
        u=min(.95,p)
        g.move_to(-200*(1-u),-310*(1-u)-20);g.line_to(200*(1-u),-310*(1-u)-20);g.line_to(0,-10);g.close_path();fill(g,"ffcf4d",1,False)
        stroke(g,[(0,0),(0,330)],"ffcf4d",14)
        g.move_to(-220*u-20,345);g.line_to(220*u+20,345);g.line_to(0,345-260*u);g.close_path();fill(g,"ffcf4d",1,False);g.restore()
        text(g,"ONLY A FEW",540,290,130);text(g,"HOURS",540,440,170,"ffe14d")
    else:
        constel(g,t,1,ease(p*1.3))
        text(g,"STILL SHOWING",540,330,125);text(g,"UP",540,480,160,"ffe14d")
scenes,a=voice()
surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H)
print("seconds",len(a)/SR)
if sys.argv[1]=="stills":
    from PIL import Image
    sheet=Image.new("RGB",(360*9,640*3))
    for row,fr in enumerate((.15,.55,.92)):
        for k,sc in enumerate(scenes):
            frame(sc,int(sc[2]*fr),surf);surf.write_to_png("s.png");sheet.paste(Image.open("s.png").resize((360,640)),(k*360,row*640))
    sheet.save("sheet.jpg");frame(scenes[0],0,surf);surf.write_to_png("s.png");sys.exit()
exec("rng="+tail.split("rng=",1)[1].replace("Chocolate_Accident_Short.mp4","Quadrantids_Short.mp4"))
