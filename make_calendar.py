# Short: the 2021 calendar fits 2027. Helpers from make.py. All art drawn in code.
import calendar as C
src=open("make.py").read()
head,tail=src.split("scenes,a=voice()")
exec(head)
S=[("hook","You might own twenty twenty seven already.","You might own 2027 already."),
("drawer","It could be hiding in your old drawer.","It could be hiding in your old drawer."),
("push","Each normal year pushes your birthday one weekday forward.","Each normal year pushes your birthday 1 weekday forward."),
("leap","A leap year adds one extra push.","A leap year adds 1 extra push."),
("seven","Sometimes the pushes add up to seven. A full week. Everything lines up again.","Sometimes the pushes add up to 7. A full week. Everything lines up again."),
("answer","Your match is twenty twenty one. Same date, same day, all year.","Your match is 2021. Same date, same day, all year."),
("but","Only moving holidays, like Easter, change.","Only moving holidays, like Easter, change."),
("end","So, did you keep it?","So, did you keep it?")]
def voice():
    k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin");scenes=[];audio=[]
    for name,say,cap in S:
        s,sr=k.create(say,voice="am_michael",speed=1.14,lang="en-us")
        nz=np.where(np.abs(s)>0.01)[0];s=s[nz[0]:nz[-1]+1]
        n=round((len(s)/SR+0.18)*FPS);a=np.zeros(int(n*SR/FPS));a[:len(s)]=s[:len(a)]
        scenes.append((name,cap,n,len(s)/SR));audio.append(a)
    return scenes,np.concatenate(audio)
def ease(u): u=max(0,min(1,u));return u*u*(3-2*u)
def cal(g,x,y,s,year,month=1,mark=None,label=None,rot=0,sq=1):
    g.save();g.translate(x,y);g.rotate(rot);g.scale(s,s*sq)
    box(g,-380,-430,760,900,44,"fffaf0");box(g,-380,-430,760,230,44,"e0463e")
    for dx in (-220,220): box(g,dx-20,-480,40,120,18,"c9ccd8")
    g.select_font_face("Poppins",0,1)
    text(g,label or str(year),0,-265,150,"ffffff")
    text(g,C.month_name[month].upper(),0,-125,70,"1d1b2e",False)
    for i,d in enumerate("MTWTFSS"): text(g,d,-300+i*100,-40,48,"8a8598",False)
    first,n=C.monthrange(year,month)
    for k in range(n):
        c=first+k;cx=-300+(c%7)*100;cy=55+(c//7)*78
        if mark==k+1: ell(g,cx,cy-18,44,40,"ffe14d")
        text(g,str(k+1),cx,cy,46,"1d1b2e",False)
    g.restore()
def week(g,pos,y=900):
    for i,d in enumerate(("FRI","SAT","SUN","MON","TUE","WED","THU")):
        x=130+i*137;box(g,x-62,y-70,124,140,24,"ffe14d" if i==int(round(pos))%7 else "ffffff");text(g,d,x,y+18,46,"1d1b2e",False)
def arc_to(g,p):
    x=130+(p%7)*137;ell(g,x,740+18*math.sin(p*9),38,38,"ff6b6b");stroke(g,[(x,778),(x,815)],"ffffff",12)
def confetti(g,t):
    rnd=random.Random(9)
    for i in range(70):
        x=rnd.uniform(0,1080);y=(rnd.uniform(0,1900)+t*rnd.uniform(250,600))%1900
        box(g,x,y,18,34,5,rnd.choice(("ffe14d","ff6b6b","6ec6ff","7ee081")),.9,False)
def draw(g,name,t,d):
    p=t/d
    if name in ("hook","end"):
        bg(g,"3a1c71","d76d77","5b2a5e");confetti(g,t)
        for k in range(5):
            u=(t*.9+k/5)%1;side=-1 if k%2 else 1
            g.save();g.translate(540+side*(150+650*u),940-520*u+900*u*u);g.rotate(side*u*3);box(g,-110,-130,220,260,20,"ffffff");box(g,-110,-130,220,60,20,"e0463e");g.restore()
        cal(g,540,950,.92+.05*abs(math.sin(t*5)),2021,1,label="????",rot=.05*math.sin(t*7))
        text(g,"YOU OWN 2027?" if name=="hook" else "DID YOU KEEP IT?",540,300,110 if name=="hook" else 96,"ffe14d")
    elif name=="drawer":
        bg(g,"2b5876","4e4376","3b3060")
        u=ease(p*1.6)
        cal(g,540,1150-420*u,.6,2021,1,label="????",rot=-.12+.04*math.sin(t*8))
        box(g,170,1060,740,370,30,"8a5a36");box(g,210,1100,660,130,20,"a06d45");ell(g,540,1165,60,26,"d9a441")
        text(g,"CHECK YOUR DRAWER",540,300,84,"ffffff")
    elif name in ("push","leap"):
        bg(g,"134e5e","71b280","2d5f4d")
        box(g,250,330,580,230,40,"ffffff")
        if name=="push":
            k=min(2,int(p*3));pos=k+ease(p*3-k)
            text(g,str(2021+min(3,int(pos+.5))),540,500,150,"1d1b2e",False);text(g,"+1 DAY",540,1150,150,"ffe14d")
        else:
            pos=3+2*ease(p*1.6);text(g,"LEAP 2024",540,485,90,"e0463e",False);text(g,"+2 DAYS",540,1150,150,"ff8a5c")
        week(g,pos);arc_to(g,pos)
    elif name=="seven":
        bg(g,"141e30","35577d","24344f")
        adds=[("2021",1),("2022",1),("2023",1),("2024",2),("2025",1),("2026",1)]
        shown=min(6,int(p*1.7*6)+1);tot=sum(v for _,v in adds[:shown])
        for i,(yr,v) in enumerate(adds[:shown]):
            x=240+(i%3)*300;y=380+(i//3)*230;box(g,x-125,y-90,250,180,28,"ff8a5c" if v==2 else "ffffff")
            text(g,yr,x,y-15,56,"1d1b2e",False);text(g,f"+{v}",x,y+62,72,"1d1b2e",False)
        text(g,f"= {tot}",540,990,260,"ffe14d")
        if p>.6: text(g,"ONE FULL WEEK",540,1180,96,"ffffff")
    elif name=="answer":
        bg(g,"f7971e","ffd200","c9771a");confetti(g,t)
        u=ease(p*4)
        cal(g,540,940,.92*(.6+.4*u),2021,1,mark=1,label="2021" if p<.55 else "2027",sq=1)
        text(g,"2021 = 2027",540,300,140,"ffffff")
    else:
        bg(g,"42275a","734b6d","4a2f55")
        cal(g,300,800,.46,2021,4,mark=4,label="2021",rot=-.05+.02*math.sin(t*9))
        cal(g,780,800,.46,2027,3,mark=28,label="2027",rot=.05-.02*math.sin(t*9))
        text(g,"EASTER MOVES",540,340,110,"ffe14d");text(g,"Apr 4",300,1170,70);text(g,"Mar 28",780,1170,70)
scenes,a=voice()
surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H)
print("seconds",len(a)/SR)
if sys.argv[1]=="stills":
    from PIL import Image
    sheet=Image.new("RGB",(360*5,640*2))
    for k,sc in enumerate(scenes):
        frame(sc,int(sc[2]*.8),surf);surf.write_to_png("s.png");sheet.paste(Image.open("s.png").resize((360,640)),((k%5)*360,(k//5)*640))
    frame(scenes[0],0,surf);surf.write_to_png("s.png");sheet.paste(Image.open("s.png").resize((360,640)),(1440,640))
    sheet.save("sheet.jpg");sys.exit()
exec("rng="+tail.split("rng=",1)[1].replace("Chocolate_Accident_Short.mp4","Old_Calendar_2027_Short.mp4"))
