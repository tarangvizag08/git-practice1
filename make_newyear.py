# Geography explainer: who gets New Year first. Land shapes: Natural Earth (public domain). Helpers from make.py.
import json,cv2
src=open("make.py").read()
head,tail=src.split("scenes,a=voice()")
exec(head)
# name, text for the voice, caption
S=[("hook","One tiny island starts the new year before everyone else.","One tiny island starts the New Year before everyone else."),
("where","It is Christmas Island, in a country called Kiri bass.","It is Kiritimati, in a country called Kiribati."),
("india","When it is midnight there, it is only three thirty in the afternoon in India.","When it is midnight there, it is only 3:30 PM in India."),
("bend","Why so early? In 1995, Kiri bass bent the date line, so all its islands could share the same day.","Why so early? In 1995, Kiribati bent the date line, so all its islands could share the same day."),
("skip","Then Samoa did something stranger. In 2011, it skipped a whole Friday.","Then Samoa did something stranger. In 2011, it skipped a whole Friday."),
("sleep","People went to sleep on Thursday, and woke up on Saturday!","People went to sleep on Thursday, and woke up on Saturday!"),
("next","But right next door, American Samoa stayed behind. A full day behind.","But right next door, American Samoa stayed behind. A full day behind."),
("last","It reaches the new year twenty five hours after Kiri bass, among the last places where people live.","It reaches the New Year 25 hours after Kiribati, among the last places where people live."),
("twice","So you can celebrate in Samoa, take a short flight, and celebrate all over again.","So you can celebrate in Samoa, take a short flight, and celebrate all over again."),
("end","Where would you celebrate first?","Where would you celebrate first?")]
LINES=[(n,c) for n,_,c in S]
def voice():
    k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin");scenes=[];audio=[]
    for name,say,cap in S:
        s,sr=k.create(say,voice="am_michael",speed=1.08,lang="en-us")
        nz=np.where(np.abs(s)>0.01)[0];s=s[nz[0]:nz[-1]+1]
        n=round((len(s)/SR+0.3)*FPS);a=np.zeros(int(n*SR/FPS));a[:len(s)]=s[:len(a)]
        scenes.append((name,cap,n,len(s)/SR));audio.append(a)
    return scenes,np.concatenate(audio)
# equirectangular map, drawn once
TW,TH=3600,1800
tex=np.empty((TH,TW,3),np.uint8);tex[:]=(150,92,30)
for f in json.load(open("ne_land.geojson"))["features"]:
    g=f["geometry"];polys=g["coordinates"] if g["type"]=="MultiPolygon" else [g["coordinates"]]
    for p in polys:
        pts=[np.round((np.array(r)[:,:2]*[1,-1]+[180,90])*10).astype(np.int32) for r in p]
        cv2.fillPoly(tex,pts,(96,178,92))
for x in range(0,TW,150): cv2.line(tex,(x,0),(x,TH),(165,110,50),1)
for y in range(0,TH,150): cv2.line(tex,(0,y),(TW,y),(165,110,50),1)
tex=np.hstack([tex,tex[:,:2]])
N=900;yy,xx=np.mgrid[0:N,0:N].astype(np.float32);nx=(xx-N/2)/(N/2-6);ny=-(yy-N/2)/(N/2-6)
rr=nx*nx+ny*ny;nz=np.sqrt(np.clip(1-rr,0,1))
light=np.clip(.35+.75*(-.45*nx+.45*ny+.77*nz),0,1.1)
alpha=np.clip((1-np.sqrt(rr))*(N/2-6)+.5,0,1)
shade=cv2.merge([(light*alpha*255).clip(0,255).astype(np.uint8)]*3);A=(alpha*255).astype(np.uint8)
def globe(lat0,lon0):
    a=math.radians(lat0)
    y=ny*math.cos(a)+nz*math.sin(a);z=nz*math.cos(a)-ny*math.sin(a)
    lat=np.arcsin(np.clip(y,-1,1));lon=np.arctan2(nx,z)+math.radians(lon0)
    mx=np.mod(lon/(2*math.pi)*TW+TW/2,TW).astype(np.float32);my=((0.5-lat/math.pi)*TH).astype(np.float32)
    c=cv2.remap(tex,mx,my,cv2.INTER_LINEAR)
    out=cv2.multiply(c,shade,scale=1/255.)
    rgba=np.dstack([out,A]);return np.ascontiguousarray(rgba)
def proj(lat,lon,lat0,lon0,cx,cy,R):
    a,b,l=math.radians(lat0),math.radians(lat),math.radians(lon-lon0)
    x=math.cos(b)*math.sin(l);y=math.cos(a)*math.sin(b)-math.sin(a)*math.cos(b)*math.cos(l)
    z=math.sin(a)*math.sin(b)+math.cos(a)*math.cos(b)*math.cos(l)
    return (cx+x*R,cy-y*R,z)
CX,CY,R=540,860,444
def earth(g,lat0,lon0,zoom=1):
    for r,al in ((500,.05),(475,.08),(460,.12)): ell(g,CX,CY,r*zoom,r*zoom,"6ec6ff",al,False)
    buf=globe(lat0,lon0)
    sp=cairo.ImageSurface(cairo.FORMAT_ARGB32,N,N,memoryview(buf).cast("B"),N*4)
    g.save();g.translate(CX,CY);g.scale(zoom,zoom);g.set_source_surface(sp,-N/2,-N/2);g.paint();g.restore();sp.finish()
def pin(g,lat,lon,label,view,t,zoom=1,c="ff4d4d",dx=0,dy=-90):
    x,y,z=proj(lat,lon,view[0],view[1],CX,CY,R*zoom)
    if z<.15: return
    r=18+(t*2%1)*46;g.new_sub_path();g.arc(x,y,r,0,2*math.pi);g.set_source_rgba(1,1,1,1-(t*2%1));g.set_line_width(7);g.stroke()
    ell(g,x,y,17,17,c);stroke(g,[(x,y),(x+dx,y+dy+22)],"ffffff",5);text(g,label,x+dx,y+dy,54,"ffffff")
IDL=[(62,180),(5,180),(5,210),(-10,210),(-10,188.8),(-18,188.8),(-45,182),(-62,180)]
def dateline(g,view,zoom=1,bent=1):
    pts=[]
    for (a,b),(c,d) in zip(IDL,IDL[1:]):
        for i in range(24):
            u=i/24;la=a+(c-a)*u;lo=b+(d-b)*u;lo=180+(lo-180)*(bent if la<=5 and la>=-10 and lo>189 else 1)
            x,y,z=proj(la,lo,view[0],view[1],CX,CY,R*zoom)
            if z>0: pts.append((x,y))
    g.set_dash([22,18]);stroke(g,pts,"ffe14d",9);g.set_dash([])
def card(g,day,num,x,y,s=1,cross=False,c="e0463e"):
    g.save();g.translate(x,y);g.scale(s,s);box(g,-130,-150,260,300,30,"ffffff");box(g,-130,-150,260,90,30,c)
    g.select_font_face("Poppins",0,1)
    text(g,day,0,-82,62,"ffffff");text(g,num,0,100,150,"2b2b40")
    if cross: stroke(g,[(-150,-170),(150,170)],"ff2d2d",30);stroke(g,[(150,-170),(-150,170)],"ff2d2d",30)
    g.restore()
KI=(1.9,-157.4);SA=(-13.8,-172.0);AS=(-14.3,-170.7);IN=(21,79)
def ease(u): u=max(0,min(1,u));return u*u*(3-2*u)
def draw(g,name,t,d):
    p=t/d
    bg(g,"070b22","131a45","0c1030")
    rnd=random.Random(5)
    for i in range(90): ell(g,rnd.uniform(0,1080),rnd.uniform(0,1900),3,3,"ffffff",.3+.5*abs(math.sin(t*2+i)),False)
    if name=="hook":
        v=(8,-60-100*ease(p*1.4));earth(g,*v);pin(g,*KI,"?",v,t);text(g,"WHO GETS NEW YEAR",540,260,86,"ffffff");text(g,"FIRST?",540,390,150,"ffe14d")
    elif name=="where":
        z=1+.35*ease(p*2);v=(4,-160);earth(g,*v,z);pin(g,*KI,"KIRITIMATI",v,t,z);text(g,"KIRIBATI",540,300,130,"ffe14d")
    elif name=="india":
        v=(12,-160+(-121)*ease((p-.45)*2.6));earth(g,*v)
        if p<.55: pin(g,*KI,"12:00 AM",v,t);text(g,"MIDNIGHT THERE",540,300,100,"ffffff")
        else: pin(g,*IN,"3:30 PM",v,t,c="ff9933");text(g,"STILL AFTERNOON",540,300,96,"ffe14d")
    elif name=="bend":
        v=(0,-170);earth(g,*v,1.2);dateline(g,v,1.2,ease((p-.35)*3));pin(g,*KI,"KIRIBATI",v,t,1.2);text(g,"THE DATE LINE",540,260,100,"ffffff");text(g,"1995",540,380,120,"ffe14d")
    elif name=="skip":
        v=(-10,-172);earth(g,*v);dateline(g,v);pin(g,*SA,"SAMOA",v,t)
        for i,(dd,n) in enumerate((("THU","29"),("FRI","30"),("SAT","31"))):
            card(g,dd,n,220+i*320,330,.95,i==1 and p>.6)
    elif name=="sleep":
        a=ease((p-.35)*2.4)
        ell(g,860,330,90,90,"f4f1c9");box(g,140,1050,800,200,50,"5a4b9c");box(g,170,930,280,150,70,"ffffff")
        person(g,540,980,t,1.0,shirt="6a5acd",mood="shock" if p>.6 else "ok");box(g,140,1120,800,300,50,"7a68c4")
        if p<.45: card(g,"THU","29",540,400,1.25);text(g,"Zzz",800,700,110,"ffffff")
        else: card(g,"SAT","31",540,400,1.25+.25*math.sin(min(1,a)*math.pi),c="2f9e58");text(g,"WAIT...",850,720,100,"ff6b6b")
    elif name=="next":
        v=(-13,-171.4);z=1.5+.5*ease(p);earth(g,*v,z);dateline(g,v,z)
        pin(g,*SA,"SAMOA",v,t,z,dx=-190,dy=-120);pin(g,*AS,"AMERICAN SAMOA",v,t,z,"4da6ff",dx=130,dy=170)
        text(g,"1 DAY APART!",540,300,120,"ffe14d")
    elif name=="last":
        v=(-5,-165);earth(g,*v);pin(g,*KI,"FIRST",v,t,dy=-100);pin(g,*AS,"25 HOURS LATER",v,t,c="4da6ff",dy=150)
        text(g,f"+{int(25*ease(p*1.5))} HOURS",540,300,150,"ffe14d")
    elif name=="twice":
        v=(-13,-171.4);z=1.7;earth(g,*v,z);dateline(g,v,z)
        a=proj(*SA,*v,CX,CY,R*z);b=proj(*AS,*v,CX,CY,R*z);u=ease((p-.3)*2)
        x=a[0]+(b[0]-a[0])*u*3.2 if False else a[0]+(b[0]-a[0])*u;y=a[1]+(b[1]-a[1])*u-math.sin(u*math.pi)*170
        ell(g,a[0],a[1],16,16,"ff4d4d");ell(g,b[0],b[1],16,16,"4da6ff")
        g.save();g.translate(x,y);g.scale(1.2,1.2);box(g,-60,-16,120,32,16,"ffffff");box(g,-18,-62,30,124,10,"ffffff");box(g,-58,-34,18,68,6,"ffffff");g.restore()
        rnd=random.Random(int(t*3))
        for q in ((a,) if p<.6 else (a,b)):
            for i in range(10):
                an=i*math.pi/5;k=(t*1.5)%1;stroke(g,[(q[0]+40*k*math.cos(an),q[1]-260+40*k*math.sin(an)),(q[0]+130*k*math.cos(an),q[1]-260+130*k*math.sin(an))],("ffe14d","ff9ecb")[i%2],10,1-k*.6)
        text(g,"NEW YEAR x2",540,300,130,"ffe14d")
    else:
        v=(0,-170+t*25);earth(g,*v);pin(g,*KI,"FIRST",v,t);text(g,"WHERE WOULD YOU GO?",540,310,76,"ffffff")
scenes,a=voice()
surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H)
print("seconds",len(a)/SR)
if sys.argv[1]=="stills":
    from PIL import Image
    sheet=Image.new("RGB",(360*5,640*2))
    for k,sc in enumerate(scenes):
        frame(sc,int(sc[2]*.8),surf);surf.write_to_png("s.png");sheet.paste(Image.open("s.png").resize((360,640)),((k%5)*360,(k//5)*640))
    sheet.save("sheet.jpg");sys.exit()
exec("rng="+tail.split("rng=",1)[1].replace("Chocolate_Accident_Short.mp4","New_Year_First_Short.mp4"))
