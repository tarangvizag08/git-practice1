# Original story character "Volt", a phone battery. Reuses helpers, voice, captions and render from make.py.
src=open("make.py").read()
head,tail=src.split("scenes,a=voice()")
exec(head)
LINES=[("one","He had one percent left."),
("meet","This is Volt. He lives inside your phone."),
("night","And you are watching videos, at three in the morning."),
("scream","Volt screams, plug me in! You keep scrolling."),
("deal","Volt offers a deal. Lock the screen, and I will love you forever."),
("more","You say, okay, just one more video. It is forty seven minutes long."),
("fire","So he starts firing people. Goodbye, brightness!"),
("fire2","Goodbye, Wi Fi! Goodbye, that one app you never open!"),
("camera","He is sweating. He is shaking. And then, you open the camera."),
("shock","The camera? Now?!"),
("life","His whole life flashes before him. His first charge. His first crack. The day you dropped him in the toilet."),
("stand","Finally, you stand up. You grab the charger. You plug it in."),
("search","But wait. Where is the charger? Under the pillow? Behind the bed? In the fridge? Why is it in the fridge?"),
("saved","Volt is saved! He cries. He dances. He is a new battery."),
("switch","Then he looks at the wall. The switch is off."),
("end","So now, once again,")]
def volt(g,x,y,t,s=1,level=.05,mood="ok",shake=0):
    g.save();g.translate(x+math.sin(t*47)*shake,y+math.sin(t*3)*8);g.scale(s,s)
    for side in (-1,1):
        stroke(g,[(side*170,30),(side*260,-60 if mood in("happy","shock") else 120)],"1d1b2e",34)
        stroke(g,[(side*80,250),(side*100,360)],"1d1b2e",40)
    box(g,-60,-300,120,70,18,"c9cbd6");box(g,-180,-250,360,500,70,"f5f5fa")
    c="ff4444" if level<.3 else "55dd66";h=440*max(level,.07);box(g,-150,220-h,300,h,30,c,line=False)
    big=mood=="shock"
    for side in (-1,1):
        ell(g,side*70,-90,52,62 if big else 48,"ffffff");stroke(g,[(side*70,-90),(side*70,-88)],"1d1b2e",22 if big else 36)
    if mood in("shock","cry"):ell(g,0,50,55,75 if big else 45,"7a2630")
    elif mood=="happy":box(g,-90,20,180,80,40,"7a2630")
    else:stroke(g,[(-60,50),(0,30),(60,50)],"1d1b2e",16)
    if mood in("cry","sweat","shock"):
        for side in (-1,1):
            u=(t*1.4+side*.3)%1;ell(g,side*(150+u*40),-120+u*200,16,26,"6ec6ff",1-u*.5)
    g.restore()
def draw(g,name,t,d):
    p=t/d;fl=int(t*5)%2
    if name=="one":
        bg(g,"b3122b" if fl else "7a0c1f","35060f","23040a");volt(g,540,980,t,1.3,.03,"shock",12);text(g,"1% LEFT!",540,380,200,"ffe14d")
    elif name=="meet":
        bg(g,"24356b","4d6fb3","3a3f63");box(g,200,430,680,950,90,"1d1b2e");box(g,235,480,610,850,50,"9fd8ff");volt(g,540,1000,t,.95,.2,"ok");text(g,"THIS IS VOLT",540,350,110,"ffffff")
    elif name=="night":
        bg(g,"0b0d24","1b1f4a","10122e");ell(g,880,330,80,80,"f4f1c9")
        person(g,540,1040,t,1.25,shirt="6a5acd",arm="hold");box(g,690,930,120,220,24,"1d1b2e");box(g,702,945,96,190,14,"9fd8ff")
        text(g,"3:00 AM",420,380,170,"ff6b6b")
    elif name=="scream":
        bg(g,"d1451f","ff8a3d","8a3b20");volt(g,540,1040,t,1.2,.05,"shock",16);z=1+.12*math.sin(t*14)
        g.save();g.translate(540,390);g.scale(z,z);text(g,"PLUG ME IN!",0,0,140,"ffe14d");g.restore()
    elif name in("fire","fire2"):
        bg(g,"333a4d","59627a","3a4054");volt(g,300,1060,t,.85,.05,"sweat",5)
        items=["BRIGHTNESS"] if name=="fire" else ["WI-FI","THAT ONE APP"]
        for i,w in enumerate(items):
            u=max(0,min(1,(p-i*.3)*1.6));x=640+u*190;y=650+i*320-u*130
            g.save();g.translate(x,y);g.rotate(u*2);box(g,-230,-90,460,180,40,("ffd23f","4da6ff")[i]);text(g,w,0,22,56);g.restore()
        text(g,"YOU'RE FIRED!",540,350,120,"ff6b6b")
    elif name=="deal":
        bg(g,"5a2a6e","c2556b","4a2450");volt(g,540,1060,t,1.2,.05,"cry",4);text(g,"PLEASE!",540,380,180,"ffffff")
    elif name=="more":
        bg(g,"0b0d24","1b1f4a","10122e");box(g,200,500,680,760,70,"1d1b2e");box(g,240,540,600,680,40,"f5f5fa")
        g.move_to(470,780);g.line_to(470,980);g.line_to(650,880);g.close_path();g.set_source_rgb(1,.27,.27);g.fill()
        box(g,300,1110,480,24,12,"c9cbd6");box(g,300,1110,480*max(p,.05)*.2,24,12,"ff4444",line=False);text(g,"47:00",540,390,190,"ffe14d")
    elif name=="search":
        bg(g,"1f7a8c","7cc6b5","2d5f5d");i=min(3,int(p*4.6))
        if i==0:box(g,230,850,620,300,150,"ffffff");w="PILLOW?"
        elif i==1:box(g,170,900,740,220,30,"8a5a44");box(g,170,720,90,400,30,"6d3b30");w="BED?"
        else:
            box(g,330,520,420,780,40,"e8eef5");stroke(g,[(330,800),(750,800)],"1d1b2e",10);stroke(g,[(690,860),(690,1020)],"1d1b2e",20);w="FRIDGE?" if i==2 else "WHY?!"
        if i==3:stroke(g,[(440,1000),(520,1100),(470,1180),(620,1160)],"1d1b2e",20);box(g,600,1120,90,80,16,"f5f5fa")
        person(g,160,1180,t,.7,shirt="6a5acd",mood="shock");text(g,w,540,370,170,"ffe14d")
    elif name=="camera":
        bg(g,"24242f","44445a","2c2c3a");volt(g,540,1100,t,.9,.03,"sweat",4+p*18)
        if p>.6:
            u=min(1,(p-.6)*5);box(g,340,330,400,290,50,"c9cbd6");ell(g,540,475,110*u,110*u,"1d1b2e");ell(g,540,475,60*u,60*u,"4da6ff")
    elif name=="shock":
        bg(g,"ffffff" if fl else "ffe14d","ff4d4d","8a1c2b");volt(g,540,950,t,1.9,.02,"shock",26);text(g,"NOW?!",540,300,210,"ff4444")
    elif name=="life":
        bg(g,"6b5636","b59a6a","5d4a30");i=min(2,int(p*3.3))
        box(g,130,380,820,900,30,"fff6dd")
        if i==0:volt(g,540,880,t,.8,1,"happy");cap="FIRST CHARGE"
        elif i==1:
            volt(g,540,880,t,.8,.6,"cry");stroke(g,[(250,400),(520,700),(420,820),(720,1250)],"1d1b2e",12);cap="FIRST CRACK"
        else:
            volt(g,540,780+math.sin(t*4)*20,t,.7,.3,"shock",6);box(g,200,960,680,250,110,"4da6ff");cap="THE TOILET"
        text(g,cap,540,330,100,"ffffff")
    elif name=="stand":
        bg(g,"1f7a8c","7cc6b5","2d5f5d");person(g,330,1040,t,1.15,shirt="6a5acd",arm="hold")
        u=min(1,p*1.3);x=950-u*360;stroke(g,[(1080,1300),(x+120,1150),(x+40,990)],"1d1b2e",24);box(g,x-60,950,110,80,18,"f5f5fa");box(g,x-100,970,50,40,6,"c9cbd6")
        text(g,"HOPE!",540,380,170,"ffe14d")
    elif name=="saved":
        bg(g,"1f9d55","8ee6a0","2d6b45")
        rnd=random.Random(4)
        for i in range(40):
            x=rnd.uniform(40,1040);y=(rnd.uniform(0,1500)+t*350)%1500;box(g,x,y,26,44,6,rnd.choice(("ffe14d","ff9ecb","4da6ff")),line=False)
        g.save();g.translate(540,950);g.rotate(math.sin(t*9)*.18);volt(g,0,0,t,1.25,min(1,.1+p),"happy");g.restore();text(g,"SAVED!",540,330,200,"ffffff")
    elif name=="switch":
        bg(g,"2a2a33","50505f","33333d");box(g,340,430,400,500,40,"f5f5fa");box(g,450,540,180,280,30,"c9cbd6");box(g,465,690,150,115,20,"6b708f");text(g,"OFF",540,1050,170,"ff4444")
        volt(g,230,1220,t,.55,.04,"shock" if p>.6 else "happy",14 if p>.6 else 0)
    else:
        bg(g,"b3122b" if fl else "7a0c1f","35060f","23040a");volt(g,540,980,t,1.3,.03,"cry",12);text(g,"AGAIN?!",540,380,200,"ffe14d")
exec("scenes,a=voice()"+tail.replace("Chocolate_Accident_Short.mp4","Volt_One_Percent_Short.mp4"))
