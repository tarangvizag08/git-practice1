# Sky explainer: the Moon, Jupiter and Mars on 26-27 December 2026. Helpers from make.py. All art drawn in code.
src=open("make.py").read()
head,tail=src.split("scenes,a=voice()")
exec(head)
# name, text for the voice, caption
S=[("hook","That is not a star.","That's not a star."),
("jup","Look beside the Moon tonight. That brilliant dot is the planet Jupiter.","Look beside the Moon tonight. That brilliant dot is the planet Jupiter."),
("mars","Lower down, the reddish one is Mars.","Lower down, the reddish one is Mars."),
("far","They look like neighbours. They are nowhere near each other.","They look like neighbours. They're nowhere near each other."),
("moonlight","Light from the Moon reaches you in just over one second.","Light from the Moon reaches you in just over 1 second."),
("juplight","Light from Jupiter takes almost forty minutes. So you see it as it was, back then.","Light from Jupiter takes almost 40 minutes. So you see it as it was back then."),
("twinkle","How do you spot a planet? Stars usually twinkle. Planets mostly shine steady.","How do you spot a planet? Stars usually twinkle. Planets mostly shine steady."),
("why","A star is a tiny point, so our air makes it flicker. A planet is a small disc, so the flicker evens out.","A star is a tiny point, so our air makes it flicker. A planet is a small disc, so the flicker evens out."),
("regulus","Test it on Regulus, a real star, right nearby.","Test it on Regulus, a real star, right nearby."),
("when","So on December twenty sixth or twenty seventh, look east, a few hours after sunset.","On December 26 or 27, look east, a few hours after sunset."),
("next","On the twenty seventh, the Moon sits just above Mars.","On the 27th, the Moon sits just above Mars."),
("feb","And in February, both planets will look even brighter.","And in February, both planets will look even brighter."),
("end","So that bright dot by the Moon?","So that bright dot by the Moon?")]
def voice():
    k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin");scenes=[];audio=[]
    for name,say,cap in S:
        s,sr=k.create(say,voice="am_michael",speed=1.1,lang="en-us")
        nz=np.where(np.abs(s)>0.01)[0];s=s[nz[0]:nz[-1]+1]
        n=round((len(s)/SR+0.22)*FPS);a=np.zeros(int(n*SR/FPS));a[:len(s)]=s[:len(a)]
        scenes.append((name,cap,n,len(s)/SR));audio.append(a)
    return scenes,np.concatenate(audio)
def ease(u): u=max(0,min(1,u));return u*u*(3-2*u)
def glow(g,x,y,r,c,a=.5):
    gr=cairo.RadialGradient(x,y,0,x,y,r);gr.add_color_stop_rgba(0,*col(c,a));gr.add_color_stop_rgba(1,*col(c,0))
    g.set_source(gr);g.arc(x,y,r,0,7);g.fill()
def ball(g,x,y,r,light,mid,dark):
    gr=cairo.RadialGradient(x-r*.35,y-r*.35,r*.1,x,y,r*1.05)
    gr.add_color_stop_rgba(0,*col(light));gr.add_color_stop_rgba(.6,*col(mid));gr.add_color_stop_rgba(1,*col(dark))
    g.set_source(gr);g.new_sub_path();g.arc(x,y,r,0,7);g.fill()
def moon(g,x,y,r):
    glow(g,x,y,r*2.4,"fff4cf",.35);g.save();g.new_sub_path();g.arc(x,y,r,0,7);g.clip()
    ball(g,x,y,r,"fffdf0","e6e2cf","b7b29c")
    for dx,dy,k in ((-.3,-.2,.26),(.15,.25,.2),(-.1,.5,.13),(.38,-.25,.15),(-.55,.25,.1),(.02,-.55,.09)):
        ell(g,x+dx*r,y+dy*r,k*r,k*r*.85,"9d9a8c",.55,False)
    # waning gibbous: thin dark side toward upper right
    g.translate(x,y);g.rotate(-math.pi/4)
    g.new_path();g.arc(0,0,r*1.02,-math.pi/2,math.pi/2);g.save();g.scale(.68,1);g.arc_negative(0,0,r*1.02,math.pi/2,-math.pi/2);g.restore();g.close_path()
    g.set_source_rgba(*col("0c1030",.93));g.fill();g.restore()
def jupiter(g,x,y,r):
    glow(g,x,y,r*2.6,"ffe9b8",.4);g.save();g.new_sub_path();g.arc(x,y,r,0,7);g.clip()
    g.set_source_rgba(*col("e8d3b0"));g.paint()
    for dy,h,c in ((-.72,.18,"b98a63"),(-.34,.2,"a86f4c"),(.14,.24,"b5815a"),(.6,.16,"c29a74")):
        g.rectangle(x-r,y+dy*r,2*r,h*r);g.set_source_rgba(*col(c));g.fill()
    ell(g,x+r*.3,y+r*.34,r*.18,r*.11,"c45a3c",1,False)
    gr=cairo.RadialGradient(x-r*.35,y-r*.35,r*.3,x,y,r*1.1);gr.add_color_stop_rgba(0,0,0,0,0);gr.add_color_stop_rgba(1,0,0,0,.6)
    g.set_source(gr);g.paint();g.restore()
def mars(g,x,y,r):
    glow(g,x,y,r*2.6,"ff7a4d",.4);ball(g,x,y,r,"ffb08a","d9603a","7a2c1c")
    for dx,dy,k in ((-.2,.1,.28),(.35,-.2,.18)): ell(g,x+dx*r,y+dy*r,k*r,k*r*.6,"8a3420",.6,False)
    ell(g,x,y-r*.82,r*.3,r*.11,"ffffff",.85,False)
def star(g,x,y,r,t,tw=True):
    k=1+(.45*math.sin(t*17)*math.sin(t*7.3+1) if tw else 0)
    glow(g,x,y,r*4*k,"bcd4ff",.55)
    for a in range(4):
        u=a*math.pi/2;L=r*(3.2 if a%2 else 2.6)*k
        g.move_to(x+L*math.cos(u),y+L*math.sin(u));g.line_to(x+r*.45*math.cos(u+math.pi/2),y+r*.45*math.sin(u+math.pi/2))
        g.line_to(x+r*.45*math.cos(u-math.pi/2),y+r*.45*math.sin(u-math.pi/2));g.close_path();g.set_source_rgba(*col("e8f0ff"));g.fill()
    ell(g,x,y,r*.7*k,r*.7*k,"ffffff",1,False)
def sky(g,t,town=True):
    bg(g,"050818","17204f")
    rnd=random.Random(7)
    for i in range(130): ell(g,rnd.uniform(0,1080),rnd.uniform(0,1500),2.5,2.5,"ffffff",.25+.4*abs(math.sin(t*3+i)),False)
    if town:
        rnd=random.Random(11);x=-20
        while x<1100:
            w=rnd.randint(90,170);h=rnd.randint(90,300);g.rectangle(x,1450-h,w,h+500);g.set_source_rgba(*col("070a1c"));g.fill()
            for i in range(6):
                if rnd.random()<.6: g.rectangle(x+18+(i%2)*40,1450-h+25+(i//2)*55,20,26);g.set_source_rgba(*col("ffd978",.85));g.fill()
            x+=w+4
MO=(640,640);JU=(400,870);RE=(520,1030);MA=(270,1110)
def pointer(g,x,y,r,t,c="ffe14d"):
    k=(t*1.4)%1
    g.new_sub_path();g.arc(x,y,r+k*55,0,7);g.set_source_rgba(*col(c,1-k));g.set_line_width(9);g.stroke()
    g.new_sub_path();g.arc(x,y,r,0,7);g.set_source_rgba(*col(c));g.set_line_width(8);g.stroke()
def scene_sky(g,t,moonpos=MO,labels=(),twinkle=True):
    sky(g,t);moon(g,*moonpos,130);jupiter(g,*JU,36);star(g,*RE,13,t,twinkle);mars(g,*MA,26)
    for s,(x,y),c,dx,dy in labels: text(g,s,x+dx,y+dy,56,c)
def draw(g,name,t,d):
    p=t/d
    if name in ("hook","end"):
        z=1.0+(.45*ease(p) if name=="hook" else .45*(1-ease(p)))
        g.save();g.translate(*JU);g.scale(z,z);g.translate(-JU[0],-JU[1]);scene_sky(g,t);pointer(g,*JU,80,t);g.restore()
        text(g,"NOT A STAR!",540,300,140,"ffe14d")
        text(g,"LOOK AT THE MOON",540,410,72)
    elif name=="jup":
        u=ease((p-.5)*3);scene_sky(g,t)
        pointer(g,*JU,60,t)
        if u>0:
            jupiter(g,JU[0]+(540-JU[0])*u,JU[1]+(880-JU[1])*u,36+230*u)
        text(g,"JUPITER",540,320,150,"ffd9a0")
    elif name=="mars":
        u=ease((p-.35)*3);scene_sky(g,t);pointer(g,*MA,55,t,"ff7a4d")
        if u>0: mars(g,MA[0]+(720-MA[0])*u,MA[1]+(1180-MA[1])*u,26+130*u)
        text(g,"MARS",540,320,160,"ff8a5c")
    elif name=="far":
        sky(g,t,False);u=ease(p*1.5)
        x0=160
        for i,(nm,X,Y,c) in enumerate((("MOON",300,620,"ffffff"),("MARS",660,880,"ff8a5c"),("JUPITER",860,1170,"ffd9a0"))):
            X2=x0+(X-x0)*u;g.set_dash([14,12]);stroke(g,[(x0,1330),(X2,Y+(1330-Y)*(1-u))],c,5,.7);g.set_dash([])
        ball(g,x0,1330,85,"bfe6ff","3f8fe0","143a6b");text(g,"EARTH",x0+10,1470,52)
        moon(g,x0+(300-x0)*u,1330+(620-1330)*u,70);mars(g,x0+(660-x0)*u,1330+(880-1330)*u,45);jupiter(g,x0+(860-x0)*u,1330+(1170-1330)*u,110)
        text(g,"SAME VIEW,",540,280,100);text(g,"HUGE GAPS",540,400,120,"ffe14d")
        text(g,"not to scale",870,1440,34,"aab4d8",False)
    elif name in ("moonlight","juplight"):
        sky(g,t,False)
        src_=(540,500);ball(g,540,1270,120,"bfe6ff","3f8fe0","143a6b");text(g,"YOU",540,1290,60)
        if name=="moonlight":
            moon(g,*src_,130);u=min(1,p/.8);clock=f"{1.3*u:.1f} sec"
        else:
            jupiter(g,*src_,150);u=min(1,p/.75);clock=f"{int(39*u)} min"
        g.set_dash([20,18]);stroke(g,[(540,680),(540,1130)],"ffe14d",6,.5);g.set_dash([])
        y=680+450*u;glow(g,540,y,90,"ffe14d",.9);ell(g,540,y,20,20,"ffffff",1,False)
        text(g,clock,820,940,90,"ffe14d")
        text(g,"MOONLIGHT" if name=="moonlight" else "JUPITER LIGHT",540,270,100)
    elif name=="twinkle":
        sky(g,t);star(g,290,780,34,t,True);jupiter(g,790,780,70)
        text(g,"STAR",290,1010,80,"bcd4ff");text(g,"twinkles",290,1090,52)
        text(g,"PLANET",790,1010,80,"ffd9a0");text(g,"steady",790,1090,52)
        text(g,"SPOT THE PLANET",540,330,90,"ffe14d")
    elif name=="why":
        sky(g,t,False)
        box(g,0,850,1080,230,2,"4d86d9",.3,False);text(g,"EARTH'S AIR",540,985,60,"bfe0ff")
        star(g,290,520,18,t,False);jupiter(g,790,520,85)
        for x,n,c in ((290,1,"bcd4ff"),(790,5,"ffd9a0")):
            for i in range(n):
                off=(i-(n-1)/2)*34
                pts=[(x+off+(math.sin(y/40-t*12+i*1.7)*22 if 850<y<1080 else 0),y) for y in range(640,1290,14)]
                stroke(g,pts,c,8,.85)
        for x in (290,790): ball(g,x,1340,55,"ffffff","cfd8ff","6b78b0")
        k=1+.4*math.sin(t*17)*math.sin(t*7)
        text(g,"FLICKER" if p>.0 else "",290,1460,int(56*k),"bcd4ff")
        if p>.55: text(g,"EVENS OUT",790,1460,56,"ffd9a0")
        text(g,"POINT",290,330,80);text(g,"DISC",790,330,80)
    elif name=="regulus":
        scene_sky(g,t);pointer(g,*RE,60,t,"bcd4ff");pointer(g,*JU,60,t)
        text(g,"REGULUS: STAR",710,1150,54,"bcd4ff");text(g,"PLANET",205,800,54,"ffd9a0")
        text(g,"COMPARE!",540,320,130,"ffe14d")
    elif name=="when":
        scene_sky(g,t)
        text(g,"DEC 26 & 27",540,270,120,"ffe14d");text(g,"LOOK EAST",540,390,100)
        text(g,"sketch, positions approximate",540,470,34,"aab4d8",False)
    elif name=="next":
        u=ease(p*1.8);mp=(MO[0]+(MA[0]+20-MO[0])*u,MO[1]+(860-MO[1])*u)
        sky(g,t);jupiter(g,620,780,36);star(g,560,1010,13,t);mars(g,MA[0],1110,30);moon(g,mp[0],mp[1],120)
        pointer(g,MA[0],1110,60,t,"ff7a4d");text(g,"MARS",MA[0],1240,56,"ff8a5c")
        text(g,"DEC 27",540,320,140,"ffe14d")
        text(g,"sketch, positions approximate",540,470,34,"aab4d8",False)
    elif name=="feb":
        sky(g,t);u=ease(p*1.3)
        jupiter(g,340,850,90+90*u);mars(g,780,850,60+70*u)
        text(g,"JUPITER",340,1150,70,"ffd9a0");text(g,"MARS",780,1150,70,"ff8a5c")
        text(g,"FEBRUARY 2027",540,320,110,"ffe14d");text(g,"even brighter",540,430,70)
        text(g,"sizes not to scale",540,1300,34,"aab4d8",False)
scenes,a=voice()
surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H)
print("seconds",len(a)/SR)
if sys.argv[1]=="stills":
    from PIL import Image
    sheet=Image.new("RGB",(360*7,640*2))
    for k,sc in enumerate(scenes):
        frame(sc,int(sc[2]*.82),surf);surf.write_to_png("s.png");sheet.paste(Image.open("s.png").resize((360,640)),((k%7)*360,(k//7)*640))
    frame(scenes[0],0,surf);surf.write_to_png("s.png");sheet.paste(Image.open("s.png").resize((360,640)),(6*360,640))
    sheet.save("sheet.jpg");sys.exit()
exec("rng="+tail.split("rng=",1)[1].replace("Chocolate_Accident_Short.mp4","Moon_Jupiter_Short.mp4"))
