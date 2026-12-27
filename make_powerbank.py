# Trending rule: IATA power bank limit from 1 Jan 2027 (DGR 68th ed.). Helpers from make.py.
src=open("make.py").read()
head,tail=src.split("scenes,a=voice()")
exec(head)
# name, text for the voice, caption
S=[("hook","Check your power bank.","Check your power bank."),
("one","One tiny number now decides if it can fly.","One tiny number now decides if it can fly."),
("jan","From January first, airlines' new rule book gets stricter.","From January 1, the airlines' new rulebook gets stricter."),
("flip","Flip it over, and look for W, H. Watt hours.","Flip it over and look for Wh: watt-hours."),
("over","More than one hundred? It's banned from your flight. Even in your hand bag.","More than 100? It's banned from your flight. Even in your hand bag."),
("mah","Only see milliamp hours? The line is roughly twenty seven thousand.","Only see mAh? The line is roughly 27,000."),
("end","And two is the most you can carry. So before you pack,","And 2 is the most you can carry. So before you pack,")]
def voice():
    k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin");scenes=[];audio=[]
    for name,say,cap in S:
        s,sr=k.create(say,voice="am_michael",speed=1.12,lang="en-us")
        nz=np.where(np.abs(s)>0.01)[0];s=s[nz[0]:nz[-1]+1]
        n=round((len(s)/SR+0.18)*FPS);a=np.zeros(int(n*SR/FPS));a[:len(s)]=s[:len(a)]
        scenes.append((name,cap,n,len(s)/SR));audio.append(a)
        print(name,round(len(s)/SR,2))
    return scenes,np.concatenate(audio)
def ease(u): u=max(0,min(1,u));return u*u*(3-2*u)
def bank(g,x,y,s,rot=0,label=None,sub=None,c="3d4670",lc="ffe14d"):
    g.save();g.translate(x,y);g.rotate(rot);g.scale(s,s)
    box(g,-250,-390,540,820,90,"000000",.25,False)
    box(g,-270,-420,540,820,90,c);box(g,-225,-375,90,730,45,"ffffff",.14,False)
    box(g,-90,-455,70,45,12,"c9ccd8");box(g,40,-455,100,45,12,"c9ccd8")
    for i in range(4): ell(g,-90+i*60,-310,18,18,"7ee081")
    if label:
        box(g,-215,-140,430,330,36,"fffaf0")
        text(g,label,0,45,150 if len(label)<5 else 112,"1d1b2e",False)
        if sub: text(g,sub,0,140,66,"c2416b",False)
    else:
        g.move_to(30,-160);g.line_to(-90,40);g.line_to(-5,40);g.line_to(-35,210);g.line_to(95,-10);g.line_to(10,-10);g.close_path();fill(g,lc)
    g.restore()
def plane(g,x,y,s,rot=0,c="ffffff"):
    g.save();g.translate(x,y);g.rotate(rot);g.scale(s,s)
    for pts in (((-20,0),(-110,-210),(-30,-210),(110,0)),((-20,0),(-110,210),(-30,210),(110,0)),((-190,0),(-250,-90),(-205,-90),(-120,0)),((-190,0),(-250,90),(-205,90),(-120,0))):
        g.move_to(*pts[0])
        for p in pts[1:]: g.line_to(*p)
        g.close_path();fill(g,"c9ccd8")
    box(g,-240,-48,480,96,48,c)
    for i in range(6): ell(g,-90+i*45,-6,11,11,"4da6ff")
    g.restore()
def ban(g,x,y,r,a=1):
    for w,c in ((r*.24,"1d1b2e"),(r*.17,"ff3b3b")):
        g.new_path();g.arc(x,y,r,0,2*math.pi);g.set_source_rgba(*col(c,a));g.set_line_width(w);g.stroke()
        stroke(g,[(x-r*.7,y-r*.7),(x+r*.7,y+r*.7)],c,w,a)
def tick(g,x,y,s):
    ell(g,x,y,95*s,95*s,"2fbf71");stroke(g,[(x-45*s,y),(x-10*s,y+38*s),(x+50*s,y-35*s)],"ffffff",24*s)
def rays(g,x,y,t,c="ffffff"):
    for i in range(14):
        a=i*math.pi/7+t*.4;g.move_to(x,y);g.line_to(x+1700*math.cos(a),y+1700*math.sin(a));g.line_to(x+1700*math.cos(a+.2),y+1700*math.sin(a+.2));g.close_path();fill(g,c,.08,False)
def pill(g,s,y,size=44): 
    box(g,150,y-52,780,76,38,"000000",.45,False);text(g,s,540,y,size,"ffffff",False)
def draw(g,name,t,d):
    p=t/d
    if name=="hook":
        bg(g,"c01f3a","ff8a3d");rays(g,540,960,t)
        plane(g,-150+t*900,590,.9,-.06)
        sh=math.sin(t*30)*14*(1-min(1,p))
        bank(g,540+sh,1020,1.02+.05*math.sin(t*8),.07*math.sin(t*9))
        ban(g,540,1020,int(330+260*max(0,.3-t)))
        text(g,"POWER BANK",540,290,130,"ffffff");text(g,"BANNED?",540,450,170,"ffe14d")
    elif name=="one":
        bg(g,"1b2a6b","5566c4");rays(g,540,960,t)
        if p<.5:
            bank(g,540,1000,1.05,.05*math.sin(t*8),"??",None)
            gx=430+200*math.sin(t*4)
            stroke(g,[(gx+120,1110),(gx+260,1280)],"1d1b2e",60);ell(g,gx,1000,180,180,"9be8ff",.35)
            text(g,"ONE NUMBER",540,340,140,"ffe14d")
        else:
            x=200+680*ease((p-.5)*2)
            plane(g,x,760-260*ease((p-.5)*2),1.3,-.3)
            bank(g,540,1120,.65,.1*math.sin(t*10),"??")
            text(g,"FLY OR NOT?",540,340,130,"ffffff")
    elif name=="jan":
        bg(g,"134e5e","71b280");rays(g,540,900,t)
        u=ease(p*3)
        g.save();g.translate(540,880);g.scale(.5+.5*u,.5+.5*u);g.rotate(.03*math.sin(t*7))
        box(g,-330,-370,660,720,50,"fffaf0");box(g,-330,-370,660,200,50,"e0463e")
        if p<.55:
            text(g,"JANUARY",0,-230,110,"ffffff",False);text(g,"1",0,190,380,"1d1b2e",False);text(g,"2027",0,310,90,"c2416b",False)
        else:
            text(g,"IATA RULES",0,-230,90,"ffffff",False)
            for i in range(4): box(g,-250,-90+i*100,500*min(1,(p-.55)*6-i*.2) if (p-.55)*6>i*.2+.1 else 40,36,18,"9aa0b8",line=False)
            tick(g,200,240,1)
        g.restore()
        plane(g,-200+t*520,1340,.6)
        text(g,"NEW RULE",540,320,150,"ffe14d");pill(g,"Airline industry (IATA) rules",430)
    elif name=="flip":
        bg(g,"5a2a6e","e08a5b")
        if p<.5:
            sx=math.cos(ease(p*2)*math.pi)
            g.save();g.translate(540,960);g.scale(max(.03,abs(sx)),1);bank(g,0,0,1.15,0,None if sx>0 else "",None);g.restore()
            text(g,"FLIP IT OVER",540,320,130,"ffffff")
        else:
            z=1.15+.35*ease((p-.5)*2.5)
            bank(g,540,990,z,.02*math.sin(t*9),"Wh","watt-hours")
            stroke(g,[(540,1400+20*math.sin(t*12)),(540,1300+20*math.sin(t*12))],"ffe14d",40)
            text(g,"FIND  Wh",540,320,150,"ffe14d")
    elif name=="over":
        if p<.3:
            bg(g,"14532d","2f9e73");rays(g,540,960,t)
            v=int(20+81*ease(p/.3))
            bank(g,540,1000,1.1,0,str(v),"Wh")
            text(g,"MORE THAN",540,250,110,"ffffff");text(g,"100 Wh?",540,400,160,"ffe14d")
        elif p<.68:
            bg(g,"7a0c1e","d62839");rays(g,540,960,t)
            bank(g,540+math.sin(t*40)*10*max(0,.5-p),1000,1.1,0,"101","Wh")
            k=ease((p-.3)*9);ban(g,540,1000,int(420+300*(1-k)),k)
            text(g,"BANNED",540,380,220,"ffe14d")
        else:
            bg(g,"2b2d42","8d99ae")
            u=ease((p-.68)*5)
            box(g,250,800,580,520,90,"c2556b");g.new_path();g.arc(540,800,170,math.pi,2*math.pi);g.set_source_rgba(*col("1d1b2e"));g.set_line_width(46);g.stroke()
            bank(g,540,520+420*u,.42,.2*math.sin(t*8),"101","Wh")
            ban(g,540,1060,230,u)
            text(g,"HAND BAG: NO",540,330,120,"ffffff")
        pill(g,"IATA rule from 1 Jan 2027",1440)
    elif name=="mah":
        bg(g,"0f3d4c","3a8f9e");rays(g,540,960,t)
        if p<.45:
            bank(g,540,1000,1.1,.04*math.sin(t*9),"mAh")
            text(g,"ONLY mAh?",540,330,150,"ffffff")
        else:
            v=int(27000*ease((p-.45)*3))
            bank(g,540,1000,1.1,0,f"{v:,}","mAh")
            text(g,"ABOUT 27,000",540,300,120,"ffe14d");pill(g,"at 3.7 volts = 100 Wh",420,48)
    else:
        bg(g,"c01f3a","ff8a3d");rays(g,540,960,t)
        if p<.6:
            for i,x in enumerate((310,770)):
                u=ease((p-i*.12)*6)
                bank(g,x,1000+600*(1-u),.62,(-.06 if i==0 else .06)+.03*math.sin(t*8))
            if p>.25: tick(g,540,1320,1)
            text(g,"MAX 2",540,340,210,"ffe14d")
        else:
            u=ease((p-.6)*3)
            bank(g,540,1020,.62+.4*u,.07*math.sin(t*9));ban(g,540,1020,330,u)
            plane(g,-300+360*u,590,.9,-.06)
            text(g,"BEFORE YOU PACK",540,340,100,"ffffff")
scenes,a=voice()
surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H)
print("seconds",len(a)/SR)
if sys.argv[1]=="stills":
    from PIL import Image
    sheet=Image.new("RGB",(360*8,640*2))
    for row,fr in enumerate((.25,.85)):
        for k,sc in enumerate(scenes):
            frame(sc,int(sc[2]*fr),surf);surf.write_to_png("s.png");sheet.paste(Image.open("s.png").resize((360,640)),(k*360,row*640))
    frame(scenes[0],0,surf);surf.write_to_png("s.png");sheet.paste(Image.open("s.png").resize((360,640)),(2520,0))
    sheet.save("sheet.jpg");sys.exit()
exec("rng="+tail.split("rng=",1)[1].replace("Chocolate_Accident_Short.mp4","Power_Bank_Rule_Short.mp4"))
