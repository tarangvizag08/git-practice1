# News explainer: the UN gets a temporary chief on 1 Jan 2027. Helpers from make.py, globe from make_newyear.py.
# Sources: aljazeera.com/news/2026/12/22 and /23 (Pollard), kyivpost.com/post/93881, cyprus-mail.com 2026/12/21.
import json,cv2
src=open("make.py").read()
head,tail=src.split("scenes,a=voice()")
exec(head)
ny_=open("make_newyear.py").read()
exec(ny_[ny_.index("# equirectangular"):ny_.index("IDL=")])
exec(ny_[ny_.index("def card("):].split("\nscenes")[0].split("\ndef ",1)[0])
S=[("hook","Can you name her?","Can you name her?"),
("jan","On January first, she takes over the United Nations.","On January 1, she takes over the United Nations."),
("five","Because five powerful countries could not agree on anyone.","Because five powerful countries couldn't agree on anyone."),
("veto","Each one can block a choice, all alone.","Each one can block a choice, all alone."),
("rounds","Eleven rounds of voting since July, and no winner.","11 rounds of voting since July, and no winner."),
("temp","So she is only temporary. Two months.","So she is only temporary: 2 months."),
("name","She is Catherine Pollard, from Guyana,","She is Catherine Pollard, from Guyana,"),
("first","the first woman ever to lead the U N.","the first woman ever to lead the UN."),
("end","Now ask a friend.","Now ask a friend:")]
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
def rays(g,x,y,t,c="ffffff"):
    for i in range(14):
        a=i*math.pi/7+t*.4;g.move_to(x,y);g.line_to(x+1700*math.cos(a),y+1700*math.sin(a));g.line_to(x+1700*math.cos(a+.2),y+1700*math.sin(a+.2));g.close_path();fill(g,c,.08,False)
def pill(g,s,y,size=44):
    box(g,150,y-52,780,76,38,"000000",.45,False);text(g,s,540,y,size,"ffffff",False)
def chair(g,x,y,s):
    g.save();g.translate(x,y);g.scale(s,s)
    box(g,-230,-420,460,620,90,"9c2f45");box(g,-180,-370,360,480,60,"c2415c",1,False)
    box(g,-290,60,110,260,40,"d9a441");box(g,180,60,110,260,40,"d9a441")
    box(g,-240,150,480,120,40,"9c2f45");box(g,-210,265,60,170,20,"d9a441");box(g,150,265,60,170,20,"d9a441")
    g.restore()
def shadow(g,x,y,s,mark=True,t=0):
    g.save();g.translate(x,y);g.scale(s,s)
    ell(g,0,-190,112,125,"1d1b2e")
    g.move_to(-210,190);g.curve_to(-210,-80,-110,-90,0,-90);g.curve_to(110,-90,210,-80,210,190);g.close_path();fill(g,"1d1b2e")
    if mark:
        k=1+.1*math.sin(t*9);text(g,"?",0,-135,170*k,"ffe14d",False)
    g.restore()
def sparks(g,x,y,r,t):
    for i in range(12):
        a=i*math.pi/6+t*1.5;stroke(g,[(x+r*math.cos(a),y+r*math.sin(a)),(x+(r+70)*math.cos(a),y+(r+70)*math.sin(a))],"ffe14d",16)
SEATS=[("CHINA",230,700),("FRANCE",540,610),("RUSSIA",850,700),("UK",310,1140),("USA",770,1140)]
def seat(g,n,x,y,c,s=1):
    g.save();g.translate(x,y);g.scale(s,s);box(g,-140,-85,280,170,36,c);text(g,n,0,24,66,"ffffff",False);g.restore()
def draw(g,name,t,d):
    p=t/d
    if name=="hook":
        bg(g,"10245c","3f6fd0");rays(g,540,900,t)
        chair(g,540,1010,1.05+.05*min(1,p))
        shadow(g,540+18*math.sin(t*14)*max(0,1-p),1030,1.15,True,t)
        sparks(g,540,850,300,t)
        text(g,"WHO RUNS",540,300,150,"ffffff");text(g,"THE UN?",540,460,170,"ffe14d")
    elif name=="jan":
        bg(g,"0b1233","243a7a")
        earth(g,20,-90+t*60,1.0)
        if p<.5:
            u=ease(p*5)
            card(g,"JAN","1",540,900,.6+1.1*u)
        else:
            u=ease((p-.5)*3)
            chair(g,540,1050,.85);shadow(g,540,1070,max(.01,.95*u),True,t)
        text(g,"NEW BOSS",540,300,150,"ffe14d");text(g,"JANUARY 1",540,420,80)
    elif name=="five":
        bg(g,"3b1d5e","a0486f");rays(g,540,900,t)
        ell(g,540,900,250,150,"8a5a3c")
        for i,(n,x,y) in enumerate(SEATS):
            u=ease((p*d-i*.22)*5)
            if u>0: seat(g,n,x,y,"2c5aa0",u)
        if p>.5:
            for i,(n,x,y) in enumerate(SEATS):
                a=i*2.2+1+math.sin(t*5+i)*.4;bx,by=540+(x-540)*.45,900+(y-900)*.45
                stroke(g,[(bx,by),(bx+110*math.cos(a),by+110*math.sin(a))],"ffe14d",20);ell(g,bx+110*math.cos(a),by+110*math.sin(a),22,22,"ffe14d")
        text(g,"5 COUNTRIES",540,300,130,"ffe14d");text(g,"NO AGREEMENT" if p>.5 else "BIG SAY",540,420,80)
    elif name=="veto":
        bg(g,"5c0b1a","c0303f");rays(g,540,900,t)
        k=int(t*3.2)%5
        for i,(n,x,y) in enumerate(SEATS):
            seat(g,n,x,y,"ff3b3b" if i==k else "2c5aa0",1.15 if i==k else .95)
        x,y=SEATS[k][1],SEATS[k][2]
        for a,b in ((-1,1),(1,1)): stroke(g,[(540-130,900-130*a*b),(540+130,900+130*a*b)],"ffffff",52)
        stroke(g,[(x,y),(540,900)],"ffe14d",10,.7)
        text(g,"ONE 'NO'",540,310,160,"ffffff");text(g,"IS ENOUGH",540,440,110,"ffe14d")
        pill(g,"the veto",1400)
    elif name=="rounds":
        bg(g,"134e5e","5aa57f");rays(g,540,900,t)
        v=max(1,int(11*ease(p/.75)+.001))
        box(g,230,560,620,520,60,"fffaf0");text(g,str(v),540,940,380,"1d1b2e",False);text(g,"ROUNDS",540,1040,80,"c2416b",False)
        for i in range(v): box(g,150+i*72,1180,54,120,16,"ff5d5d");text(g,"X",177+i*72,1263,56,"ffffff",False)
        text(g,"SINCE JULY",540,310,140,"ffffff")
        if p>.6: text(g,"NO WINNER",540,450,130,"ffe14d")
    elif name=="temp":
        bg(g,"6b3d0f","e09b3d");rays(g,540,900,t)
        u=ease(p*4)
        card(g,"JAN","1",300,840,max(.01,1.15*u))
        if p>.3: card(g,"FEB","28",780,840,max(.01,1.15*ease((p-.3)*4)),c="2c5aa0")
        L=700*ease(p);box(g,190,1150,700,80,40,"ffffff");box(g,190,1150,max(80,L),80,40,"2fbf71")
        shadow(g,190+L,1360,.4,False)
        text(g,"TEMPORARY",540,330,140,"ffffff");text(g,"2 MONTHS",540,470,130,"ffe14d")
    elif name=="name":
        bg(g,"0b1233","243a7a")
        u=ease(p*2.2);view=(5+1*u,-120+61*u)
        z=.9+.45*u
        earth(g,view[0],view[1],z);pin(g,5,-59,"GUYANA",view,t,z,dy=-170)
        if p>.45:
            v=ease((p-.45)*4)
            g.save();g.translate(540,1340);g.scale(.3+.7*v,.3+.7*v);box(g,-450,-85,900,170,40,"ffe14d");text(g,"CATHERINE POLLARD",0,27,72,"1d1b2e",False);g.restore()
        text(g,"SHE IS...",540,300,150,"ffffff")
    elif name=="first":
        bg(g,"c01f3a","ff8a3d");rays(g,540,900,t*2)
        chair(g,540,1030,.95);shadow(g,540,1050,1.05,False)
        sparks(g,540,850,330,t)
        rnd=random.Random(7)
        for i in range(60):
            x=rnd.uniform(40,1040);y=(rnd.uniform(-300,1500)+t*500*rnd.uniform(.6,1.4))%1500
            box(g,x,y,22,34,5,("ffe14d","ffffff","4da6ff","7ee081")[i%4],1,False)
        text(g,"FIRST WOMAN",540,320,128,"ffffff");text(g,"IN 81 YEARS",540,460,120,"ffe14d")
        pill(g,"Catherine Pollard, acting UN chief",1420,40)
    else:
        u=ease((p-.45)*2.5)
        bg(g,"10245c","3f6fd0");rays(g,540,900,t)
        chair(g,540,1010,1.05);shadow(g,540,1030,1.15,True,t)
        sparks(g,540,850,300,t)
        text(g,"CAN THEY",540,300,140,"ffffff");text(g,"NAME HER?",540,460,150,"ffe14d")
scenes,a=voice()
surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H)
print("seconds",len(a)/SR)
if sys.argv[1]=="stills":
    from PIL import Image
    sheet=Image.new("RGB",(360*9,640*3))
    for row,fr in enumerate((.2,.55,.92)):
        for k,sc in enumerate(scenes):
            frame(sc,int(sc[2]*fr),surf);surf.write_to_png("s.png");sheet.paste(Image.open("s.png").resize((360,640)),(k*360,row*640))
    sheet.save("sheet.jpg");frame(scenes[0],0,surf);surf.write_to_png("s.png");sys.exit()
exec("rng="+tail.split("rng=",1)[1].replace("Chocolate_Accident_Short.mp4","UN_Temporary_Chief_Short.mp4"))
