# UK smoke-free generation rule. Facts checked 2 Jan 2027:
#   healthmedia.blog.gov.uk/2026/12/31/landmark-smoking-law-comes-into-effect-what-you-need-to-know/
#     (from 1 Jan 2027 no tobacco sales UK-wide to anyone born on/after 1 Jan 2009, for life;
#      adults may not buy it for them; vapes keep a separate 18+ rule)
#   nhs.uk/better-health/quit-smoking/tobacco-vapes-act/
#   gov.wales/smoke-free-generation-tobacco-and-vapes-act-2026 (smoking itself is not made illegal)
import sys
src=open("make.py").read()
head,tail=src.split("scenes,a=voice()")
exec(head)
S=[("hook","Born after 2008?","Born after 2008?"),
("rule","In the UK, one new rule now follows you for life.","In the UK, one new rule now follows you for life."),
("two","Picture two friends, born just one day apart.","Picture two friends, born just one day apart."),
("law","Since January first, shops can never sell tobacco to the younger one.","Since January 1, shops can never sell tobacco to the younger one."),
("age","Not at thirty. Not even at eighty.","Not at 30. Not even at 80."),
("buy","And adults can't buy it for them either.","And adults can't buy it for them either."),
("smoke","Smoking itself isn't banned. Selling it to them is.","Smoking itself isn't banned. Selling it to them is."),
("end","One day apart. Different rules for life.","One day apart. Different rules for life.")]
def voice():
    k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin");scenes=[];audio=[]
    for name,say,cap in S:
        s,sr=k.create(say,voice="am_michael",speed=1.14,lang="en-us")
        nz=np.where(np.abs(s)>0.01)[0];s=s[nz[0]:nz[-1]+1]
        n=round((len(s)/SR+0.14)*FPS);a=np.zeros(int(n*SR/FPS));a[:len(s)]=s[:len(a)]
        scenes.append((name,cap,n,len(s)/SR));audio.append(a)
        print(name,round(len(s)/SR,2))
    return scenes,np.concatenate(audio)
def ease(u): u=max(0,min(1,u));return u*u*(3-2*u)
def dots(g,t):
    for i in range(30):
        r=random.Random(i);x=r.uniform(0,W);y=(r.uniform(0,H)+t*110)%H
        ell(g,x,y,10,10,"ffffff",.18,False)
def cal(g,x,y,s,top,day,month,year,rot=0):
    g.save();g.translate(x,y);g.rotate(rot);g.scale(s,s)
    box(g,-190,-220,380,440,40,"fff6e5");box(g,-190,-220,380,110,40,top)
    for d in (-95,95): box(g,d-16,-255,32,75,14,"c9ccd8")
    text(g,month,0,-135,74)
    text(g,day,0,70,190,"1d1b2e",False);text(g,year,0,175,90,"1d1b2e",False)
    g.restore()
def mark(g,x,y,ok,s=1):
    ell(g,x,y,85*s,85*s,"3cbf6b" if ok else "e0463e")
    if ok: stroke(g,[(x-40*s,y),(x-10*s,y+32*s),(x+44*s,y-32*s)],"ffffff",24*s)
    else:
        for d in (-1,1): stroke(g,[(x-34*s,y-34*d*s),(x+34*s,y+34*d*s)],"ffffff",24*s)
def pack(g,x,y,s):
    g.save();g.translate(x,y);g.scale(s,s)
    for i in range(3):
        box(g,-45+i*32,-165,26,90,8,"ffffff");box(g,-45+i*32,-165,26,32,8,"d9a441")
    box(g,-80,-100,160,220,18,"7d8299");box(g,-80,-100,160,55,18,"5a5f75")
    g.restore()
def shop(g):
    box(g,-20,1240,W+40,700,4,"7a4a3a");box(g,-20,1210,W+40,60,8,"a8684a")
    for i in range(8): box(g,i*140-20,520,140,90,30,"e0463e" if i%2 else "fff6e5")
def draw(g,name,t,d):
    p=t/d
    if name in ("hook","end"):
        bg(g,"1b1f5e","b3366b");dots(g,t)
        u=ease(.85+t/.7)
        cal(g,-180+470*u,880+14*math.sin(t*7),1.05,"3f7cd6","31","DEC","2008",-.09+.02*math.sin(t*5))
        cal(g,1260-470*u,880-14*math.sin(t*7),1.05,"e0463e","1","JAN","2009",.09-.02*math.sin(t*5))
        s=1+.035*math.sin(t*10);g.save();g.translate(540,300);g.scale(s,s)
        if name=="hook": text(g,"BORN AFTER",0,-20,130);text(g,"2008?",0,165,220,"ffe14d")
        else: text(g,"1 DAY APART",0,0,130);text(g,"FOR LIFE",0,165,170,"ffe14d")
        g.restore()
        person(g,290,1290,t,.5,mood="ok");person(g,790,1290,t+1,.5,shirt="c2556b",mood="shock" if name=="hook" else "ok")
    elif name=="rule":
        bg(g,"0f3d3a","2f8f7a");dots(g,t)
        text(g,"UNITED KINGDOM",540,280,100,"ffffff")
        person(g,540,1060,t,1.25,shirt="c2556b",mood="shock" if p>.5 else "ok")
        u=ease((p-.35)*3)
        if u>0:
            g.save();g.translate(540,560);g.scale(2-u,2-u);g.rotate(-.1)
            box(g,-380,-125,760,250,40,"e0463e");text(g,"FOR LIFE",0,55,160);g.restore()
    elif name=="two":
        bg(g,"24356b","4d6fb3","3a3f63");dots(g,t)
        u=ease(p*2)
        person(g,-200+490*u,1120,t,.9,mood="ok");person(g,1280-490*u,1120,t+1.3,.9,shirt="c2556b",mood="ok")
        cal(g,290,520+8*math.sin(t*8),.85,"3f7cd6","31","DEC","2008")
        cal(g,790,520-8*math.sin(t*8),.85,"e0463e","1","JAN","2009")
        if p>.55:
            text(g,"1 DAY",540,250,170*min(1,.7+(p-.55)*3),"ffe14d")
    elif name=="law":
        bg(g,"e8c39e","f6e3c5");shop(g)
        person(g,270,1040,t,.92);person(g,810,1040,t+1,.92,shirt="c2556b",mood="shock" if p>.55 else "ok")
        box(g,60,1290,420,110,30,"1d1b2e");text(g,"BORN 2008",270,1370,66,"ffffff",False)
        box(g,600,1290,420,110,30,"1d1b2e");text(g,"BORN 2009",810,1370,66,"ffffff",False)
        pack(g,540,1090+10*math.sin(t*6),1)
        if p>.35: mark(g,270,540,True,ease((p-.35)*5))
        if p>.55: mark(g,810,540,False,ease((p-.55)*5)*(1+.08*math.sin(t*12)))
        text(g,"FROM 1 JAN 2027",540,290,94,"ffe14d")
    elif name=="age":
        bg(g,"3a1030","8a2f4a");dots(g,t)
        age=int(18+62*ease((p-.08)*1.25))
        text(g,"AGE",540,300,110);text(g,str(age),540,640,340,"ffe14d")
        sh=8*math.sin(t*30) if p>.75 else 0
        g.save();g.translate(540+sh,1060)
        g.set_source_rgba(*col("c9ccd8"));g.set_line_width(55);g.new_path();g.arc(0,-90,130,math.pi,2*math.pi);g.stroke()
        for x in (-130,130): stroke(g,[(x,-90),(x,0)],"c9ccd8",55)
        box(g,-220,-20,440,330,50,"d9a441");ell(g,0,110,45,45,"1d1b2e");box(g,-18,130,36,90,10,"1d1b2e")
        g.restore()
        text(g,"STILL NO SALE",540,1450,96)
    elif name=="buy":
        bg(g,"35265e","6b4fa3","2a1f4a");dots(g,t)
        u=ease(p*1.6)
        person(g,270,1050,t,1.0,shirt="4fa36b",arm="hold");person(g,830,1050,t+1,.95,shirt="c2556b")
        pack(g,530+120*u,1020,.85)
        text(g,"NO BUYING",540,320,140);text(g,"FOR THEM",540,480,140,"ffe14d")
        if p>.5: mark(g,640,700,False,1.4*ease((p-.5)*5))
    elif name=="smoke":
        bg(g,"10284a","1f6f8a");dots(g,t)
        a=ease(p*3.5);b=ease((p-.5)*3.5)
        g.save();g.translate((1-a)*-1100,0);box(g,90,330,900,390,60,"fff6e5")
        text(g,"SMOKING",540,480,125,"1d1b2e",False);text(g,"NOT BANNED",540,640,120,"2f9e57",False);g.restore()
        if p>.5:
            g.save();g.translate((1-b)*1100,0);box(g,90,800,900,390,60,"fff6e5")
            text(g,"SELLING TO THEM",540,950,88,"1d1b2e",False);text(g,"BANNED",540,1130,165,"e0463e",False);g.restore()
        text(g,"Vapes: separate 18+ rule",540,1360+6*math.sin(t*6),56)
scenes,a=voice()
surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H)
print("seconds",len(a)/SR)
if sys.argv[1]=="stills":
    from PIL import Image
    sheet=Image.new("RGB",(360*8,640*3))
    for row,fr in enumerate((.12,.55,.95)):
        for k,sc in enumerate(scenes):
            frame(sc,int(sc[2]*fr),surf);surf.write_to_png("s.png");sheet.paste(Image.open("s.png").resize((360,640)),(k*360,row*640))
    sheet.save("sheet.jpg");frame(scenes[0],0,surf);surf.write_to_png("s.png");sys.exit()
exec("rng="+tail.split("rng=",1)[1].replace("Chocolate_Accident_Short.mp4","UK_Born_2009_Short.mp4"))
