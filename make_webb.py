# Science explainer: James Webb telescope, launched 25 Dec 2021. Helpers from make.py.
src=open("make.py").read()
head,tail=src.split("scenes,a=voice()")
exec(head)
# name, text for the voice, caption
S=[("hook","This telescope left Earth folded.","This telescope left Earth folded."),
("date","It is NASA's Webb telescope, and it launched on Christmas Day, 2021.","It is NASA's Webb telescope, and it launched on Christmas Day 2021."),
("big","It was too big to fly open. So engineers tucked it inside the rocket.","It was too big to fly open. So engineers tucked it inside the rocket."),
("shield","In space it unfolded. First, a sunshield about the size of a tennis court.","In space it unfolded. First, a sunshield about the size of a tennis court."),
("mirror","Then the mirror. Eighteen golden pieces, six and a half metres across.","Then the mirror. 18 golden pieces, 6.5 metres across."),
("gold","All that gold weighs about as much as a golf ball.","All that gold weighs about as much as a golf ball."),
("far","Today it works one and a half million kilometres away. That's about four times farther than the Moon.","Today it works 1.5 million km away. That's about 4 times farther than the Moon."),
("cold","Behind the shield, it is minus two hundred and thirty three degrees Celsius.","Behind the shield, it is minus 233 degrees Celsius."),
("see","That cold helps it catch faint infrared light from some of the earliest galaxies.","That cold helps it catch faint infrared light from some of the earliest galaxies."),
("end","Not bad for something that left home folded.","Not bad for something that left home folded.")]
def voice():
    k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin");scenes=[];audio=[]
    for name,say,cap in S:
        s,sr=k.create(say,voice="am_michael",speed=1.08,lang="en-us")
        nz=np.where(np.abs(s)>0.01)[0];s=s[nz[0]:nz[-1]+1]
        n=round((len(s)/SR+0.3)*FPS);a=np.zeros(int(n*SR/FPS));a[:len(s)]=s[:len(a)]
        scenes.append((name,cap,n,len(s)/SR));audio.append(a)
    return scenes,np.concatenate(audio)
def ease(u): u=max(0,min(1,u));return u*u*(3-2*u)
def stars(g,t,drift=0):
    r=random.Random(5)
    for i in range(110): ell(g,r.uniform(0,1080),(r.uniform(0,1900)+drift*t)%1900,3,3,"ffffff",.3+.5*abs(math.sin(t*2+i)),False)
def poly(g,pts,c,a=1):
    g.move_to(*pts[0])
    for p in pts[1:]: g.line_to(*p)
    g.close_path();fill(g,c,a)
def hexa(g,x,y,r,c="f2c14e"):
    poly(g,[(x+r*math.cos(i*math.pi/3),y+r*math.sin(i*math.pi/3)) for i in range(6)],c)
    stroke(g,[(x-r*.45,y-r*.35),(x-r*.05,y-r*.55)],"fff1b8",r*.12,.9)
# 18 segments: hex rings 1 and 2 around an empty centre
CELLS=[(q,r) for q in range(-2,3) for r in range(-2,3) if max(abs(q),abs(r),abs(q+r))<=2 and (q,r)!=(0,0)]
def mirror(g,cx,cy,R,open_=1,show=18):
    # side groups of three fold back when open_ < 1
    for k,(q,r) in enumerate(sorted(CELLS,key=lambda c:(abs(c[0])+abs(c[1])+abs(sum(c)),c))):
        if k>=show: break
        x=1.5*R*q;y=R*math.sqrt(3)*(r+q/2)
        wing=abs(q)==2;sx=.25+.75*open_ if wing else 1
        if wing: x=math.copysign(1.5*R+ (1.5*R)*open_,q)
        g.save();g.translate(cx+x,cy+y);g.scale(sx,1);hexa(g,0,0,R*.95);g.restore()
def shield(g,cx,cy,w,open_=1):
    cs=("7d6bb5","9a85cc","b7a2e0","d3c1ee","ecdcfb")
    for i,c in enumerate(cs):
        ww=w*(.16+.84*open_);h=w*.2*(.3+.7*open_);y=cy+(4-i)*26*(.25+.75*open_)
        poly(g,[(cx-ww/2,y),(cx-ww*.18,y-h/2),(cx+ww*.18,y-h/2),(cx+ww/2,y),(cx+ww*.18,y+h/2),(cx-ww*.18,y+h/2)],c)
def scope(g,cx,cy,s,sh=1,mi=1):
    g.save();g.translate(cx,cy);g.scale(s,s)
    shield(g,0,220,860,sh)
    box(g,-30,60,60,180,10,"6b708f")
    if mi>0:
        for dx in (-210,210): stroke(g,[(dx*mi,40),(0,-430)],"9aa0b8",10)
        mirror(g,0,-120,70,mi);ell(g,0,-430,36,26,"f2c14e")
    g.restore()
def rocket(g,x,y,t,s=1,window=False):
    g.save();g.translate(x,y);g.scale(s,s)
    for i,c in enumerate(("ff7a2e","ffd23f")):
        L=260-i*110+40*math.sin(t*30+i);poly(g,[(-70+i*30,330),(70-i*30,330),(0,330+L)],c)
    for d in (-1,1): box(g,d*135-42,-40,84,380,40,"d9dbe6")
    box(g,-95,-250,190,580,20,"f4f4fa")
    g.move_to(-112,-250);g.curve_to(-112,-440,-40,-520,0,-540);g.curve_to(40,-520,112,-440,112,-250);g.close_path();fill(g,"e8e9f2")
    if window:
        ell(g,0,-320,82,150,"131a45");g.save();g.translate(0,-300);g.scale(.19,.19);shield(g,0,220,860,.1);mirror(g,0,-200,120,0);g.restore()
    g.restore()
def arrow(g,x0,x1,y,c="ffe14d"):
    stroke(g,[(x0,y),(x1,y)],c,12);stroke(g,[(x1-30,y-24),(x1,y),(x1-30,y+24)],c,12)
    stroke(g,[(x0+30,y-24),(x0,y),(x0+30,y+24)],c,12)
def thermo(g,x,y,level):
    box(g,x-42,y-420,84,470,42,"f4f4fa");ell(g,x,y+70,82,82,"6ec6ff")
    h=40+360*level;box(g,x-18,y+30-h,36,h+10,16,"6ec6ff",line=False)
def galaxy(g,x,y,r,a,c):
    g.save();g.translate(x,y);g.rotate(a)
    ell(g,0,0,r,r*.45,c,.22,False)
    for arm in (0,math.pi):
        for i in range(22):
            u=i/22;th=arm+u*4.2;ell(g,u*r*math.cos(th),u*r*.5*math.sin(th),r*.09*(1-u*.6),r*.09*(1-u*.6),c,1-u*.5,False)
    ell(g,0,0,r*.16,r*.12,"ffffff",1,False);g.restore()
def draw(g,name,t,d):
    p=t/d
    bg(g,"070b22","131a45","0c1030")
    stars(g,t,260 if name in ("date","big") else 12)
    if name=="hook":
        u=ease((p-.25)*1.5);scope(g,540,1040,.95+.03*math.sin(t*3),sh=.05+.55*u,mi=.02+.55*u)
        text(g,"IT LAUNCHED",540,330,124,"ffffff");text(g,"FOLDED UP?!",540,480,144,"ffe14d")
    elif name=="date":
        rocket(g,540+4*math.sin(t*40),1300-300*ease(p),t,.95)
        text(g,"25 DEC 2021",540,300,128,"ffe14d");text(g,"JAMES WEBB TELESCOPE",540,410,68,"ffffff")
    elif name=="big":
        rocket(g,540,1030+10*math.sin(t*5),t,1.05,window=True)
        text(g,"TOO BIG!",540,280,150,"ffe14d")
    elif name=="shield":
        u=ease((p-.12)*1.5);shield(g,540,850,960,u)
        box(g,510,690,60,120,10,"6b708f")
        g.save();g.translate(540,640);g.scale(.5,.5);mirror(g,0,0,70,0);g.restore()
        text(g,"SUNSHIELD",540,300,130,"d3c1ee")
        if p>.45:
            arrow(g,80,1000,1090);text(g,"ABOUT A TENNIS COURT",540,1200,66,"ffffff")
            box(g,300,1240,480,200,10,"3f9a5a");stroke(g,[(540,1240),(540,1440)],"ffffff",8);box(g,380,1275,320,130,2,"ffffff",0,False)
            g.rectangle(380,1275,320,130);g.set_source_rgba(1,1,1,1);g.set_line_width(6);g.stroke()
    elif name=="mirror":
        show=int(min(18,1+p*30));mirror(g,540,850,105,ease((p-.62)*3.5),show)
        text(g,f"{show} PIECES",540,300,140,"ffe14d")
        if p>.55: arrow(g,70,1010,1340);text(g,"6.5 METRES",540,1440,80,"ffffff")
    elif name=="gold":
        mirror(g,540,720,66)
        text(g,"HOW MUCH GOLD?",540,300,92,"ffffff")
        if p>.35:
            x=540;y=1220;s=ease((p-.35)*4)
            ell(g,x,y,150*s,150*s,"f4f4fa")
            for i in range(-4,5):
                for j in range(-4,5):
                    dx=i*34+(j%2)*17;dy=j*31
                    if dx*dx+dy*dy<122**2: ell(g,x+dx*s,y+dy*s,10*s,10*s,"cfd2e0",1,False)
            text(g,"ABOUT 48 g",540,1460,76,"ffe14d")
    elif name=="far":
        ell(g,150,900,115,115,"3f8fe0");ell(g,115,870,48,34,"5ab86a",1,False);ell(g,185,940,40,30,"5ab86a",1,False)
        ell(g,340,900,34,34,"c9ccd8")
        stroke(g,[(280,900),(850,900)],"ffffff",4,.35)
        u=ease(p*1.25);x=200+730*u;scope(g,x,900,.22)
        text(g,"EARTH",150,1090,48);text(g,"MOON",340,1010,40)
        text(g,"1.5 MILLION KM",540,330,110,"ffe14d")
        if p>.55: text(g,"ABOUT 4x THE MOON",540,1330,72,"ffffff")
        text(g,"NOT TO SCALE",540,1420,36,"9aa4d0")
    elif name=="cold":
        scope(g,400,850,.66);thermo(g,900,1050,1-.85*ease(p*1.4))
        text(g,"-233 °C",540,330,170,"6ec6ff");text(g,"COLD SIDE",540,430,60,"ffffff")
        text(g,"SUN SIDE: HOT",540,1400,58,"ffb02e")
    elif name=="see":
        for i,(x,y,r,c) in enumerate(((330,620,170,"ff6b57"),(790,760,120,"ff9d5c"),(560,520,70,"ff5d8f"))):
            galaxy(g,x,y,r*(.8+.3*ease(p)),t*.4+i*2,c)
        for k in range(3):
            stroke(g,[(330+u*3.2+70*k-70,720+u*4.2+22*math.sin(u/14-t*9+k)) for u in range(0,110,3)],"ff6b57",12,.8)
        scope(g,740,1200,.42)
        text(g,"INFRARED",540,300,140,"ff8a70");text(g,"EARLY GALAXIES",540,1420,70,"ffffff")
    else:
        u=1-ease((p-.45)*1.9);scope(g,540,1040,.95,sh=1-.95*u if p>.45 else 1,mi=1-.98*u if p>.45 else 1)
        text(g,"LAUNCHED",540,330,124,"ffffff");text(g,"DEC 25, 2021",540,480,120,"ffe14d")
scenes,a=voice()
surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H)
print("seconds",len(a)/SR)
if sys.argv[1]=="stills":
    from PIL import Image
    sheet=Image.new("RGB",(360*5,640*2))
    for k,sc in enumerate(scenes):
        frame(sc,0 if k==0 and len(sys.argv)>2 else int(sc[2]*.8),surf);surf.write_to_png("s.png");sheet.paste(Image.open("s.png").resize((360,640)),((k%5)*360,(k//5)*640))
    sheet.save("sheet.jpg");sys.exit()
exec("rng="+tail.split("rng=",1)[1].replace("Chocolate_Accident_Short.mp4","Webb_Folded_2021_Short.mp4"))
