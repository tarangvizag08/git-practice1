# 2 August 2027 total solar eclipse. Facts checked 1 Jan 2027:
#   en.wikipedia.org/wiki/Solar_eclipse_of_August_2,_2027 (6 min 23 s, path, next longer on easy land in 2114)
#   atlasobscura.com/articles/guide-to-2027-total-eclipse (same duration, path countries, 2114)
#   en.wikipedia.org/wiki/Solar_eclipse_of_April_8,_2024 (4 min 28 s)
import json,cv2
src=open("make.py").read()
head,tail=src.split("scenes,a=voice()")
exec(head)
ny_=open("make_newyear.py").read()
exec("# map"+ny_.split("# equirectangular map, drawn once")[1].split("def card")[0])
S=[("hook","Want night at lunchtime?","Want night at lunchtime?"),
("aug","This August, the Moon will cover the whole Sun.","This August, the Moon will cover the whole Sun."),
("map","But only along a thin strip: Spain, North Africa, Arabia, Somalia.","Only a thin strip: Spain, North Africa, Arabia, Somalia."),
("usa","America's twenty twenty four eclipse? Under four and a half minutes.","America's 2024 eclipse? Under four and a half minutes."),
("egypt","Near Luxor, Egypt, this one lasts six minutes, twenty three seconds.","Near Luxor, Egypt, this one lasts 6 minutes 23 seconds."),
("until","No easy spot on land beats that until twenty one fourteen.","No easy spot on land beats that until 2114."),
("end","So, August second.","So, August 2nd.")]
def voice():
    k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin");scenes=[];audio=[]
    for name,say,cap in S:
        s,sr=k.create(say,voice="am_michael",speed=1.14,lang="en-us")
        nz_=np.where(np.abs(s)>0.01)[0];s=s[nz_[0]:nz_[-1]+1]
        n=round((len(s)/SR+0.14)*FPS);a=np.zeros(int(n*SR/FPS));a[:len(s)]=s[:len(a)]
        scenes.append((name,cap,n,len(s)/SR));audio.append(a)
        print(name,round(len(s)/SR,2))
    return scenes,np.concatenate(audio)
def ease(u): u=max(0,min(1,u));return u*u*(3-2*u)
def mix(a,b,u): return "".join("%02x"%int(int(a[i:i+2],16)*(1-u)+int(b[i:i+2],16)*u) for i in (0,2,4))
def stars(g,t,al):
    rnd=random.Random(4)
    for i in range(80):
        ell(g,rnd.uniform(0,W),rnd.uniform(0,1300),4,4,"ffffff",al*(.5+.4*math.sin(t*5+i)),False)
def eclipse(g,x,y,R_,off,t):
    # off: moon offset in sun radii (0 = total)
    tot=max(0,1-abs(off)*5)
    if tot>0:
        for i in range(36):
            a=i*math.pi/18+t*.15;L=R_*(1.45+.3*math.sin(i*2.7+t*3))
            stroke(g,[(x+R_*math.cos(a),y+R_*math.sin(a)),(x+L*math.cos(a),y+L*math.sin(a))],"eaf2ff",22,.28*tot)
        for k,al in ((1.28,.12),(1.16,.25),(1.07,.55)): ell(g,x,y,R_*k,R_*k,"eaf2ff",al*tot,False)
    else:
        for k,al in ((1.35,.12),(1.18,.22)): ell(g,x,y,R_*k,R_*k,"ffd23f",al,False)
    ell(g,x,y,R_,R_,"ffd23f",1,False)
    ell(g,x+off*R_*2,y-off*R_*.5,R_*1.015,R_*1.015,"111226",1,False)
def skyline(g,dark):
    c=mix("6d4b3a","151021",dark)
    box(g,-20,1390,W+40,560,4,c,1,False)
    for x,w,h in ((60,380,260),(330,300,190),(720,330,230)):
        g.move_to(x,1392);g.line_to(x+w/2,1392-h);g.line_to(x+w,1392);g.close_path();fill(g,mix("b0845a","221a2c",dark),1,False)
def sky(g,t,dark):
    bg(g,mix("3f9ae0","070b24",dark),mix("bfe6ff","3a2350",dark));stars(g,t,dark**3);skyline(g,dark)
def clock(s): return f"{int(s)//60}:{int(s)%60:02d}"
PATH=[(37,-30),(36.2,-14),(35.9,-5.5),(35.8,2),(35,10),(32,20),(28.5,27),(25.5,33),(21.5,39.8),(16,44.5),(11,51),(4,58)]
VIEW=(24,20);Z=1.08
def band(g,u):
    pts=[]
    for (a,b),(c,d) in zip(PATH,PATH[1:]):
        for i in range(12):
            k=i/12;x,y,z=proj(a+(c-a)*k,b+(d-b)*k,*VIEW,CX,CY,R*Z)
            if z>.1: pts.append((x,y))
    n=max(2,int(len(pts)*u));q=pts[:n]
    stroke(g,q,"ffe14d",58,.45);stroke(g,q,"111226",22,.9)
    ell(g,*q[-1],40,40,"111226")
def draw(g,name,t,d):
    p=t/d
    if name=="hook":
        off=.42*(1-ease(t/.95));sky(g,t,1-off*1.6)
        eclipse(g,540,830,250,off,t)
        s=1+.04*math.sin(t*10);g.save();g.translate(540,350);g.scale(s,s)
        text(g,"NIGHT AT",0,-30,170,"ffe14d");text(g,"LUNCH?",0,150,200);g.restore()
    elif name=="aug":
        bg(g,"0b1038","241a52");stars(g,t,1)
        u=ease(p*1.5)
        ell(g,-60,880,330,330,"ffd23f",1,False);ell(g,-60,880,380,380,"ffd23f",.18,False)
        my=1240-360*u
        g.move_to(470,my-85);g.line_to(880,880);g.line_to(470,my+85);g.close_path();fill(g,"000000",.55,False)
        ell(g,880,880,165,165,"3f7cd6");ell(g,835,840,70,55,"60b25c",1,False);ell(g,930,940,50,40,"60b25c",1,False)
        ell(g,470,my,85,85,"b9bccb");ell(g,445,my-20,20,20,"8d90a3",1,False);ell(g,495,my+25,14,14,"8d90a3",1,False)
        if u>.9: ell(g,800,880,34,34,"111226",.9,False)
        text(g,"AUG 2",540,360,200,"ffe14d");text(g,"2027",540,530,170)
        text(g,"MOON",470,my+180,70);text(g,"EARTH",880,1140,70)
    elif name=="map":
        bg(g,"0b1038","241a52");stars(g,t,1)
        earth(g,VIEW[0],VIEW[1],Z);band(g,ease(p*1.25))
        for lat,lon,lab,dx,dy,st in ((36.5,-4.5,"SPAIN",-60,-120,.08),(34.8,9.8,"N. AFRICA",-60,210,.4),(21.5,42,"ARABIA",80,-150,.6),(8,48,"SOMALIA",30,190,.75)):
            if p>st: pin(g,lat,lon,lab,VIEW,t,Z,dx=dx,dy=dy)
        text(g,"THIN STRIP",540,310,160,"ffe14d")
    elif name=="usa":
        sky(g,t,.8);eclipse(g,540,760,200,0,t)
        s=268*ease(p*1.3)
        box(g,210,1120,660,210,60,"353a5c");text(g,clock(s),540,1285,170,"ffffff",False)
        text(g,"USA 2024",540,370,190,"ffe14d")
    elif name=="egypt":
        sky(g,t,1);eclipse(g,540,760,250,0,t)
        s=268+(383-268)*ease((p-.25)*1.8)
        big=1+.1*max(0,1-abs(p-.82)*7)
        g.save();g.translate(540,1225);g.scale(big,big)
        box(g,-330,-105,660,210,60,"e0463e" if s>=382.5 else "353a5c");text(g,clock(s),0,60,180,"ffffff",False);g.restore()
        text(g,"LUXOR, EGYPT",540,370,125,"ffe14d")
    elif name=="until":
        bg(g,"1b1440","5a2a6e");stars(g,t,1)
        yr=int(round(2027+87*ease(p*1.35)))
        eclipse(g,540,720,170,0,t)
        box(g,240,1060,600,260,60,"fffaf0");text(g,str(yr),540,1250,190,"1d1b2e",False)
        text(g,"UNBEATEN UNTIL",540,370,110,"ffe14d")
    else:
        off=-.5*ease((p-.45)*2);sky(g,t,max(0,1-abs(off)*1.6))
        eclipse(g,540,830,250,off,t)
        text(g,"AUG 2, 2027",540,350,165,"ffe14d")
        box(g,120,1190,840,150,75,"e0463e");text(g,"USE ECLIPSE GLASSES",540,1288,68)
scenes,a=voice()
surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H)
print("seconds",len(a)/SR)
if sys.argv[1]=="stills":
    from PIL import Image
    sheet=Image.new("RGB",(360*7,640*3))
    for row,fr in enumerate((.12,.55,.95)):
        for k,sc in enumerate(scenes):
            frame(sc,int(sc[2]*fr),surf);surf.write_to_png("s.png");sheet.paste(Image.open("s.png").resize((360,640)),(k*360,row*640))
    sheet.save("sheet.jpg");frame(scenes[0],0,surf);surf.write_to_png("s.png");sys.exit()
exec("rng="+tail.split("rng=",1)[1].replace("Chocolate_Accident_Short.mp4","Eclipse_2027_Short.mp4"))
