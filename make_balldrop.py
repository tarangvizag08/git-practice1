# Why a ball drops on New Year's Eve: time balls for ships -> Times Square 1907.
# Sources: smithsonianmag.com (first-ever Times Square ball drop) ; timessquarenyc.org/nye ball history ;
# rmg.co.uk/royal-observatory/attractions/greenwich-time-ball ; abc7ny.com 2027 ball unveiling (28 Dec 2026)
src=open("make.py").read()
head,tail=src.split("scenes,a=voice()")
exec(head)
S=[("hook","Your countdown started with sailors.","Your countdown started with sailors."),
("ship","Ships needed the exact time, to work out where they were.","Ships needed the exact time to work out where they were."),
("pole","So in eighteen thirty three, Greenwich, in London, put a big ball on a pole.","So in 1833, Greenwich in London put a big ball on a pole."),
("drop","At one P M every day, it dropped, and ships' captains set their clocks.","At 1 PM every day it dropped, and captains set their clocks."),
("ny","In nineteen oh seven, the boss of the New York Times wanted a New Year show.","In 1907, the boss of the New York Times wanted a New Year show."),
("iron","So he dropped a ball. Iron and wood, seven hundred pounds, one hundred light bulbs.","So he dropped a ball: iron and wood, 700 pounds, 100 light bulbs."),
("now","This Thursday night, a crystal ball drops in Times Square again.","This Thursday night, a crystal ball drops in Times Square again."),
("end","And that is why","And that is why")]
def voice():
    k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin");scenes=[];audio=[]
    for name,say,cap in S:
        s,sr=k.create(say,voice="am_michael",speed=1.16 if name=="hook" else 1.12,lang="en-us")
        nz_=np.where(np.abs(s)>0.01)[0];s=s[nz_[0]:nz_[-1]+1]
        n=round((len(s)/SR+(0.08 if name=="end" else 0.2))*FPS);a=np.zeros(int(n*SR/FPS));a[:len(s)]=s[:len(a)]
        scenes.append((name,cap,n,len(s)/SR));audio.append(a)
        print(name,round(len(s)/SR,2))
    return scenes,np.concatenate(audio)
def ease(u): u=max(0,min(1,u));return u*u*(3-2*u)
def rays(g,x,y,t,c="ffffff"):
    for i in range(14):
        a=i*math.pi/7+t*.5;g.move_to(x,y);g.line_to(x+1700*math.cos(a),y+1700*math.sin(a));g.line_to(x+1700*math.cos(a+.2),y+1700*math.sin(a+.2));g.close_path();fill(g,c,.08,False)
def stars(g,t,n=50):
    r=random.Random(4)
    for i in range(n):
        ell(g,r.uniform(20,1060),r.uniform(20,1200),5,5,"ffffff",.4+.6*abs(math.sin(t*3+i)),False)
def ball(g,x,y,r,t,crystal=True,c="d9a441"):
    ell(g,x,y,r,r,"bfe6ff" if crystal else c)
    if crystal:
        cols=("ffffff","ff7ac8","7ab8ff","ffe14d","8affc1")
        for j in range(-3,4):
            yy=y+j*r*.26;w=math.sqrt(max(0,r*r-(j*r*.26)**2))
            for i in range(9):
                a=(i/9+t*.12+j*.05)%1;q=math.pi*a
                ell(g,x-w*math.cos(q)*.9,yy,r*.08*(.4+math.sin(q)),r*.09,cols[(i+j+int(t*8))%5],1,False)
    else:
        for k in (.35,.7):
            g.save();g.translate(x,y);g.scale(k,1);g.new_sub_path();g.arc(0,0,r,0,2*math.pi);g.restore();g.set_source_rgba(*col("1d1b2e"));g.set_line_width(7);g.stroke()
        stroke(g,[(x-r,y),(x+r,y)],"1d1b2e",9)
    ell(g,x-r*.35,y-r*.4,r*.18,r*.13,"ffffff",.8,False)
def pole(g,x,top,bot):
    box(g,x-14,top,28,bot-top,10,"c9ccd8");ell(g,x,top,30,30,"ffe14d")
def clock(g,x,y,r,h,m):
    ell(g,x,y,r,r,"fffaf0")
    for i in range(12):
        a=i*math.pi/6;stroke(g,[(x+r*.78*math.cos(a),y+r*.78*math.sin(a)),(x+r*.9*math.cos(a),y+r*.9*math.sin(a))],"1d1b2e",9)
    for ang,L,w in ((h/12*2*math.pi,.5,20),(m/60*2*math.pi,.72,13)):
        stroke(g,[(x,y),(x+r*L*math.sin(ang),y-r*L*math.cos(ang))],"1d1b2e",w)
    ell(g,x,y,18,18,"e0463e")
def sea(g,t,y0=1240):
    for k,c in enumerate(("2b6f9e","1f5a85","174566")):
        y=y0+k*90;g.move_to(-40,2000);g.line_to(-40,y)
        for x in range(-40,1140,30): g.line_to(x,y+22*math.sin(x/90+t*(3+k)+k*2))
        g.line_to(1140,2000);g.close_path();fill(g,c)
def ship(g,x,y,s,t):
    g.save();g.translate(x,y+14*math.sin(t*4));g.rotate(.05*math.sin(t*3));g.scale(s,s)
    stroke(g,[(0,0),(0,-380)],"6b4a2e",22);stroke(g,[(-170,0),(-170,-280)],"6b4a2e",18)
    for mx,top,w in ((0,-370,150),(0,-220,180),(-170,-270,110),(-170,-150,130)):
        g.move_to(mx-w*.7,top);g.curve_to(mx-w*.2,top+25,mx+w*.4,top+25,mx+w*.7,top)
        g.curve_to(mx+w,top+60,mx+w,top+90,mx+w*.7,top+125);g.curve_to(mx+w*.2,top+105,mx-w*.3,top+105,mx-w*.7,top+125);g.close_path();fill(g,"fff3dc")
    g.move_to(-330,0);g.line_to(300,0);g.curve_to(270,110,200,150,120,150);g.line_to(-220,150);g.curve_to(-280,120,-320,60,-330,0);g.close_path();fill(g,"8a4d28")
    g.restore()
def city(g,t,base=1420):
    r=random.Random(9);x=-20
    while x<1100:
        w=r.randint(110,180);h=r.randint(220,620)
        box(g,x,base-h,w,h+500,8,"1d1b2e",1,False)
        for yy in range(base-h+30,base,70):
            for xx in range(int(x)+20,int(x+w)-30,45):
                if r.random()<.6: box(g,xx,yy,22,34,3,"ffd978",.9 if (int(t*4)+xx)%7 else .4,False)
        x+=w+8
def confetti(g,t,n=60):
    r=random.Random(7)
    for i in range(n):
        x=r.uniform(20,1060)+20*math.sin(t*4+i);y=(r.uniform(0,1600)+t*420*r.uniform(.6,1.4))%1600
        box(g,x,y,18,30,4,("ffe14d","ff7ac8","4da6ff","7ee081")[i%4],1,False)
def draw(g,name,t,d):
    p=t/d
    if name=="hook":
        bg(g,"0b1233","3b2a78");rays(g,540,800,t*2);city(g,t,1500)
        pole(g,540,540,1500);ball(g,540,660+380*((t*.45)%1),190,t)
        text(g,"SAILORS",540,270,150,"ffffff");text(g,"STARTED THIS?",540,420,112,"ffe14d")
    elif name=="ship":
        bg(g,"5aa7e0","f6d7a7");ell(g,850,330,110,110,"ffd23f");sea(g,t,1220)
        ship(g,330+300*ease(p),1180,1,t)
        u=ease((p-.45)*4)
        if u>0:
            clock(g,780,700,150*u,11+p*2,(t*40)%60);text(g,"?",250+10*math.sin(t*9),700,260,"e0463e")
        text(g,"WHERE AM I?",540,480,120,"ffffff")
    elif name=="pole":
        bg(g,"7ec8e3","ffe3b0","5f8f4e")
        box(g,240,1010,600,420,20,"b9573f")
        for i in range(4): box(g,290+i*135,1100,80,130,40,"8ecbff")
        g.move_to(210,1020);g.line_to(540,850);g.line_to(870,1020);g.close_path();fill(g,"6b3a1e")
        pole(g,540,470,880);ball(g,540,860-260*ease(p/.8),105,t,False,"e0463e")
        text(g,"1833",540,300,200,"1d1b2e",False);pill_=None
        text(g,"GREENWICH, LONDON",540,420,66,"ffffff")
    elif name=="drop":
        bg(g,"24356b","6f8fd6");sea(g,t,1300);ship(g,790,1270,.55,t)
        fall=ease((p-.3)*6);pole(g,260,520,1330);ball(g,260,640+470*fall,120,t,False,"e0463e")
        clock(g,720,740,250,1 if p>.3 else 12+55/60,0 if p>.3 else 55)
        text(g,"1 PM: DROP!" if p>.3 else "WAIT FOR IT",540,340,110,"ffe14d" if p>.3 else "ffffff")
        if p>.55: text(g,"CLOCKS SET",720,1090,80,"7ee081")
    elif name=="ny":
        bg(g,"2b1b4d","c2556b");stars(g,t,30);city(g,t,1420)
        box(g,420,640,240,900,10,"d9c3a0")
        for yy in range(700,1400,90):
            for i in range(3): box(g,450+i*70,yy,40,55,4,"ffd978",1,False)
        pole(g,540,420,640)
        for i,(x,y,dl) in enumerate(((220,620,0),(860,560,.3),(250,900,.6),(840,860,.85))):
            q=(t*.9+dl)%1
            for j in range(12):
                a=j*math.pi/6;stroke(g,[(x+q*110*math.cos(a),y+q*110*math.sin(a)),(x+(q*110+40)*math.cos(a),y+(q*110+40)*math.sin(a))],("ffe14d","7ee081","4da6ff","ff7ac8")[i],12,1-q)
        text(g,"1907",540,300,220,"ffe14d")
    elif name=="iron":
        bg(g,"3d2b1f","a8703a");rays(g,540,860,t)
        pole(g,540,430,680);y=840+25*math.sin(t*4);ball(g,540,y,240,t,False,"8d93ab")
        for i in range(14):
            a=i*math.pi/7+t*.8;on=(int(t*8)+i)%2
            ell(g,540+300*math.cos(a),y+300*math.sin(a),32,32,"ffe14d" if on else "fff3c4")
        k=min(2,int(p*3.3))
        text(g,("IRON + WOOD","700 LB (318 KG)","100 BULBS")[k],540,320,110,"ffffff")
    elif name=="now":
        bg(g,"070d2b","1f2f6b");stars(g,t);city(g,t,1520);pole(g,540,440,1100)
        ball(g,540,640+300*ease(p),230,t*2);confetti(g,t)
        text(g,"THIS THURSDAY",540,300,110,"ffe14d")
    else:
        bg(g,"0b1233","3b2a78");rays(g,540,800,t*2);city(g,t,1500)
        pole(g,540,540,1500);ball(g,540,940-280*ease(p),230-40*ease(p),t)
        text(g,"THAT IS WHY...",540,340,110,"ffffff")
scenes,a=voice()
surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H)
print("seconds",len(a)/SR)
if sys.argv[1]=="stills":
    from PIL import Image
    sheet=Image.new("RGB",(360*8,640*3))
    for row,fr in enumerate((.02,.5,.92)):
        for k,sc in enumerate(scenes):
            frame(sc,int(sc[2]*fr),surf);surf.write_to_png("s.png");sheet.paste(Image.open("s.png").resize((360,640)),(k*360,row*640))
    sheet.save("sheet.jpg");sys.exit()
exec("rng="+tail.split("rng=",1)[1].replace("Chocolate_Accident_Short.mp4","Ball_Drop_Sailors_Short.mp4"))
