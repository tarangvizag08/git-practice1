# Leap seconds: why a minute could have 61 seconds, and why they are ending in May 2027.
# Sources: maia.usno.navy.mil/products/leap-second (none at end of December 2026)
#          en.wikipedia.org/wiki/Leap_second (27 since 1972, last 31 Dec 2016, CGPM vote 15 Oct 2026)
#          bipm.org/documents/d/guest/cgpm-2026-draft-resolution-c-en (continuous UTC from 20 May 2027)
#          ecoticias.com (Resolution 5 adopted at Versailles)
import json,cv2
src=open("make.py").read()
head,tail=src.split("scenes,a=voice()")
exec(head)
ny_=open("make_newyear.py").read()
exec("# map"+ny_.split("# equirectangular map, drawn once")[1].split("def card")[0])
S=[("hook","Some minutes have sixty one seconds.","Some minutes have 61 seconds."),
("ten","Ten years ago tonight, one did.","Ten years ago tonight, one did."),
("spin","Why? Earth's spin keeps speeding up and slowing down.","Why? Earth's spin keeps speeding up and slowing down."),
("atomic","Atomic clocks don't. So we slip in an extra second.","Atomic clocks don't. So we slip in an extra second."),
("count","Twenty seven of them since nineteen seventy two.","27 of them since 1972."),
("crash","But computers can choke on it.","But computers can choke on it."),
("vote","So the world voted: from May twenty twenty seven, they stop.","So the world voted: from May 2027, they stop."),
("end","Tonight, count sixty. But remember,","Tonight, count 60. But remember...")]
def voice():
    k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin");scenes=[];audio=[]
    for name,say,cap in S:
        s,sr=k.create(say,voice="am_michael",speed=1.12,lang="en-us")
        nz_=np.where(np.abs(s)>0.01)[0];s=s[nz_[0]:nz_[-1]+1]
        n=round((len(s)/SR+0.16)*FPS);a=np.zeros(int(n*SR/FPS));a[:len(s)]=s[:len(a)]
        scenes.append((name,cap,n,len(s)/SR));audio.append(a)
        print(name,round(len(s)/SR,2))
    return scenes,np.concatenate(audio)
def ease(u): u=max(0,min(1,u));return u*u*(3-2*u)
def night(g,t):
    bg(g,"0b1038","3b2a6e");rnd=random.Random(4)
    for i in range(80):
        ell(g,rnd.uniform(0,W),(rnd.uniform(0,1500)+t*30)%1500,4,4,"ffffff",.35+.35*math.sin(t*5+i),False)
def dial(g,x,y,R_,sec,c="fffaf0"):
    ell(g,x,y,R_+35,R_+35,"ffb02e");ell(g,x,y,R_,R_,c)
    for i in range(60):
        a=i*math.pi/30-math.pi/2;L=.84 if i%5==0 else .91
        stroke(g,[(x+R_*L*math.cos(a),y+R_*L*math.sin(a)),(x+R_*.96*math.cos(a),y+R_*.96*math.sin(a))],"1d1b2e",12 if i%5==0 else 5)
    a=sec*math.pi/30-math.pi/2
    stroke(g,[(x-70*math.cos(a),y-70*math.sin(a)),(x+R_*.8*math.cos(a),y+R_*.8*math.sin(a))],"e0463e",20)
    ell(g,x,y,30,30,"1d1b2e")
def digital(g,y,s,c="6dff9c",z=1):
    g.save();g.translate(540,y);g.scale(z,z)
    box(g,-470,-150,940,300,50,"171a2e")
    text(g,s,0,62,165,c,False);g.restore()
def draw(g,name,t,d):
    p=t/d
    if name=="hook":
        night(g,t);k=min(int(p*5),4);sec=(57,58,59,60,61)[k]
        dial(g,540,950,370,sec-60+.12*math.sin(t*25)*(k<4))
        box(g,365,1040,350,190,60,"e0463e" if k>=3 else "353a5c")
        text(g,str(sec),540,1185,150)
        text(g,"61 SECOND",540,320,160,"ffe14d");text(g,"MINUTE?",540,490,170)
    elif name=="ten":
        night(g,t);k=min(int(p*3),2)
        digital(g,900,("23:59:58","23:59:59","23:59:60")[k],"ff6b6b" if k==2 else "6dff9c",1+(.08*math.sin(t*18) if k==2 else 0))
        box(g,290,1150,500,150,60,"353a5c");text(g,"31 DEC",540,1255,90)
        text(g,"2016",540,450,260,"ffe14d")
    elif name=="spin":
        night(g,t)
        earth(g,18,40+170*t+55*math.sin(t*4.5),.92+.04*math.sin(t*4.5))
        fast=math.cos(t*4.5)>0
        box(g,240,1345-70,600,130,60,"e0463e" if fast else "3f7cd6");text(g,"FASTER..." if fast else "SLOWER...",540,1370,85)
        text(g,"WOBBLY",540,300,170,"ffe14d")
    elif name=="atomic":
        bg(g,"123a52","1f7a8c","10303f")
        for k in range(3):
            g.save();g.translate(540,860);g.rotate(k*math.pi/3)
            g.save();g.scale(360,130);g.new_sub_path();g.arc(0,0,1,0,2*math.pi);g.restore()
            g.set_source_rgba(*col("9fe8ff",.8));g.set_line_width(9);g.stroke()
            a=t*(4+k)+k*2;ell(g,360*math.cos(a),130*math.sin(a),32,32,"ffe14d");g.restore()
        ell(g,540,860,80,80,"ff7a59")
        if p<.5: text(g,"ATOMIC",540,330,160,"ffe14d");text(g,"CLOCK",540,490,160)
        else:
            u=ease((p-.5)*4);box(g,340,1180,400,190,80,"6dff9c");text(g,"+1 s",540,1322,130*(.7+.3*u),"1d1b2e",False)
            text(g,"EXTRA",540,330,170,"ffe14d");text(g,"SECOND",540,490,160)
    elif name=="count":
        bg(g,"5a2a6e","c2416b","4a2450")
        n_=int(min(1,p*1.25)*27)
        for i in range(n_):
            x=170+(i%6)*148;y=610+(i//6)*140
            box(g,x-62,y-58,124,116,26,"ffe14d");text(g,"+1",x,y+24,66,"1d1b2e",False)
        text(g,str(n_),540,420,250,"ffe14d");text(g,"SINCE 1972",540,1370,100)
    elif name=="crash":
        bad=p>.35
        bg(g,"3b1020" if bad else "24356b","8a2b3a" if bad else "4d6fb3","2a1a24")
        sh=18*math.sin(t*50) if bad else 0
        g.save();g.translate(sh,0)
        box(g,170,560,740,560,40,"c9ccd8");box(g,215,605,650,470,20,"2b4bd6" if bad else "171a2e")
        box(g,470,1120,140,120,10,"9aa0b8");box(g,330,1230,420,60,25,"9aa0b8")
        if bad:
            text(g,"x_x",540,840,200,"ffffff",False);text(g,"ERROR",540,990,110,"ffffff",False)
        else: text(g,"23:59:60?",540,875,115,"6dff9c",False)
        g.restore()
        text(g,"CRASH!" if bad else "UH OH",540,400,190,"ffe14d")
    elif name=="vote":
        night(g,t);earth(g,20,-20+60*t,.8)
        text(g,"VOTED",540,330,180,"ffe14d")
        if p>.45:
            u=ease((p-.45)*5);g.save();g.translate(540,880);g.rotate(-.13);z=2-u;g.scale(z,z)
            box(g,-430,-170,860,340,40,"e0463e");text(g,"ENDS",0,-20,150);text(g,"MAY 2027",0,130,130,"ffe14d");g.restore()
    else:
        night(g,t)
        if p<.6:
            digital(g,900,"23:59:59" if p<.3 else "00:00:00","6dff9c",1+.04*math.sin(t*12))
            text(g,"TONIGHT:",540,420,160);text(g,"60",540,1370,250,"ffe14d")
        else:
            u=ease((p-.6)*3);dial(g,540,950,370,-3*u+.12*math.sin(t*25))
            box(g,365,1040,350,190,60,"353a5c");text(g,"57",540,1185,150)
            text(g,"61 SECOND",540,320,160,"ffe14d");text(g,"MINUTE?",540,490,170)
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
exec("rng="+tail.split("rng=",1)[1].replace("Chocolate_Accident_Short.mp4","Leap_Second_Short.mp4"))
