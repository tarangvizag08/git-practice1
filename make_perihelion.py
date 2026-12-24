# Science explainer: Earth is closest to the Sun in January. Helpers from make.py, land from Natural Earth (public domain).
import json,cv2
src=open("make.py").read()
head,tail=src.split("scenes,a=voice()")
exec(head)
# name, text for the voice, caption
S=[("hook","In winter, Earth nears the Sun.","In winter, Earth nears the Sun."),
("date","On January third, twenty twenty seven, we reach our closest point of the whole year.","On January 3, 2027, we reach our closest point of the whole year."),
("far","In July, we are about five million kilometres farther away.","In July, we are about 5 million kilometres farther away."),
("why","So why is it winter? Because distance does not make the seasons.","So why is it winter? Because distance does not make the seasons."),
("tilt","A tilt does. Earth leans by about twenty three and a half degrees.","A tilt does. Earth leans by about 23.5 degrees."),
("low","In January, the north leans away from the Sun. Sunlight arrives at a low angle, and spreads out.","In January, the north leans away from the Sun. Sunlight arrives at a low angle, and spreads out."),
("short","Days are shorter too, so there is less time to warm up.","Days are shorter too, so there is less time to warm up."),
("south","But the south leans toward the Sun. So Australia is having summer!","But the south leans toward the Sun. So Australia is having summer!"),
("swap","Six months later, the two halves swap.","Six months later, the two halves swap."),
("end","So when you shiver this January, remember: you are closer to the Sun.","So when you shiver this January, remember: you are closer to the Sun.")]
def voice():
    k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin");scenes=[];audio=[]
    for name,say,cap in S:
        s,sr=k.create(say,voice="am_michael",speed=1.08,lang="en-us")
        nz=np.where(np.abs(s)>0.01)[0];s=s[nz[0]:nz[-1]+1]
        n=round((len(s)/SR+0.3)*FPS);a=np.zeros(int(n*SR/FPS));a[:len(s)]=s[:len(a)]
        scenes.append((name,cap,n,len(s)/SR));audio.append(a)
    return scenes,np.concatenate(audio)
TW,TH=3600,1800
tex=np.empty((TH,TW,3),np.uint8);tex[:]=(170,105,35)
for f in json.load(open("ne_land.geojson"))["features"]:
    gm=f["geometry"];polys=gm["coordinates"] if gm["type"]=="MultiPolygon" else [gm["coordinates"]]
    for p in polys:
        pts=[np.round((np.array(r)[:,:2]*[1,-1]+[180,90])*10).astype(np.int32) for r in p]
        cv2.fillPoly(tex,pts,(96,178,92))
tex=np.hstack([tex,tex[:,:2]])
N=720;yy,xx=np.mgrid[0:N,0:N].astype(np.float32);half=N/2
TILT=23.5
def globe(lon0,tilt,sun):
    # north pole leans to the right by `tilt`; sunlight comes from the left (sun=-1) or right (sun=+1)
    sx=(xx-half)/(half-4);sy=-(yy-half)/(half-4);rr=sx*sx+sy*sy;sz=np.sqrt(np.clip(1-rr,0,1))
    c,s=math.cos(math.radians(tilt)),math.sin(math.radians(tilt))
    x=sx*c-sy*s;y=sx*s+sy*c
    lat=np.arcsin(np.clip(y,-1,1));lon=np.arctan2(x,sz)+math.radians(lon0)
    mx=np.mod(lon/(2*math.pi)*TW+TW/2,TW).astype(np.float32);my=((0.5-lat/math.pi)*TH).astype(np.float32)
    col_=cv2.remap(tex,mx,my,cv2.INTER_LINEAR).astype(np.float32)
    day=np.clip(sun*sx*5+.5,0,1);light=.33+.67*day*(.6+.4*np.clip(sun*sx*.7+sz*.7,0,1))
    alpha=np.clip((1-np.sqrt(rr))*(half-4)+.5,0,1)
    rgb=col_*(light*alpha)[...,None]
    return np.ascontiguousarray(np.dstack([rgb,alpha*255]).clip(0,255).astype(np.uint8))
def earth(g,cx,cy,r,lon0,tilt=TILT,sun=-1,axis=True):
    a=math.radians(tilt);ax,ay=math.sin(a),-math.cos(a)
    if axis: stroke(g,[(cx-ax*r*1.28,cy-ay*r*1.28),(cx+ax*r*1.28,cy+ay*r*1.28)],"ffffff",10)
    ell(g,cx,cy,r*1.06,r*1.06,"6ec6ff",.18,False)
    buf=globe(lon0,tilt,sun)
    sp=cairo.ImageSurface(cairo.FORMAT_ARGB32,N,N,memoryview(buf).cast("B"),N*4)
    g.save();g.translate(cx,cy);g.scale(r/(half-4),r/(half-4));g.set_source_surface(sp,-half,-half);g.paint();g.restore();sp.finish()
    # equator
    pts=[(cx+r*(math.cos(u)*math.cos(a)-math.sin(u)*.0),cy+r*(math.cos(u)*math.sin(a))) for u in (0,math.pi)]
    g.set_dash([18,14]);stroke(g,pts,"ffffff",4,.8);g.set_dash([])
    if axis: text(g,"N",cx+ax*r*1.4,cy+ay*r*1.4+18,56,"ffffff")
def sun(g,x,y,r,t):
    for i,(k,al) in enumerate(((1.6,.10),(1.3,.2))): ell(g,x,y,r*k*(1+.03*math.sin(t*4+i)),r*k*(1+.03*math.sin(t*4+i)),"ffb02e",al,False)
    for i in range(12):
        u=i*math.pi/6+t*.5;stroke(g,[(x+r*1.15*math.cos(u),y+r*1.15*math.sin(u)),(x+r*1.45*math.cos(u),y+r*1.45*math.sin(u))],"ffd23f",12)
    ell(g,x,y,r,r,"ffd23f")
def rays(g,x0,x1,y,t,c="ffd23f"):
    d=1 if x1>x0 else -1
    stroke(g,[(x0,y),(x1,y)],c,9,.55)
    for i in range(3):
        u=(t*.9+i/3)%1;x=x0+(x1-x0)*u;stroke(g,[(x-24*d,y-20),(x,y),(x-24*d,y+20)],c,10)
CX,CY=540,900
def orbit(g,t,ang,july=False):
    g.new_sub_path();g.arc(540,900,420,0,2*math.pi);g.set_source_rgba(1,1,1,.45);g.set_line_width(6);g.set_dash([20,16]);g.stroke();g.set_dash([])
    sun(g,610,900,105,t)   # sun sits off centre, exaggerated
    x=540+420*math.cos(ang);y=900+420*math.sin(ang);earth(g,x,y,80,80+t*40,axis=False,sun=1 if x<610 else -1,tilt=TILT)
    return x,y
def ease(u): u=max(0,min(1,u));return u*u*(3-2*u)
def surface(g,x0,y0,w,ang,t,c,label):
    # same beam of light hitting flat ground at a given angle above the horizon
    box(g,x0,y0,w,60,12,"5aa85a")
    a=math.radians(ang);bw=110;foot=bw/math.sin(a);mid=x0+w/2+75
    L=250;dx,dy=-math.cos(a)*L,-math.sin(a)*L
    g.move_to(mid-foot/2,y0);g.line_to(mid+foot/2,y0);g.line_to(mid+foot/2+dx,y0+dy);g.line_to(mid-foot/2+dx,y0+dy);g.close_path();g.set_source_rgba(*col(c,.5));g.fill()
    for i in range(3):
        u=(t+i/3)%1;bx=mid+dx*(1-u);by=y0+dy*(1-u);stroke(g,[(bx-foot*.3,by),(bx+foot*.3,by)],"ffffff",6,.7)
    stroke(g,[(mid-foot/2,y0+4),(mid+foot/2,y0+4)],c,22)
    text(g,label,x0+w/2,y0+130,54,"ffffff")
def draw(g,name,t,d):
    p=t/d
    bg(g,"070b22","131a45","0c1030")
    rnd=random.Random(5)
    for i in range(90): ell(g,rnd.uniform(0,1080),rnd.uniform(0,1900),3,3,"ffffff",.3+.5*abs(math.sin(t*2+i)),False)
    if name=="hook":
        sun(g,40,900,250,t);x=825-75*ease(p*1.2);earth(g,x,900,210,80+t*45)
        text(g,"CLOSEST TO THE SUN",540,300,88,"ffffff");text(g,"IN WINTER?!",540,440,140,"ffe14d")
    elif name=="date":
        ang=-.9+.9*ease(p*1.5);x,y=orbit(g,t,ang)
        text(g,"3 JAN 2027",540,280,130,"ffe14d");text(g,"CLOSEST: 147.1 MILLION KM",540,390,60,"ffffff")
        text(g,"NOT TO SCALE",540,1420,38,"9aa4d0")
    elif name=="far":
        ang=ease(p*1.6)*math.pi;x,y=orbit(g,t,ang)
        text(g,"JULY",540,280,130,"6ec6ff");text(g,"152.1 MILLION KM",540,390,76,"ffffff")
        text(g,"+5 MILLION KM",540,1400,78,"ffe14d");text(g,"NOT TO SCALE",540,1470,34,"9aa4d0")
    elif name=="why":
        sun(g,540,800,190,t);s=ease((p-.45)*4)
        text(g,"SO WHY IS IT",540,300,110,"ffffff");text(g,"COLD?",540,440,150,"6ec6ff")
        text(g,"DISTANCE",540,1190,120,"ffffff")
        if s>0: stroke(g,[(240,1150),(240+600*s,1150)],"ff3b3b",28)
    elif name=="tilt":
        k=ease((p-.1)*2);tl=TILT*k;earth(g,540,940,330,80+t*35,tilt=tl)
        stroke(g,[(540,940-470),(540,940-345)],"9aa4d0",6)
        g.new_path();g.arc(540,940,420,-math.pi/2,-math.pi/2+math.radians(tl)+.001);g.set_source_rgba(*col("ffe14d"));g.set_line_width(12);g.stroke()
        text(g,"THE TILT",540,270,130,"ffe14d");text(g,f"{tl:.1f}°",760,450,90,"ffffff")
    elif name=="low":
        sun(g,0,620,120,t);rays(g,190,400,620,t);earth(g,660,620,220,80+t*12)
        text(g,"JANUARY",540,250,120,"ffe14d")
        surface(g,70,1150,420,40,t,"ff9d2e","HIGH SUN");surface(g,590,1150,420,20,t,"6ec6ff","LOW SUN")
        text(g,"SPREAD OUT = WEAKER",540,1370,60,"ffffff")
    elif name=="short":
        text(g,"JANUARY, NORTH INDIA",540,330,74,"ffffff")
        for i,(lab,h,hh,c) in enumerate((("JANUARY",10.4,"about 10 h","6ec6ff"),("JUNE",13.9,"about 14 h","ffd23f"))):
            x=300+i*480;H_=h*50*ease(p*2);box(g,x-120,1300-H_,240,H_+4,30,c)
            text(g,hh,x,1270-H_,62,"ffffff");text(g,lab,x,1400,66,"ffffff")
        text(g,"DAYLIGHT",540,470,130,"ffe14d")
    elif name=="south":
        sun(g,0,900,150,t);rays(g,220,400,1020,t);earth(g,680,900,300,168+6*math.sin(t))
        text(g,"SOUTH LEANS IN",540,300,100,"ffffff");text(g,"SUMMER!",540,450,150,"ffb02e")
    elif name=="swap":
        u=ease((p-.3)*2.2)
        if u<.5: sun(g,0,900,150,t);rays(g,220,330,780,t);earth(g,620,900,280,80+t*25,sun=-1)
        else: sun(g,1080,900,150,t);rays(g,860,750,780,t);earth(g,460,900,280,80+t*25,sun=1)
        text(g,"JANUARY" if u<.5 else "JULY",540,330,150,"6ec6ff" if u<.5 else "ffd23f")
        text(g,"NORTH: WINTER" if u<.5 else "NORTH: SUMMER",540,1400,80,"ffffff")
    else:
        sun(g,40,900,250,t);x=750+10*math.sin(t*3);earth(g,x,900,210,80+t*45)
        text(g,"CLOSER TO THE SUN.",540,300,86,"ffffff");text(g,"STILL COLD.",540,440,140,"6ec6ff")
scenes,a=voice()
surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H)
print("seconds",len(a)/SR)
if sys.argv[1]=="stills":
    from PIL import Image
    sheet=Image.new("RGB",(360*5,640*2))
    for k,sc in enumerate(scenes):
        frame(sc,int(sc[2]*.8),surf);surf.write_to_png("s.png");sheet.paste(Image.open("s.png").resize((360,640)),((k%5)*360,(k//5)*640))
    sheet.save("sheet.jpg");sys.exit()
exec("rng="+tail.split("rng=",1)[1].replace("Chocolate_Accident_Short.mp4","Closest_To_Sun_Short.mp4"))
