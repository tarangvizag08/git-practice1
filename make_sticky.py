# Sticky note story. Reuses the helpers, voice, captions and render step in make.py.
src=open("make.py").read()
head,tail=src.split("scenes,a=voice()")
exec(head)
LINES=[("fail","This glue was a total failure."),
("silver","In 1968, a scientist named Spencer Silver tried to make a super strong glue."),
("weak","He made one so weak, you could peel it right off. And stick it again."),
("shelf","For years, nobody knew what to do with it."),
("choir","Then his coworker, Art Fry, got annoyed. His bookmarks kept falling out of his hymn book at choir."),
("idea","What if the bookmark could stick, and still come off?"),
("yellow","And why yellow? The lab next door only had yellow scrap paper!"),
("end","In 1980, sticky notes hit stores. So much for that failed glue.")]
YEL="ffe14d"
def note(g,x,y,s,rot=0,c=YEL):
    g.save();g.translate(x,y);g.rotate(rot);box(g,-s/2,-s/2,s,s,6,c);box(g,-s/2,-s/2,s,s*.2,3,"f2c830",line=False);g.restore()
def bottle(g,x,y,s=1):
    g.save();g.translate(x,y);g.scale(s,s);box(g,-55,-250,110,90,20,"e0463e");box(g,-140,-180,280,400,70,"f5f5fa");box(g,-110,-70,220,180,20,"4da6ff");text(g,"GLUE",0,50,80);g.restore()
def draw(g,name,t,d):
    p=t/d
    if name=="fail":
        bg(g,"ff7a59","c2416b","6d2e5c")
        bottle(g,540,1000,1.35)
        s=1+max(0,.5-t)*2.4
        g.save();g.translate(540,900);g.rotate(-.25);g.scale(s,s);box(g,-360,-100,720,200,30,"e0463e");text(g,"FAILED!",0,48,150);g.restore()
        note(g,200+t*40,450+math.sin(t*5)*30,170,.3+math.sin(t*4)*.15);note(g,880-t*40,520+math.cos(t*4)*30,140,-.3)
    elif name=="silver":
        bg(g,"24356b","4d6fb3","3a3f63")
        person(g,340,1010,t,1.15,shirt="e8e8f0",arm="hold")
        for i,c in enumerate(("4dff88","ff5d5d","4da6ff")):
            x=680+i*130;box(g,x-45,1010,90,190,30,"e8e8f0");box(g,x-37,1090,74,100,22,c,line=False)
            for j in range(3):
                u=(t*.9+j/3+i*.2)%1;ell(g,x+math.sin(u*9)*20,990-u*260,18*(1-u)+6,18*(1-u)+6,c,1-u)
        box(g,620,1195,420,240,12,"6d3b30");text(g,"1968",300,420,170,YEL);text(g,"SUPER GLUE?",700,590,84)
    elif name=="weak":
        bg(g,"1f7a8c","7cc6b5","2d5f5d")
        box(g,190,480,700,850,30,"c99a6b")
        u=(t*.7)%1;off=math.sin(u*math.pi)
        note(g,540+off*190,880-off*190,380,off*.5)
        ell(g,720+off*190,700-off*190,55,55,"f2b58a")
        text(g,"PEEL!" if u<.5 else "STICK!",540,400,170,"ffffff")
    elif name=="shelf":
        bg(g,"3b3b4f","6f6f86","45455a")
        for y in (650,1000,1350): box(g,120,y,840,40,10,"6d3b30")
        bottle(g,540,848,.65)
        for i in range(12):
            u=min(1,p*1.3);ell(g,200+(i*173)%680,300+(i*311)%900,10*u,10*u,"ffffff",.35,False)
        stroke(g,[(130,500),(300,650)],"ffffff",4,.6);stroke(g,[(130,500),(120,700)],"ffffff",4,.6);stroke(g,[(130,500),(220,650)],"ffffff",4,.6)
        text(g,"YEARS LATER..." if p>.45 else "?",540,420,110 if p>.45 else 260,YEL)
    elif name=="choir":
        bg(g,"5a2a6e","c2556b","4a2450")
        for x in (190,540,890):
            box(g,x-90,300,180,330,90,"ffd978");stroke(g,[(x,310),(x,620)],"5a2a6e",10);stroke(g,[(x-85,460),(x+85,460)],"5a2a6e",10)
        person(g,400,1010,t,1.15,shirt="4fa36b",arm="hold",mood="shock" if p>.5 else "ok")
        box(g,660,1070,300,190,14,"7a2630");stroke(g,[(810,1075),(810,1255)],"1d1b2e",8)
        for i in range(3):
            u=max(0,min(1,(p-.35-i*.12)*3));box(g,700+i*90+math.sin(u*9)*40,1040+u*370,44,130,6,"ffffff")
    elif name=="idea":
        bg(g,"b3432b","f29e4c","7a3b2e")
        person(g,540,1040,t,1.25,shirt="4fa36b",mood="idea" if p>.3 else "ok",arm="up")
        s=min(1,p*3)
        for i in range(10):
            a=i*math.pi/5;stroke(g,[(540+160*math.cos(a),380+160*math.sin(a)),(540+(160+80*s)*math.cos(a),380+(160+80*s)*math.sin(a))],YEL,18)
        note(g,540,380,240*s+1,math.sin(t*3)*.15)
    elif name=="yellow":
        bg(g,"0d1b3e","1f4e79","16324f")
        box(g,120,620,380,700,20,"6b708f");box(g,160,680,300,640,16,"3a3f63");text(g,"LAB",310,590,90)
        for i in range(14):
            u=(t*.55+i/14)%1;note(g,330+u*640,1000-math.sin(u*math.pi)*520+i%3*90,120,u*7+i)
        text(g,"WHY YELLOW?",540,330,110,YEL)
    else:
        bg(g,"ff9d4d","c2416b","6d2e5c")
        rnd=random.Random(2)
        for i in range(30):
            x=rnd.uniform(80,1000);y=rnd.uniform(520,1380);born=i*.022
            if p>born: note(g,x,y,170,rnd.uniform(-.35,.35),rnd.choice((YEL,YEL,"ff9ecb","8ee6a0")))
        text(g,"1980",540,300,190,YEL);text(g,"NOT SO FAILED",540,450,96)
exec("scenes,a=voice()"+tail.replace("Chocolate_Accident_Short.mp4","Sticky_Note_Short.mp4"))
