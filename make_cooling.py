# News explainer: how the space station sheds heat, after a cooling loop failed on 21 Dec 2026. Helpers from make.py, globe from make_newyear.py.
# Sources (as of 28 Dec 2026): nasa.gov/news-release/nasa-to-cover-us-spacewalks-to-fix-thermal-issue-replace-pump-module,
# nasa.gov/blogs/spacestation/2026/12/27, nasawatch.com/2026/12/27, cbsnews.com (christmas-eve-spacewalk),
# nasa.gov 473486main_iss_atcs_overview.pdf (water inside, ammonia outside, radiators).
import json,cv2
src=open("make.py").read()
head,tail=src.split("scenes,a=voice()")
exec(head)
ny_=open("make_newyear.py").read()
exec(ny_[ny_.index("# equirectangular"):ny_.index("IDL=")])
S=[("hook","You'd overheat up there.","You'd overheat up there."),
("air","Outside, no air carries heat away.","Outside, no air carries heat away."),
("ask","So how does a space station stay cool?","So how does a space station stay cool?"),
("broke","On December 21, one of its two cooling loops shut down.","On December 21, one of its 2 cooling loops shut down."),
("walk","Astronauts have spacewalked twice to put in a new pump.","Astronauts have spacewalked twice to put in a new pump."),
("next","One more walk should hook it up.","One more walk should hook it up."),
("water","The trick? Water grabs the heat inside.","The trick? Water grabs the heat inside."),
("amm","Ammonia carries it outside.","Ammonia carries it outside."),
("rad","Then giant panels beam it into space, as invisible light.","Then giant panels beam it into space, as invisible light."),
("end","Lose that, and","Lose that, and...")]
def voice():
    k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin");scenes=[];audio=[]
    for name,say,cap in S:
        s,sr=k.create(say,voice="am_michael",speed=1.16,lang="en-us")
        nz_=np.where(np.abs(s)>0.01)[0];s=s[nz_[0]:nz_[-1]+1]
        n=round((len(s)/SR+0.13)*FPS);a=np.zeros(int(n*SR/FPS));a[:len(s)]=s[:len(a)]
        scenes.append((name,cap,n,len(s)/SR));audio.append(a)
        print(name,round(len(s)/SR,2))
    return scenes,np.concatenate(audio)
def ease(u): u=max(0,min(1,u));return u*u*(3-2*u)
def stars(g,t):
    r=random.Random(7)
    for i in range(110): ell(g,r.uniform(0,W),r.uniform(0,H),3+2*math.sin(t*3+i),3+2*math.sin(t*3+i),"ffffff",.7,False)
def pill(g,s,y,size=44,c="000000"):
    box(g,110,y-54,860,80,40,c,.6,False);text(g,s,540,y+2,size,"ffffff",False)
def space(g,t,ey=2250):
    bg(g,"050818","101c46");stars(g,t)
    g.save();g.translate(540,ey);g.scale(2.3,2.3);g.translate(-540,-900);earth(g,30,-100+t*14,1.0);g.restore()
def station(g,x,y,s,t,hot=0,rad=0):
    g.save();g.translate(x,y+10*math.sin(t*2));g.scale(s,s);g.rotate(.03*math.sin(t*1.3))
    box(g,-500,-22,1000,44,10,"c9ccd8")
    for sx in (-490,-370,270,390):
        for sy in (-330,50):
            box(g,sx,sy,100,280,8,"d9a441")
            for j in range(1,6): stroke(g,[(sx,sy+j*46),(sx+100,sy+j*46)],"7a5a1e",6)
    for sx in (-200,105):
        box(g,sx,40,95,250,8,"ff8a5c" if rad else "f4f6fb")
        for j in range(1,5): stroke(g,[(sx,40+j*50),(sx+95,40+j*50)],"9aa0b8",6)
    for yy,h in ((-260,140),(-125,150),(20,120)):
        box(g,-75,yy,150,h,45,"e8e8f0")
        for k in (-28,28): ell(g,k,yy+h/2,17,17,"ff5d2e" if hot else "4da6ff")
    box(g,-190,-95,380,95,45,"dfe2ee")
    g.restore()
def heat(g,x,y,t,rx=260,ry=200,c="ff5d2e",out=True):
    for i in range(10):
        a=i*math.pi/5+.3;p=(t*.9+i*.13)%1;r=p if out else .4*math.sin(t*4+i)+.3
        pts=[]
        for j in range(9):
            d=r*170+j*13;wob=18*math.sin(j*1.4-t*10)
            pts.append((x+(rx+d)*math.cos(a)-wob*math.sin(a),y+(ry+d)*math.sin(a)+wob*math.cos(a)))
        stroke(g,pts,c,20,1-p*.8)
def thermo(g,x,y,u,t):
    box(g,x-45,y-380,90,420,45,"ffffff");ell(g,x,y+60,85,85,"ff3b3b")
    box(g,x-24,y+20-360*u,48,360*u+20,20,"ff3b3b",1,False)
def astro(g,x,y,s,t):
    g.save();g.translate(x,y+18*math.sin(t*3));g.scale(s,s);g.rotate(.12*math.sin(t*2))
    box(g,-140,-90,90,240,40,"b8bccd")
    for d in (-60,60): box(g,d-42,170,84,200,40,"f4f6fb")
    box(g,-110,-70,220,270,60,"f4f6fb");box(g,-55,10,110,80,14,"6b708f")
    for d in (-1,1): stroke(g,[(d*90,0),(d*190,90+40*d*math.sin(t*5))],"1d1b2e",74);stroke(g,[(d*90,0),(d*190,90+40*d*math.sin(t*5))],"f4f6fb",60)
    ell(g,0,-170,120,120,"f4f6fb");ell(g,0,-165,88,78,"2c3a6b");ell(g,-32,-190,22,16,"ffffff",.7,False)
    g.restore()
def pump(g,x,y,s,ok,t,c=None):
    g.save();g.translate(x,y);g.scale(s,s)
    box(g,-150,-110,300,220,30,"9aa0b8");ell(g,0,0,72,72,c or ("4fd07a" if ok else "ff3b3b"))
    a=t*7 if ok else .4
    for i in range(4): stroke(g,[(0,0),(58*math.cos(a+i*math.pi/2),58*math.sin(a+i*math.pi/2))],"ffffff",16)
    g.restore()
def cross(g,x,y,r):
    for a in (1,-1): stroke(g,[(x-r,y-r*a),(x+r,y+r*a)],"1d1b2e",54);stroke(g,[(x-r,y-r*a),(x+r,y+r*a)],"ff3b3b",36)
def loop(g,x,y,w,h,c,t,spd=1.0,label=""):
    pts=[(x,y),(x+w,y),(x+w,y+h),(x,y+h),(x,y)]
    stroke(g,pts,"1d1b2e",74);stroke(g,pts,c,54)
    L=2*(w+h)
    for i in range(12):
        d=(t*spd*420+i*L/12)%L
        if d<w: px,py=x+d,y
        elif d<w+h: px,py=x+w,y+d-w
        elif d<2*w+h: px,py=x+w-(d-w-h),y+h
        else: px,py=x,y+h-(d-2*w-h)
        ell(g,px,py,19,19,"ffd23f")
def drop(g,x,y,s,c):
    g.save();g.translate(x,y);g.scale(s,s);g.move_to(0,-150);g.curve_to(130,10,120,120,0,120);g.curve_to(-120,120,-130,10,0,-150);g.close_path();fill(g,c)
    ell(g,-35,40,18,30,"ffffff",.7,False);g.restore()
def draw(g,name,t,d):
    p=t/d
    if name=="hook":
        space(g,t);station(g,540,930,1.02+.1*p,t,hot=1);heat(g,540,920,t+.4,240,190)
        text(g,"COOLING BROKE",540,290,116,"ffffff");text(g,"IN SPACE",540,450,160,"ff8a3d")
    elif name=="air":
        space(g,t)
        if p<.5:
            station(g,540,930,.95,t,hot=1);heat(g,540,920,t,230,180,out=False);text(g,"NO AIR",540,330,180,"ffe14d")
        else:
            g.save();g.translate(540,900);g.rotate(t*9)
            for i in range(3): g.rotate(2*math.pi/3);ell(g,0,-150,75,150,"9ad2ff")
            ell(g,0,0,55,55,"6b708f");g.restore();cross(g,540,900,260);text(g,"NO BREEZE",540,330,140,"ffe14d");pill(g,"out in the vacuum",460,52)
    elif name=="ask":
        space(g,t);station(g,540,1050,.75,t,hot=1);thermo(g,900,900,.3+.65*ease(p),t)
        k=1+.08*math.sin(t*9);text(g,"?",430,640,330*k,"ffe14d");text(g,"STAY COOL HOW?",540,320,100,"ffffff")
    elif name=="broke":
        bg(g,"3b0b1a","8c1f2f");stars(g,t)
        loop(g,170,640,300,480,"4da6ff",t,1.0)
        off=p>.55
        loop(g,610,640,300,480,"6b708f" if off else "4da6ff",t,0 if off else 1)
        text(g,"A",320,915,150,"ffffff");text(g,"B",760,915,150,"ffffff")
        if off: cross(g,760,880,110*ease((p-.55)*8)+1)
        text(g,"DEC 21",540,330,180,"ffe14d");pill(g,"Loop B shut down" if off else "2 cooling loops",460,52)
        if off: pump(g,540,1310,.8,False,t)
    elif name=="walk":
        space(g,t,2350)
        box(g,-20,1120,1120,70,20,"c9ccd8")
        second=p>.5;u=ease((p-.5)*3)
        pump(g,780,1000 if not second else 700+300*u,.95,second,t)
        astro(g,330+120*p,850,1.15,t)
        text(g,"SPACEWALK "+("2" if second else "1"),540,320,120,"ffffff");pill(g,"Dec 27" if second else "Dec 24",450,56)
    elif name=="next":
        space(g,t,2350);pump(g,540,880,1.7,True,0,"f0a020")
        u=ease(p*1.6)
        for i,xx in enumerate((300,460,620,780)):
            stroke(g,[(xx,1340),(xx,1300-190*u+ (0))],"1d1b2e",48);stroke(g,[(xx,1340),(xx,1300-190*u)],"4da6ff",32)
            ell(g,xx,1300-190*u,30,30,"ffe14d")
        text(g,"1 MORE WALK",540,330,130,"ffe14d");pill(g,"planned: Dec 29 at the earliest",470,46)
    elif name=="water":
        bg(g,"0d2a4f","1f6f9c")
        box(g,190,590,700,700,200,"e8e8f0");box(g,240,640,600,600,160,"2c3a6b")
        loop(g,330,760,420,360,"4da6ff",t,1.0)
        box(g,450,870,180,140,20,"6b708f");heat(g,540,940,t,100,80)
        text(g,"WATER",540,330,190,"9ad2ff");pill(g,"inside the station",460,52)
    elif name=="amm":
        space(g,t);station(g,540,940,1.0,t)
        u=(t*1.1)%1
        stroke(g,[(540,940),(690,940),(690,1120)],"1d1b2e",52);stroke(g,[(540,940),(690,940),(690,1120)],"b36bff",34)
        for i in range(4):
            q=(u+i/4)%1*330
            ell(g,540+min(q,150),940+max(0,q-150),22,22,"ffe14d")
        drop(g,230,640,.9+.08*math.sin(t*8),"b36bff")
        text(g,"AMMONIA",540,330,160,"c99bff");pill(g,"pumped outside",460,52)
    elif name=="rad":
        space(g,t)
        if p<.5:
            station(g,540,900,1.4,t,rad=1);heat(g,540,1100,t,260,170,"ff8a3d")
            text(g,"RADIATORS",540,330,150,"ffffff")
        else:
            box(g,250,620,580,720,30,"ff8a5c")
            for j in range(1,8): stroke(g,[(250,620+j*90),(830,620+j*90)],"c2416b",12)
            for side in (-1,1):
                for k in range(5):
                    q=(t*1.4+k*.2)%1;xx=540+side*(300+q*220)
                    stroke(g,[(xx+side*26*math.sin(j*1.3),650+j*55) for j in range(13)],"ff5d5d",20,1-q)
            text(g,"INFRARED",540,330,170,"ff8a3d");pill(g,"heat leaves as light",470,52)
    else:
        space(g,t);station(g,540,930,1.12-.1*p,t,hot=1);heat(g,540,920,t,240,190)
        text(g,"COOLING BROKE",540,290,116,"ffffff");text(g,"IN SPACE",540,450,160,"ff8a3d")
scenes,a=voice()
surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H)
print("seconds",len(a)/SR)
if sys.argv[1]=="stills":
    from PIL import Image
    sheet=Image.new("RGB",(360*10,640*2))
    for row,fr in enumerate((.25,.85)):
        for k,sc in enumerate(scenes):
            frame(sc,int(sc[2]*fr),surf);surf.write_to_png("s.png");sheet.paste(Image.open("s.png").resize((360,640)),(k*360,row*640))
    sheet.crop((0,0,1800,1280)).save("sheet.jpg");sheet.crop((1800,0,3600,1280)).save("sheet2.jpg")
    frame(scenes[0],0,surf);surf.write_to_png("s.png");sys.exit()
exec("rng="+tail.split("rng=",1)[1].replace("Chocolate_Accident_Short.mp4","Space_Cooling_Short.mp4"))
