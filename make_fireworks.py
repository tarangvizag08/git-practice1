# Trending date explainer: what gives New Year fireworks their colours.
# Sources: pbs.org/wgbh/nova/article/fireworks-chemistry-colors ; theconversation.com/red-white-but-rarely-blue-the-science-of-fireworks-colors-explained-119284
src=open("make.py").read()
head,tail=src.split("scenes,a=voice()")
exec(head)
S=[("hook","Your fireworks are glowing metal.","Your fireworks are glowing metal."),
("promise","And one color is really hard to make.","And one color is really hard to make."),
("red","Red is strontium.","Red is strontium."),
("green","Green is barium.","Green is barium."),
("yellow","Yellow is sodium, the metal in table salt.","Yellow is sodium, the metal in table salt."),
("how","Heat kicks electrons up. Falling back, they release light.","Heat kicks electrons up. Falling back, they release light."),
("blue","The hard one? Blue. It takes copper.","The hard one? Blue. It takes copper."),
("why","Too hot, and the blue washes out.","Too hot, and the blue washes out."),
("end","So when the sky lights up, remember,","So when the sky lights up, remember,")]
def voice():
    k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin");scenes=[];audio=[]
    for name,say,cap in S:
        s,sr=k.create(say,voice="am_michael",speed=1.27 if name=="hook" else 0.98,lang="en-us")
        nz_=np.where(np.abs(s)>0.01)[0];s=s[nz_[0]:nz_[-1]+1]
        n=round((len(s)/SR+(0.45 if name in ("red","green") else 0.18))*FPS);a=np.zeros(int(n*SR/FPS));a[:len(s)]=s[:len(a)]
        scenes.append((name,cap,n,len(s)/SR));audio.append(a)
        print(name,round(len(s)/SR,2))
    return scenes,np.concatenate(audio)
def ease(u): u=max(0,min(1,u));return u*u*(3-2*u)
def rays(g,x,y,t,c="ffffff"):
    for i in range(14):
        a=i*math.pi/7+t*.5;g.move_to(x,y);g.line_to(x+1700*math.cos(a),y+1700*math.sin(a));g.line_to(x+1700*math.cos(a+.2),y+1700*math.sin(a+.2));g.close_path();fill(g,c,.08,False)
def burst(g,x,y,R,c,u,seed=1,n=46):
    u=u%1;r=R*(1-(1-u)**3);a=1 if u<.6 else max(0,(1-u)/.4);rnd=random.Random(seed)
    g.new_path();ell(g,x,y,r*.7+20,r*.7+20,c,.10*a,False)
    for i in range(n):
        q=i*2*math.pi/n+rnd.uniform(-.06,.06);k=rnd.uniform(.72,1.05) if i%2 else rnd.uniform(.45,.62)
        px,py=x+r*k*math.cos(q),y+r*k*math.sin(q)+90*u*u
        stroke(g,[(x+r*k*.68*math.cos(q),y+r*k*.68*math.sin(q)+60*u*u),(px,py)],c,9,a*.8)
        g.new_path();ell(g,px,py,11,11,c,a,False);ell(g,px,py,4,4,"ffffff",a,False)
def sky(g,t):
    bg(g,"050a24","1a2660");rnd=random.Random(2)
    for i in range(90):
        x,y=rnd.uniform(0,W),rnd.uniform(0,1300);ell(g,x,y,3,3,"ffffff",.3+.3*math.sin(t*3+i),False)
    x=-20
    while x<W:
        w=rnd.uniform(80,170);h=rnd.uniform(120,330);box(g,x,1760-h,w,h+200,6,"0b0d1f",1,False)
        for j in range(12): box(g,x+14+(j%3)*(w-40)/3,1780-h+(j//3)*48,16,22,2,"ffd978",.55,False)
        x+=w+8
def jar(g,x,y,sym,name,c,u):
    g.save();g.translate(x,y);s=.6+.4*ease(u);g.scale(s,s)
    box(g,-190,-190,380,380,60,c);text(g,sym,0,55,190,"ffffff");text(g,name,0,150,56,"ffffff");g.restore()
def atom(g,x,y,t,p):
    ell(g,x,y,70,70,"ff8a3d")
    for r in (170,300):
        g.new_path();g.arc(x,y,r,0,7);g.set_source_rgba(1,1,1,.55);g.set_line_width(7);g.stroke()
    q=(p*2)%1
    r=170+130*ease(q*3) if q<.55 else 300-130*ease((q-.55)*5)
    a=t*3.2;ex,ey=x+r*math.cos(a),y+r*math.sin(a);ell(g,ex,ey,36,36,"6fe3ff")
    if q>.6:
        v=(q-.6)/.4
        for i in range(12):
            b=i*math.pi/6;stroke(g,[(x+(190+v*200)*math.cos(b),y+(190+v*200)*math.sin(b)),(x+(250+v*260)*math.cos(b),y+(250+v*260)*math.sin(b))],"ffe14d",16,1-v*.6)
def draw(g,name,t,d):
    p=t/d;sky(g,t)
    if name=="hook":
        burst(g,540,900,520,"ff4d5e",.3+t*.3,1,60);burst(g,240,640,260,"5dff8a",.45+t*.4,2);burst(g,850,1190,260,"ffd23f",.25+t*.45,3)
        text(g,"YOUR FIREWORKS",540,300,112,"ffffff");text(g,"= METAL",540,460,160,"ffe14d")
    elif name=="promise":
        burst(g,290,730,300,"ff4d5e",.2+t*.6,4);burst(g,790,730,300,"5dff8a",.35+t*.55,5);burst(g,540,1150,330,"ffd23f",.1+t*.6,6)
        if p>.4:
            box(g,340,720,400,400,80,"2f6bff");text(g,"?",540,1020,300,"ffffff")
        text(g,"ONE COLOR",540,320,140,"ffffff");text(g,"IS HARD",540,470,150,"6fb4ff")
    elif name in ("red","green","yellow"):
        c,sym,nm,word={"red":("ff4d5e","Sr","STRONTIUM","RED"),"green":("35c96a","Ba","BARIUM","GREEN"),"yellow":("e0a800","Na","SODIUM","YELLOW")}[name]
        burst(g,540,800,500,c,.22+p*.6,7);burst(g,200,1250,200,c,.1+t*.9,8);burst(g,890,450,200,c,.5+t*.9,9)
        if p>.12: jar(g,540,1100,sym,nm,c,(p-.12)*4)
        text(g,word,540,330,200,c)
        if name=="yellow" and p>.55:
            box(g,790,1010,190,280,40,"e8e8f0");box(g,810,950,150,80,30,"9aa0b8");text(g,"SALT",885,1180,56,"1d1b2e",False)
    elif name=="how":
        atom(g,540,880,t,p)
        k=(p*2)%1
        text(g,"HEAT UP" if k<.55 else "LIGHT OUT",540,360,140,"ffffff" if k<.55 else "ffe14d")
    elif name=="blue":
        if p<.45:
            box(g,340,700,400,400,80,"2f6bff");text(g,"?",540,1000+20*math.sin(t*12),300,"ffffff")
        else:
            burst(g,540,820,520,"3f7bff",.22+(p-.45),10,60);jar(g,540,1100,"Cu","COPPER","2f6bff",(p-.45)*4)
            text(g,"BLUE",540,330,220,"6fb4ff")
    elif name=="why":
        m=ease((p-.2)*1.6)
        c="%02x%02x%02x"%(int(63+m*185),int(123+m*125),255)
        burst(g,540,820,480,c,.25+p*.4,10,60)
        box(g,200,1180,680,70,35,"ffffff");box(g,200,1180,200+480*m,70,35,"ff5d3d")
        text(g,"HEAT",540,1340,80,"ffffff")
        text(g,"TOO HOT?",540,330,150,"ffffff");text(g,"WASHED OUT" if m>.6 else "BLUE",540,480,120,"6fb4ff")
    else:
        u=ease(p)
        burst(g,540,900,520,"ff4d5e",.05+.25*u,1,60);burst(g,240,640,260,"5dff8a",.2+.25*u,2);burst(g,850,1190,260,"ffd23f",.05+.2*u,3)
        text(g,"LOOK UP",540,340,130,"ffffff")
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
exec("rng="+tail.split("rng=",1)[1].replace("Chocolate_Accident_Short.mp4","Fireworks_Colors_Short.mp4"))
