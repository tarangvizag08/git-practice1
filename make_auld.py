# New Year explainer: what "auld lang syne" means.
# Sources: en.wikipedia.org/wiki/Auld_Lang_Syne ; nationalgeographic.com/history/article/auld-lang-syne-new-years-eve-tradition
#          mentalfloss.com/holidays/brief-history-auld-lang-syne
# No tune or recording of the song is used.
src=open("make.py").read()
head,tail=src.split("scenes,a=voice()")
exec(head)
S=[("hook","You'll sing this tomorrow.","You'll sing this tomorrow."),
("ask","Awld lang sine. But what does it mean?","Auld lang syne. But what does it mean?"),
("burns","The poet Robert Burns sent it to a songbook in seventeen eighty eight.","The poet Robert Burns sent it to a songbook in 1788."),
("old","He said he got it from an old man's singing.","He said he got it from an old man's singing."),
("tune","The tune you know came later.","The tune you know came later."),
("radio","A nineteen twenty nine radio show helped make it a midnight habit.","A 1929 radio show helped make it a midnight habit."),
("means","And the words mean, old long since. For old times' sake.","And the words mean: old long since. For old times' sake."),
("end","Old friends, old times. That's why,","Old friends, old times. That's why...")]
def voice():
    k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin");scenes=[];audio=[]
    for name,say,cap in S:
        s,sr=k.create(say,voice="am_michael",speed=1.16 if name=="hook" else 1.1,lang="en-us")
        nz_=np.where(np.abs(s)>0.01)[0];s=s[nz_[0]:nz_[-1]+1]
        n=round((len(s)/SR+0.18)*FPS);a=np.zeros(int(n*SR/FPS));a[:len(s)]=s[:len(a)]
        scenes.append((name,cap,n,len(s)/SR));audio.append(a)
        print(name,round(len(s)/SR,2))
    return scenes,np.concatenate(audio)
def ease(u): u=max(0,min(1,u));return u*u*(3-2*u)
def sky(g,t,top="0b1233",bot="3a2a6e"):
    bg(g,top,bot)
    cols=("ffe14d","ff5d8f","4da6ff","7ee081")
    for k,(x,y) in enumerate(((180,620),(900,720),(540,560),(150,1300),(930,1280))):
        q=(t*.7+k*.23)%1
        for i in range(14):
            a=i*2*math.pi/14;r0=40+200*q;r1=r0+55*(1-q)
            stroke(g,[(x+r0*math.cos(a),y+r0*math.sin(a)+90*q*q),(x+r1*math.cos(a),y+r1*math.sin(a)+90*q*q)],cols[k%4],13,1-q)
def glass(g,x,y,ang,s=1):
    g.save();g.translate(x,y);g.rotate(ang);g.scale(s,s)
    g.move_to(-85,-250);g.line_to(85,-250);g.curve_to(80,-60,40,-20,0,-20);g.curve_to(-40,-20,-80,-60,-85,-250);g.close_path();fill(g,"eaf6ff")
    g.move_to(-76,-170);g.line_to(76,-170);g.curve_to(65,-60,35,-32,0,-32);g.curve_to(-35,-32,-65,-60,-76,-170);g.close_path();fill(g,"ffcf4d",1,False)
    box(g,-10,-25,20,190,8,"eaf6ff");box(g,-70,155,140,26,12,"eaf6ff")
    for i in range(4): ell(g,-30+i*20,-70-((i*37)%90),8,8,"fff3c4",1,False)
    g.restore()
def note(g,x,y,s,c="ffe14d"):
    g.save();g.translate(x,y);g.scale(s,s);ell(g,-20,40,34,26,c);box(g,5,-90,16,135,6,c);stroke(g,[(18,-85),(70,-55),(62,-15)],c,18);g.restore()
def clock(g,x,y,r,mins):
    ell(g,x,y,r,r,"fffaf0")
    for i in range(12):
        a=i*math.pi/6;stroke(g,[(x+r*.82*math.sin(a),y-r*.82*math.cos(a)),(x+r*.92*math.sin(a),y-r*.92*math.cos(a))],"1d1b2e",9)
    a=-mins*math.pi/30
    stroke(g,[(x,y),(x,y-r*.5)],"1d1b2e",22);stroke(g,[(x,y),(x+r*.75*math.sin(a),y-r*.75*math.cos(a))],"e0463e",15);ell(g,x,y,18,18,"1d1b2e")
def friends(g,t):
    person(g,290,1060,t,.95,shirt="c2556b",mood="idea",arm="hold");person(g,790,1060,t+1.3,.95,shirt="4fa36b",mood="idea")
def draw(g,name,t,d):
    p=t/d
    if name=="hook":
        sky(g,t)
        sw=abs(math.sin(t*5.2))
        glass(g,360-70*sw+70,1050,.35-.25*sw,1.6);glass(g,720+70*sw-70,1050,-.35+.25*sw,1.6)
        if sw<.3:
            for i in range(10):
                a=i*math.pi/5;stroke(g,[(540+40*math.cos(a),680+40*math.sin(a)),(540+120*math.cos(a),680+120*math.sin(a))],"ffffff",14)
        for i in range(4): note(g,200+i*230,1360+40*math.sin(t*7+i),.9)
        text(g,"WHAT ARE YOU",540,310,125,"ffffff");text(g,"SINGING?",540,470,180,"ffe14d")
    elif name=="ask":
        sky(g,t,"3a0d2e","b3243f")
        for i,w in enumerate(("AULD","LANG","SYNE")):
            u=ease((t-i*.3)*5)
            if u>0: text(g,w,540,640+i*260+14*math.sin(t*8+i),max(1,250*u),"ffe14d" if i!=1 else "ffffff")
        for i,(x,y) in enumerate(((150,500),(940,620),(160,1300),(920,1330))):
            text(g,"?",x,y+25*math.sin(t*9+i),170,"ffffff")
    elif name=="burns":
        bg(g,"3d2b1f","8a6238")
        box(g,190,520,700,860,30,"f6e7c1")
        n=int(ease(p/.9)*9)+1
        for i in range(n):
            y=660+i*75;stroke(g,[(260+x,y+9*math.sin(x/22+i)) for x in range(0,int(560-(i%3)*90),14)],"5a4632",9)
        qx=300+((t*520)%480);qy=660+(n-1)*75
        g.save();g.translate(qx,qy);g.rotate(.6)
        g.move_to(0,0);g.curve_to(-60,-130,-30,-300,50,-380);g.curve_to(100,-260,80,-120,0,0);g.close_path();fill(g,"ffffff")
        stroke(g,[(0,10),(35,-330)],"9aa0b8",9);g.restore()
        text(g,"ROBERT BURNS",540,330,115,"ffffff");text(g,"1788",540,470,150,"ffe14d")
    elif name=="old":
        bg(g,"1f4e5a","4f9a8a","2d5f5d")
        person(g,470,1030,t,1.3,shirt="7a5c3a")
        g.save();g.translate(470,1030+math.sin(t*3)*6);g.scale(1.3,1.3)
        g.new_path();g.arc(0,-230,167,math.pi,2*math.pi);g.curve_to(100,-345,-100,-345,-167,-230);fill(g,"e8e8f0")
        g.move_to(-105,-170);g.curve_to(-120,-20,120,-20,105,-170);g.curve_to(50,-115,-50,-115,-105,-170);g.close_path();fill(g,"e8e8f0")
        ell(g,0,-135,30,14+18*abs(math.sin(t*10)),"7a2630");g.restore()
        for i in range(6):
            q=(t*.8+i/6)%1;note(g,690+300*q,880-330*q+50*math.sin(q*9+i),.7+.3*q)
        text(g,"FROM AN",540,330,130,"ffffff");text(g,"OLD MAN?",540,470,150,"ffe14d")
    elif name=="tune":
        bg(g,"2b1b4d","6a4a9c")
        u=ease((p-.35)*3)
        for row,(y,lab,c) in enumerate(((700,"OLD TUNE","9aa0b8"),(1160,"TODAY'S TUNE","ffe14d"))):
            box(g,90,y-170,900,340,40,"fffaf0")
            for i in range(5): stroke(g,[(140,y-80+i*40),(940,y-80+i*40)],"1d1b2e",6)
            for i in range(6):
                if row==1 and i>u*6: break
                note(g,220+i*130,y-20+60*math.sin(i*(1.7 if row==0 else .9)+row)+(12*math.sin(t*9+i) if row else 0),.8,"9aa0b8" if row==0 else "e0463e")
            text(g,lab,540,y-200,70,c)
        if u>0: stroke(g,[(130,570),(130+820*u,830)],"e0463e",28)
        text(g,"NEW TUNE!",540,390,150,"ffe14d")
    elif name=="radio":
        sky(g,t,"10245c","3f6fd0")
        for s0,s1 in ((-2.6,-.55),):
            waves(g,540,830,t*1.6,s0,s1,"ffe14d",5,400)
        box(g,230,830,620,520,90,"8a4d28");box(g,290,900,500,230,30,"3d2b1f")
        for i in range(9): box(g,315+i*52,915,24,200,10,"d9a441",1,False)
        ell(g,360,1240,55,55,"f6e7c1");ell(g,720,1240,55,55,"f6e7c1")
        stroke(g,[(360,1240),(360+45*math.cos(t*3),1240+45*math.sin(t*3))],"1d1b2e",12)
        text(g,"ON AIR",540,1262,58,"ff5d5d" if int(t*4)%2 else "ffffff")
        for i in range(4): note(g,130+i*270,740+35*math.sin(t*8+i*2),.8)
        text(g,"1929",540,370,220,"ffe14d")
    elif name=="means":
        sky(g,t,"134e5e","2f7a64")
        if p<.55:
            for i,w in enumerate(("OLD","LONG","SINCE")):
                u=ease((t-d*.12-i*.28)*6)
                if u>0: text(g,w,540,640+i*260,max(1,240*u),"ffe14d" if i!=1 else "ffffff")
            text(g,"IT MEANS",540,360,110)
        else:
            u=ease((p-.55)*6);clock(g,540,1180,190,t*40)
            text(g,"FOR OLD",540,520,max(1,190*u),"ffffff");text(g,"TIMES' SAKE",540,740,max(1,165*u),"ffe14d")
    else:
        sky(g,t,"3a0d2e","b3243f")
        clock(g,540,720,200,3*(1-p)+.3);friends(g,t)
        glass(g,455,1040+10*math.sin(t*8),.3,.65);glass(g,625,1040+10*math.sin(t*8),-.3,.65)
        text(g,"OLD FRIENDS",540,330,135,"ffffff");text(g,"OLD TIMES",540,470,135,"ffe14d")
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
exec("rng="+tail.split("rng=",1)[1].replace("Chocolate_Accident_Short.mp4","Auld_Lang_Syne_Short.mp4"))
