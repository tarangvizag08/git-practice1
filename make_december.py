# History short: why December ("ten") is month twelve. Helpers from make.py.
src=open("make.py").read()
head,tail=src.split("scenes,a=voice()")
exec(head)
# name, text for the voice, caption
S=[("hook","December means ten.","December means ten."),
("why","So why is it month number twelve?","So why is it month number 12?"),
("latin","Septem, octo, novem, decem. That's Latin for seven, eight, nine and ten.","Septem, octo, novem, decem. That's Latin for 7, 8, 9 and 10."),
("ten","The earliest Roman calendar had only ten months, and its year began in March.","The earliest Roman calendar had only 10 months, and its year began in March."),
("seven","So back then, September really was month seven.","So back then, September really was month 7."),
("added","Later, January and February were added.","Later, January and February were added."),
("consul","From 153 BC, Rome's top officials took office on January first. The new year moved, but the names stayed.","From 153 BC, Rome's top officials took office on January 1. The new year moved, but the names stayed."),
("julaug","Did July and August push them back? No. Those two were just renamed.","Did July and August push them back? No. Those 2 were just renamed."),
("england","And England officially started its year in March, until seventeen fifty two.","And England officially started its year in March, until 1752."),
("end","So this week, you're finishing month twelve. And its name still says ten.","So this week, you're finishing month 12. And its name still says 10.")]
def voice():
    k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin");scenes=[];audio=[]
    for name,say,cap in S:
        s,sr=k.create(say,voice="am_michael",speed=1.06,lang="en-us")
        nz=np.where(np.abs(s)>0.01)[0];s=s[nz[0]:nz[-1]+1]
        n=round((len(s)/SR+0.3)*FPS);a=np.zeros(int(n*SR/FPS));a[:len(s)]=s[:len(a)]
        scenes.append((name,cap,n,len(s)/SR));audio.append(a)
    return scenes,np.concatenate(audio)
def ease(u): u=max(0,min(1,u));return u*u*(3-2*u)
def mix(a,b,u): return a+(b-a)*u
M="JANUARY FEBRUARY MARCH APRIL MAY JUNE JULY AUGUST SEPTEMBER OCTOBER NOVEMBER DECEMBER".split()
def sparks(g,t,c="ffffff"):
    r=random.Random(9)
    for i in range(60):
        ell(g,r.uniform(0,1080),(r.uniform(0,1900)+60*t)%1900,5,5,c,.12+.18*abs(math.sin(t*2+i)),False)
def tile(g,x,y,w,h,name,num,c="fff6e5",nc="c2416b",size=58):
    box(g,x-w/2+8,y-h/2+12,w,h,28,"000000",.25,False)
    box(g,x-w/2,y-h/2,w,h,28,c)
    ell(g,x-w/2+h*.55,y,h*.36,h*.36,nc)
    text(g,str(num),x-w/2+h*.55,y+size*.36,size,"ffffff",False)
    text(g,name,x+h*.38,y+size*.36,size,"1d1b2e",False)
def page(g,x,y,w,top,big,sub,bar="e0463e"):
    box(g,x-w/2+12,y+16,w,w*1.05,40,"000000",.25,False)
    box(g,x-w/2,y,w,w*1.05,40,"fff6e5");box(g,x-w/2,y,w,w*.27,40,bar)
    for d in (-.3,.3): box(g,x+d*w-18,y-44,36,90,18,"c9ccd8")
    text(g,top,x,y+w*.19,w*.13,"ffffff",False)
    text(g,big,x,y+w*.68,w*.36,"1d1b2e",False)
    text(g,sub,x,y+w*.9,w*.11,"c2416b",False)
def column(g,x,y,h):
    box(g,x-75,y-h,150,h,8,"efe6d2")
    for dx in (-38,0,38): stroke(g,[(x+dx,y-h+25),(x+dx,y-25)],"bfb39a",12)
    box(g,x-105,y-h-50,210,55,14,"efe6d2");box(g,x-105,y-5,210,55,14,"efe6d2")
def draw(g,name,t,d):
    p=t/d
    if name=="hook":
        bg(g,"2a1a5e","c2416b");sparks(g,t)
        s=1+.07*math.sin(t*9)
        g.save();g.translate(540,930);g.rotate(.06*math.sin(t*6));g.scale(s,s)
        page(g,0,-280,620,"DECEMBER","12","month number");g.restore()
        text(g,"DECEMBER",540,330,150,"ffffff");text(g,"MEANS TEN?!",540,490,140,"ffe14d")
    elif name=="why":
        bg(g,"173a5e","2e8c8a");sparks(g,t)
        u=ease(p*1.6)
        tile(g,540,mix(1400,640,u),820,190,"DECEMBER",12,size=88)
        text(g,"= TEN?",540,960,170,"ffe14d",a=ease((p-.55)*4))
        text(g,"?",540+260*math.sin(t*3),1300,220,"ffffff")
    elif name=="latin":
        bg(g,"3b2166","7a3f8f");sparks(g,t)
        text(g,"LATIN",540,240,130,"ffe14d")
        for i,(w,n,m) in enumerate((("SEPTEM",7,"SEPTEMBER"),("OCTO",8,"OCTOBER"),("NOVEM",9,"NOVEMBER"),("DECEM",10,"DECEMBER"))):
            u=ease((p-.02-i*.13)*7)
            if u<=0: continue
            x=mix(1500,540,u);y=450+i*250
            tile(g,x,y,860,160,w,n,size=78)
            text(g,m,x,y+125,46,"ffffff")
    elif name=="ten":
        bg(g,"7a3b1e","d9813f");sparks(g,t,"ffe9b0")
        text(g,"EARLY ROME",540,230,118,"ffffff");text(g,"10 MONTHS",540,370,128,"ffe14d")
        for i in range(10):
            u=ease((p-i*.05)*6)
            if u<=0: continue
            tile(g,mix(-500,300 if i<5 else 780,u),560+(i%5)*190,440,140,M[i+2],i+1,"ffe14d" if i==0 and p>.65 else "fff6e5",size=42)
    elif name=="seven":
        bg(g,"14532d","2f9e73");sparks(g,t)
        for i,n in enumerate(range(5,11)):
            hot=M[n+1]=="SEPTEMBER"
            s=1+(.12+.03*math.sin(t*8) if hot else 0)*ease(p*2)
            g.save();g.translate(540,430+i*185);g.scale(s,s);tile(g,0,0,720,150,M[n+1],n,"ffe14d" if hot else "fff6e5",size=62);g.restore()
        text(g,"SEPTEMBER = 7",540,250,96,"ffffff")
    elif name=="added":
        bg(g,"1b2a6b","5566c4");sparks(g,t)
        u=ease((p-.15)*1.7)
        text(g,"+2 MONTHS",540,250,130,"ffe14d")
        for i in range(10):
            y=390+i*92+184*u
            tile(g,540,y,640,82,M[i+2],i+1+(2 if u>.6 else 0),"ffe14d" if i==9 else "fff6e5",size=40)
        for i in range(2):
            tile(g,mix(1500 if i else -420,540,u),390+i*92,640,82,M[i],i+1,"9be8ff",size=40)
    elif name=="consul":
        bg(g,"5a2a6e","e08a5b","6d3b4a");sparks(g,t)
        for x in (130,950): column(g,x,1420,720+10*math.sin(t*3))
        k=.55+.45*ease(p*4)
        g.save();g.translate(540,880);g.scale(k,k);page(g,0,-320,600,"153 BC","1","JANUARY");g.restore()
        if p<.6: text(g,"NEW YEAR",540,300,128,"ffffff");text(g,"MOVES",540,440,128,"ffe14d")
        else:
            text(g,"NAMES STAYED",540,340,116,"ffe14d")
            tile(g,540,1340,640,130,"DECEMBER",12,size=60)
    elif name=="julaug":
        bg(g,"8c1f3f","e0663e");sparks(g,t)
        text(g,"JULY + AUGUST?",540,280,100,"ffffff")
        for i,(old,new) in enumerate((("QUINTILIS","JULY"),("SEXTILIS","AUGUST"))):
            y=600+i*330;flip=ease((p-.45-i*.1)*5)
            sy=abs(1-2*flip)
            g.save();g.translate(540,y);g.scale(1,max(.02,sy));box(g,-370,-110,740,220,36,"fff6e5" if flip<.5 else "ffe14d");text(g,old if flip<.5 else new,0,40,108,"1d1b2e",False);g.restore()
        if p>.55:
            text(g,"JUST RENAMED",540,1330,104,"ffe14d")
    elif name=="england":
        bg(g,"0f3d4c","3a8f9e");sparks(g,t)
        text(g,"ENGLAND",540,260,140,"ffffff")
        if p<.6:
            page(g,540,520+12*math.sin(t*5),680,"NEW YEAR","25","MARCH","2f7d4f")
        else:
            u=ease((p-.6)*5)
            page(g,540,520,680,"FROM 1752","1","JANUARY")
            g.save();g.translate(540+900*u,860-500*u);g.rotate(u*1.2);page(g,0,-340,680,"NEW YEAR","25","MARCH","2f7d4f");g.restore()
        text(g,"UNTIL 1752",540,1400,100,"ffe14d")
    else:
        bg(g,"2a1a5e","c2416b");sparks(g,t)
        u=ease((p-.55)*3)
        g.save();g.translate(540,930);g.rotate(.04*math.sin(t*6));s=1+.04*math.sin(t*7);g.scale(s,s)
        page(g,0,-280,620,"DECEMBER","12" if p<.6 else "10","month number" if p<.6 else "says its name");g.restore()
        text(g,"MONTH 12",540,330,140,"ffffff");text(g,"NAMED TEN",540,490,150,"ffe14d",a=ease((p-.4)*4))
scenes,a=voice()
surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H)
print("seconds",len(a)/SR)
if sys.argv[1]=="stills":
    from PIL import Image
    fr=float(sys.argv[2]) if len(sys.argv)>2 else .8
    sheet=Image.new("RGB",(360*5,640*2))
    for k,sc in enumerate(scenes):
        frame(sc,int(sc[2]*fr),surf);surf.write_to_png("s.png");sheet.paste(Image.open("s.png").resize((360,640)),((k%5)*360,(k//5)*640))
    sheet.save("sheet.jpg");sys.exit()
exec("rng="+tail.split("rng=",1)[1].replace("Chocolate_Accident_Short.mp4","December_Ten_Short.mp4"))
