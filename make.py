import math,random,subprocess,sys,numpy as np,soundfile as sf,cairocffi as cairo
from kokoro_onnx import Kokoro
W,H,FPS,SR=1080,1920,30,24000
LINES=[("hook","A melted chocolate bar changed your kitchen forever."),
("radar","In 1945, Percy Spencer, an engineer who never even finished school, was working on radar."),
("melt","Suddenly, the chocolate in his pocket turned into goo."),
("curious","Most people would just clean their pants. Spencer got curious."),
("pop","He put popcorn near the magnetron, the tube that powers radar. And it started popping!"),
("egg","Next, he tried an egg. It exploded, right in his coworker's face."),
("water","The secret? Invisible microwaves were making the water inside food move, and that made heat."),
("oven","By 1947, the first microwave oven was on sale. It was taller than most people, and weighed about 340 kilos!"),
("end","So the next time you heat your food, thank one curious engineer. Follow for more!")]
def voice():
    k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin");scenes=[];audio=[];t=0
    for name,text in LINES:
        s,sr=k.create(text,voice="am_michael",speed=1.08,lang="en-us")
        nz=np.where(np.abs(s)>0.01)[0];s=s[nz[0]:nz[-1]+1]
        n=round((len(s)/SR+0.3)*FPS);a=np.zeros(int(n*SR/FPS));a[:len(s)]=s[:len(a)]
        scenes.append((name,text,n,len(s)/SR));audio.append(a)
    return scenes,np.concatenate(audio)
def col(c,a=1): return (int(c[0:2],16)/255,int(c[2:4],16)/255,int(c[4:6],16)/255,a)
def fill(g,c,a=1,line=True):
    g.set_source_rgba(*col(c,a))
    if line:
        g.fill_preserve();g.set_source_rgba(*col("1d1b2e",a));g.set_line_width(7);g.stroke()
    else: g.fill()
def ell(g,x,y,rx,ry,c,a=1,line=True):
    g.save();g.translate(x,y);g.scale(max(rx,1),max(ry,1));g.new_sub_path();g.arc(0,0,1,0,2*math.pi);g.restore();fill(g,c,a,line)
def box(g,x,y,w,h,r,c,a=1,line=True):
    g.new_sub_path()
    for cx,cy,a0 in ((x+w-r,y+r,-90),(x+w-r,y+h-r,0),(x+r,y+h-r,90),(x+r,y+r,180)):
        g.arc(cx,cy,r,math.radians(a0),math.radians(a0+90))
    g.close_path();fill(g,c,a,line)
def stroke(g,pts,c,w,a=1):
    g.set_source_rgba(*col(c,a));g.set_line_width(w);g.set_line_cap(1);g.set_line_join(1)
    g.move_to(*pts[0])
    for p in pts[1:]: g.line_to(*p)
    g.stroke()
def text(g,s,x,y,size,c="ffffff",outline=True,a=1):
    g.select_font_face("Poppins",0,1);g.set_font_size(size);e=g.text_extents(s)
    g.move_to(x-e[2]/2-e[0],y);g.text_path(s)
    if outline:
        g.set_source_rgba(*col("1d1b2e",a));g.set_line_width(size*0.2);g.set_line_join(1);g.stroke_preserve()
    g.set_source_rgba(*col(c,a));g.fill()
def bg(g,top,bot,floor=None):
    gr=cairo.LinearGradient(0,0,0,H);gr.add_color_stop_rgba(0,*col(top));gr.add_color_stop_rgba(1,*col(bot))
    g.set_source(gr);g.paint()
    if floor: box(g,-20,1420,W+40,520,4,floor)
def person(g,x,y,t,s=1,shirt="3f7cd6",mood="ok",arm="down",choco=0):
    g.save();g.translate(x,y+math.sin(t*3)*6);g.scale(s,s)
    for d in (-70,70): box(g,d-40,200,80,230,30,"353a5c");ell(g,d+(d>0)*20-10,435,65,30,"1d1b2e")
    box(g,-140,-90,280,320,80,shirt)
    for d in (-1,1):
        end=(d*205,130)
        if arm=="up" and d==1: end=(225,-200)
        if arm=="hold" and d==1: end=(260,0)
        stroke(g,[(d*115,-30),end],"1d1b2e",66);stroke(g,[(d*115,-30),end],shirt,52);ell(g,*end,34,34,"f2b58a")
    box(g,30,0,80,80,10,"2c5aa0")
    if choco:
        box(g,45,-55+choco*25,50,75,8,"6b3a1e")
        if choco>0.2:
            for i,dx in enumerate((48,68,88)):
                L=(choco-0.2)*(120+i*40);stroke(g,[(dx,50),(dx,50+L)],"6b3a1e",18);ell(g,dx,55+L,12,15,"6b3a1e",line=False)
    ell(g,0,-230,160,165,"f2b58a")
    g.save();g.arc(0,-230,165,math.pi,2*math.pi);g.curve_to(110,-330,-60,-290,-165,-230);fill(g,"4a3426");g.restore()
    blink=1 if (t%3.1)>0.12 else 0.12
    big=1.35 if mood=="shock" else 1
    for d in (-58,58):
        ell(g,d,-225,34*big,38*big*blink,"ffffff");ell(g,d+6,-222,13,15*blink,"1d1b2e",line=False)
        stroke(g,[(d-32,-290-(30 if mood=="shock" else 0)),(d+32,-290-(30 if mood=="shock" else (20 if mood=="idea" else 0)))],"1d1b2e",12)
    if mood=="shock": ell(g,0,-135,30,40,"7a2630")
    elif mood=="idea": g.new_path();g.arc(0,-160,55,0,math.pi);g.close_path();fill(g,"7a2630")
    else: g.new_path();g.arc(0,-170,45,0.2,math.pi-0.2);g.set_source_rgba(*col("1d1b2e"));g.set_line_width(10);g.stroke()
    g.restore()
def waves(g,x,y,t,a0=-0.6,a1=0.6,c="ff5d5d",n=5,reach=560):
    for i in range(n):
        p=(t*0.8+i/n)%1;g.new_path();g.arc(x,y,60+p*reach,a0,a1);g.set_source_rgba(*col(c,1-p));g.set_line_width(20);g.stroke()
def magnetron(g,x,y,t):
    box(g,x-110,y+100,220,420,20,"6b708f")
    for i in range(6): box(g,x-130,y-110+i*34,260,22,8,"c9ccd8")
    box(g,x-80,y-170,160,70,20,"d9a441");box(g,x-35,y-230,70,70,20,"c9ccd8")
    ell(g,x,y+200,24,24,"ff5d5d" if int(t*4)%2 else "7a2630")
def popcorn(g,x,y,r):
    for dx,dy in ((-.7,0),(.7,0),(0,-.7),(0,.5)): ell(g,x+dx*r,y+dy*r,r*.75,r*.75,"fff3c4")
def draw(g,name,t,d):
    p=t/d
    if name=="hook":
        bg(g,"ff9d4d","c2416b","6d2e5c")
        for i in range(14):
            a=i*math.pi/7+t*.25;g.move_to(540,880);g.line_to(540+1600*math.cos(a),880+1600*math.sin(a));g.line_to(540+1600*math.cos(a+.2),880+1600*math.sin(a+.2));g.close_path();fill(g,"ffffff",.08,False)
        m=min(1,p*1.2);box(g,360,620,360,520,40,"6b3a1e")
        for i in range(2):
            for j in range(3): box(g,395+i*155,655+j*125,135,105,16,"8a4d28")
        ell(g,540,1180+m*60,120+m*260,30+m*60,"6b3a1e")
        for i,dx in enumerate((390,480,610,690)): box(g,dx-22,1100,44,80+m*(80+i*25),22,"6b3a1e",line=False)
        text(g,"THE CHOCOLATE",540,330,96,"ffe14d");text(g,"ACCIDENT",540,460,128)
    elif name=="radar":
        bg(g,"24356b","4d6fb3","3a3f63")
        ell(g,800,620,190,190,"10351f")
        for r in (60,120): g.new_path();g.arc(800,620,r,0,7);g.set_source_rgba(*col("4dff88",.6));g.set_line_width(4);g.stroke()
        stroke(g,[(800,620),(800+180*math.cos(t*2),620+180*math.sin(t*2))],"4dff88",12)
        ell(g,800+80,560,14,14,"4dff88",.5+.5*math.sin(t*2),False)
        person(g,340,1010,t,1.1,arm="hold")
        magnetron(g,820,1060,t)
        text(g,"1945",290,400,170,"ffe14d")
    elif name=="melt":
        bg(g,"5a2a6e","c2556b","4a2450")
        magnetron(g,900,1000,t);waves(g,880,940,t,math.pi-.6,math.pi+.5)
        person(g,430,960,t,1.35,mood="shock" if p>.45 else "ok",choco=min(1,p*1.4))
    elif name=="curious":
        bg(g,"1f7a8c","7cc6b5","2d5f5d")
        person(g,540,1010,t,1.3,mood="idea" if p>.55 else "ok",arm="up" if p>.55 else "down",choco=1)
        if p>.55:
            s=min(1,(p-.55)*8)
            for i in range(10):
                a=i*math.pi/5;stroke(g,[(540+150*math.cos(a),360+150*math.sin(a)),(540+(150+80*s)*math.cos(a),360+(150+80*s)*math.sin(a))],"ffe14d",18)
            ell(g,540,360,115*s,115*s,"ffe14d");box(g,490,460,100,80,20,"c9ccd8")
        else: text(g,"?",540,460,260,"ffe14d")
    elif name=="pop":
        bg(g,"b3432b","f29e4c","7a3b2e")
        magnetron(g,200,1000,t);waves(g,220,930,t,c="fff3c4")
        box(g,640,1180,300,260,30,"e8e8f0")
        for i in range(3): box(g,670+i*95,1185,45,250,8,"e0463e",line=False)
        rnd=random.Random(3)
        for i in range(34):
            born=.35+i*.017; x=790+rnd.uniform(-130,130);vx=rnd.uniform(-260,200);vy=rnd.uniform(500,1100);r=rnd.uniform(28,48)
            if p<born: popcorn(g,x,1170,14);continue
            u=t-born*d;popcorn(g,x+vx*u,min(1470-r,1170-vy*u+900*u*u),r)
        if p>.55: text(g,"POP!",540+random.Random(int(t*6)).randint(-200,200),520,170,"ffe14d")
    elif name=="egg":
        bg(g,"3b3b77","8a6fc1","4b3d70")
        boom=p>.55
        person(g,720,1010,t,1.15,shirt="4fa36b",mood="shock" if boom else "ok")
        ell(g,270,1280,190,150,"8d93ab");box(g,180,1090,180,60,25,"8d93ab")
        if not boom:
            ell(g,270+math.sin(t*40)*10*p,1020,75,98,"fff6e5");waves(g,40,1020,t,-.4,.4,reach=200)
        else:
            u=min(1,(p-.55)*4);rnd=random.Random(5)
            for i in range(22):
                a=rnd.uniform(-2.6,.6);L=rnd.uniform(120,480)*u
                ell(g,270+L*math.cos(a),1020+L*math.sin(a),34,28,"ffd23f" if i%3==0 else "fff6e5")
            for dx,dy in ((-70,-260),(60,-195),(5,-330)): ell(g,720+dx*1.15,1010+dy*1.15,45*u,36*u,"ffd23f")
            text(g,"BOOM!",420,520,180,"ffe14d")
    elif name=="water":
        bg(g,"0d1b3e","1f4e79")
        for k in range(3):
            stroke(g,[(x,520+k*400+70*math.sin(x/70-t*9+k)) for x in range(-20,1110,15)],"ff5d5d",16,.6)
        for i in range(8):
            x=260+(i%2)*540+40*math.sin(i*2);y=430+i*135;a=math.sin(t*9+i)*1.4
            for da in (-.9,.9): ell(g,x+105*math.cos(a+da),y+105*math.sin(a+da),45,45,"ffffff")
            ell(g,x,y,82,82,"4da6ff")
            text(g,"O",x,y+28,80,"ffffff",False)
        text(g,"HEAT!",540,1010,150,"ffb02e",a=.6+.4*math.sin(t*6))
    elif name=="oven":
        bg(g,"e8c39e","f6e3c5","9c6b4a")
        box(g,500,520,470,910,35,"9aa0b8");box(g,545,590,380,330,25,"2c2f45");ell(g,735,800,110,45,"e8e8f0");popcorn(g,735,750,40)
        for i in range(3): ell(g,600+i*135,1010,42,42,"e0463e" if i==1 else "c9ccd8")
        for i in range(5): box(g,570,1110+i*55,330,22,10,"6b708f")
        text(g,"RADARANGE",735,575,44,"1d1b2e",False)
        person(g,260,1120,t,.72,shirt="c2556b",mood="shock",arm="up")
        text(g,"~340 KG",540,390,150,"ffe14d")
    else:
        bg(g,"ff7a59","ffc15e","a8503f")
        box(g,600,900,400,290,30,"e8e8f0");box(g,630,935,250,220,18,"ffd978" if int(t*2)%2 else "2c2f45");box(g,620,1190,360,240,12,"6d3b30")
        for i in range(4): ell(g,940,960+i*55,16,16,"6b708f")
        person(g,320,1010,t,1.15,mood="idea",arm="up")
        s=1+.06*math.sin(t*8);g.save();g.translate(540,420);g.scale(s,s);box(g,-260,-95,520,160,80,"e0463e");text(g,"FOLLOW",0,25,100);g.restore()
def captions(g,line,t,sp):
    words=line.split();chunks=[];cur=[]
    for w in words:
        cur.append(w)
        if len(cur)==3 or w[-1] in ".,?!" or len(" ".join(cur))>13: chunks.append(cur);cur=[]
    if cur: chunks.append(cur)
    weight=[sum(len(w)+1+(6 if w[-1] in ".?!" else 3 if w[-1]=="," else 0) for w in c) for c in chunks]
    acc=0
    for c,wt in zip(chunks,weight):
        start=acc/sum(weight)*sp;acc+=wt
        if t<acc/sum(weight)*sp or c is chunks[-1]:
            s=" ".join(c).upper();pop=min(1,.8+(t-start)*2.5);size=92
            g.select_font_face("Poppins",0,1);g.set_font_size(size)
            size=min(size,size*940/g.text_extents(s)[2])
            text(g,s,540,1570,size*pop);return
def frame(sc,i,surf):
    name,line,n,sp=sc;g=cairo.Context(surf);t=i/FPS
    g.save();z=1+.05*i/n;g.translate(540,960);g.scale(z,z);g.translate(-540,-960);draw(g,name,t,n/FPS);g.restore()
    captions(g,line,t,sp);surf.flush()
scenes,a=voice()
surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H)
print("seconds",len(a)/SR)
if sys.argv[1]=="stills":
    from PIL import Image
    sheet=Image.new("RGB",(360*5,640*2))
    for k,sc in enumerate(scenes):
        frame(sc,int(sc[2]*.78),surf);surf.write_to_png("s.png");sheet.paste(Image.open("s.png").resize((360,640)),((k%5)*360,(k//5)*640))
    sheet.save("sheet.jpg");sys.exit()
rng=np.random.default_rng(1);m=np.zeros_like(a);beat=int(SR*.5)
notes=[220,262,330,262,196,247,294,247]
for i in range(len(a)//beat):
    tt=np.arange(beat)/SR;m[i*beat:(i+1)*beat]=np.sin(2*np.pi*notes[i%8]*tt)*np.exp(-tt*6)*.05
sf.write("a.wav",np.clip(a+m,-1,1),SR)
ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgra","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i","a.wav","-af","loudnorm=I=-14:TP=-1.5","-ar","48000","-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-shortest","Chocolate_Accident_Short.mp4"],stdin=subprocess.PIPE)
for sc in scenes:
    for i in range(sc[2]):
        frame(sc,i,surf);ff.stdin.write(bytes(surf.get_data()))
ff.stdin.close();assert ff.wait()==0
