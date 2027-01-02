# Artemis III tanking test, planned no earlier than 6 Jan 2027. Facts checked 2 Jan 2027:
#   nasa.gov/missions/artemis/nasas-artemis-iii-short-stack-tanking-test-countdown-explained/
#     (short stack = core stage + 2 boosters, no spacer/Orion; no earlier than 6 Jan; count stops at T-30 s)
#   nasa.gov/blogs/missions/2026/12/28/artemis-iii-sls-short-stack-arrives-at-pad-for-tanking-test/
#     (at pad 39B 28 Dec; new liquid hydrogen couplings; leaks during Artemis I and II tanking)
#   newspaceeconomy.ca/2026/12/23/nasa-artemis-iii-short-stack-january-6-tanking-test/
#   en.wikipedia.org/wiki/Artemis_III (mission is a docking test in low Earth orbit)
import sys
src=open("make.py").read()
head,tail=src.split("scenes,a=voice()")
exec(head)
S=[("hook","See what's missing?","See what's missing?"),
("pad","NASA just parked its giant Artemis rocket on the launch pad, without a top.","NASA just parked its giant Artemis rocket on the pad without a top."),
("fill","As soon as January sixth, they'll fill it with super cold fuel.","As soon as January 6, they'll fill it with super cold fuel."),
("leak","Why? Hydrogen leaked while fueling the last two Artemis rockets.","Why? Hydrogen leaked while fueling the last two Artemis rockets."),
("fix","So engineers built new fuel connectors.","So engineers built new fuel connectors."),
("count","They'll count down to thirty seconds, then stop. No liftoff.","They'll count down to 30 seconds, then stop. No liftoff."),
("end","The top can wait. This test hunts for leaks.","The top can wait. This test hunts for leaks.")]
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
def sky(g,t,top="1c3f8f",bot="f0a35e",ground=True):
    bg(g,top,bot)
    rnd=random.Random(3)
    for i in range(45): ell(g,rnd.uniform(0,W),rnd.uniform(0,800),4,4,"ffffff",.4+.35*math.sin(t*5+i),False)
    for i in range(6):
        x=(rnd.uniform(0,W)+t*60)%(W+400)-200;y=rnd.uniform(850,1200)
        for dx,r in ((-70,45),(0,65),(75,40)): ell(g,x+dx,y,r*1.5,r*.6,"ffffff",.16,False)
    if ground:
        box(g,-20,1390,W+40,560,4,"3b2f45",1,False);box(g,-20,1390,W+40,26,4,"5d4a63",1,False)
def shaded(g,x,y,w,h,r,dark,light):
    gr=cairo.LinearGradient(x,0,x+w,0)
    for o,c in ((0,dark),(.38,light),(1,dark)): gr.add_color_stop_rgba(o,*col(c))
    g.new_sub_path()
    for cx,cy,a0 in ((x+w-r,y+r,-90),(x+w-r,y+h-r,0),(x+r,y+h-r,90),(x+r,y+r,180)):
        g.arc(cx,cy,r,math.radians(a0),math.radians(a0+90))
    g.close_path();g.set_source(gr);g.fill_preserve();g.set_source_rgba(*col("1d1b2e"));g.set_line_width(7);g.stroke()
def rocket(g,x,base,s,t,ghost=False,mark="?"):
    # core stage with flat top + two boosters
    g.save();g.translate(x,base);g.scale(s,s)
    if ghost:
        a=.65+.35*math.sin(t*9)
        g.set_dash([34,24],t*90);g.set_source_rgba(*col("ffe14d",a));g.set_line_width(13)
        g.move_to(-105,-905);g.line_to(-105,-1060);g.curve_to(-100,-1150,-45,-1230,0,-1290);g.curve_to(45,-1230,100,-1150,105,-1060);g.line_to(105,-905);g.stroke();g.set_dash([])
        if mark: text(g,mark,0,-990,170,"ffe14d",a=a)
    shaded(g,-105,-900,210,840,18,"a84f1c","f08a36")
    box(g,-105,-912,210,34,10,"6b6f86")
    for yy in (-640,-300): stroke(g,[(-103,yy),(103,yy)],"8c3f14",9)
    for d in (-1,1):
        bx=d*160-48
        shaded(g,bx,-700,96,660,14,"9aa0b8","ffffff")
        g.move_to(bx,-697);g.curve_to(bx+8,-780,bx+30,-820,bx+48,-840);g.curve_to(bx+66,-820,bx+88,-780,bx+96,-697);g.close_path();fill(g,"e6e8f2")
        for yy in (-520,-300): box(g,bx,yy,96,18,3,"3a3f55",1,False)
        g.move_to(bx+10,-40);g.line_to(bx+86,-40);g.line_to(bx+102,20);g.line_to(bx-6,20);g.close_path();fill(g,"3a3f55")
    for d in (-48,48):
        g.move_to(d-24,-60);g.line_to(d+24,-60);g.line_to(d+40,14);g.line_to(d-40,14);g.close_path();fill(g,"4a4e66")
    g.restore()
def tower(g,x,base,h,t):
    for d in (0,130): stroke(g,[(x+d,base),(x+d,base-h)],"c2463c",18)
    for i in range(int(h//110)):
        y=base-i*110;stroke(g,[(x,y),(x+130,y-110)],"c2463c",9);stroke(g,[(x,y-110),(x+130,y-110)],"c2463c",9)
    ell(g,x+65,base-h-20,17,17,"ff5d5d",.4+.6*(int(t*3)%2))
def tank(g,x,y,w,h,level,c,t):
    box(g,x,y,w,h,70,"eef1fa")
    top=y+h-h*level
    g.save();g.rectangle(x+5,top,w-10,h*level);g.clip();box(g,x+8,y+8,w-16,h-16,62,c,1,False);g.restore()
    if level>.03:
        for i in range(9):
            u=(t*.8+i/9)%1;yy=y+h-u*h*level
            ell(g,x+40+(i*71)%(w-80),yy,12,12,"ffffff",.6,False)
def pipe(g,y,gap,c):
    box(g,-40,y-75,520-gap,150,20,"7d8299");box(g,600+gap,y-75,540,150,20,"7d8299")
    box(g,440-gap,y-125,80,250,22,c);box(g,560+gap,y-125,80,250,22,c)
def draw(g,name,t,d):
    p=t/d
    if name=="hook":
        sky(g,t);z=1.16-.16*ease(t/.9)
        tower(g,805,1420,1050,t);rocket(g,480,1420,.75*z**.4,t,ghost=True)
        s=1+.04*math.sin(t*11);g.save();g.translate(540,230);g.scale(s,s)
        text(g,"WHERE'S THE",0,-10,115);text(g,"TOP?",0,155,185,"ffe14d");g.restore()
    elif name=="pad":
        sky(g,t,"2458a8","ffd08a");u=ease(p*1.5)
        x=-260+720*u;tower(g,805,1420,1050,t);rocket(g,x,1310,.62,t,ghost=p>.6,mark="")
        box(g,x-230,1320,460,60,14,"6b6f86")
        for d_ in (-175,175):
            box(g,x+d_-85,1375,170,75,36,"2c2f45")
            for k in range(3): ell(g,x+d_-52+k*52+6*math.sin(t*14+k),1413,19,19,"8d93ab")
        text(g,"NO TOP",540,330,185,"ffe14d");text(g,"PAD 39B, FLORIDA",540,450,68)
    elif name=="fill":
        bg(g,"0b1a44","1f5f99")
        text(g,"JAN 6",540,300,200,"ffe14d");text(g,"OR LATER",540,405,75)
        tank(g,340,520,400,340,ease(p*1.5),"7ec8ff",t);tank(g,340,895,400,520,ease((p-.12)*1.35),"ff9d4d",t)
        text(g,"OXYGEN",540,715,75,"ffffff");text(g,"HYDROGEN",540,1180,75,"ffffff")
        rnd=random.Random(9)
        for i in range(30):
            x=rnd.uniform(60,1020);y=(rnd.uniform(0,1500)+t*120)%1500
            if x<300 or x>780:
                for a in range(3):
                    an=a*math.pi/3;stroke(g,[(x-18*math.cos(an),y-18*math.sin(an)),(x+18*math.cos(an),y+18*math.sin(an))],"dff3ff",5,.8)
    elif name=="leak":
        bg(g,"3a1030","8a2f4a");sh=7*math.sin(t*45)
        g.save();g.translate(0,sh);pipe(g,930,34,"c9ccd8")
        rnd=random.Random(2)
        for i in range(34):
            u=(t*1.5+rnd.random())%1;vx=rnd.uniform(-1,1);side=1 if i%2 else -1
            ell(g,540+vx*140*u,930+side*(60+420*u),18+46*u,18+46*u,"dff3ff",.75*(1-u),False)
        g.restore()
        s=1+.07*max(0,math.sin(t*12));g.save();g.translate(540,340);g.scale(s,s);text(g,"LEAK!",0,50,230,"ffe14d");g.restore()
        box(g,130,1330,820,120,60,"1d1b2e");text(g,"ARTEMIS I AND II",540,1414,72,"ffffff",False)
    elif name=="fix":
        bg(g,"0f3d3a","2f8f7a");u=ease(p*2.2);pipe(g,930,34+300*(1-u) if p<.45 else 34*(1-ease((p-.45)*4)),"ffe14d")
        text(g,"NEW",540,340,200,"ffe14d");text(g,"CONNECTORS",540,500,125)
        if p>.6:
            v=ease((p-.6)*3)
            for i in range(12):
                a=i*math.pi/6+t;stroke(g,[(540+(150+90*v)*math.cos(a),930+(150+90*v)*math.sin(a)),(540+(200+180*v)*math.cos(a),930+(200+180*v)*math.sin(a))],"ffffff",16,1-v*.6)
            stroke(g,[(430,1230),(515,1315),(680,1135)],"7dff9e",46,v)
    elif name=="count":
        bg(g,"140c2e","3a2350")
        sec=int(round(600-570*ease(p*1.5)));stopped=sec<=30
        box(g,120,560,840,360,60,"e0463e" if stopped else "23264a")
        text(g,"T-%02d:%02d"%(sec//60,sec%60),540,800,175,"ffffff",False)
        text(g,"COUNTDOWN",540,390,130,"ffe14d")
        if stopped:
            s=.7+.3*ease((p-.66)*5);g.save();g.translate(540,1190);g.scale(s,s)
            g.new_sub_path()
            for i in range(8):
                a=math.pi/8+i*math.pi/4;g.line_to(220*math.cos(a),220*math.sin(a))
            g.close_path();fill(g,"e0463e");text(g,"STOP",0,45,135);g.restore()
        else: rocket(g,540,1440,.38,t)
    else:
        sky(g,t);tower(g,805,1420,1050,t);rocket(g,480,1420,.75+.03*ease((p-.6)*2.5),t,ghost=True)
        text(g,"LEAK HUNT",540,250,150,"ffe14d")
scenes,a=voice()
surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H)
print("seconds",len(a)/SR)
if sys.argv[1]=="stills":
    from PIL import Image
    sheet=Image.new("RGB",(360*7,640*3))
    for row,fr in enumerate((.12,.55,.95)):
        for k,sc in enumerate(scenes):
            frame(sc,int(sc[2]*fr),surf);surf.write_to_png("s.png");sheet.paste(Image.open("s.png").resize((360,640)),(k*360,row*640))
    sheet.save("sheet.jpg");frame(scenes[0],0,surf);surf.write_to_png("s.png");sys.exit()
exec("rng="+tail.split("rng=",1)[1].replace("Chocolate_Accident_Short.mp4","Rocket_No_Top_Short.mp4"))
