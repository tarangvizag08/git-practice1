# "2027 is a prime year". Facts checked 1 Jan 2027:
#   equationencyclopedia.com/articles/is-2027-a-prime-number and primenumberchecker.net/is-2027-a-prime-number
#   plus trial division in code (2017, 2027, 2029 prime; 2018-2026 and 2028 not).
import sys
src=open("make.py").read()
head,tail=src.split("scenes,a=voice()")
exec(head)
S=[("hook","Can you break your year?","Can you break your year?"),
("split","Try splitting twenty twenty seven into equal groups.","Try splitting 2027 into equal groups."),
("small","Twos? One left over. Threes? Two. Sevens? Four.","Twos? 1 left over. Threes? 2. Sevens? 4."),
("all","Test every prime up to forty three. All fourteen fail.","Test every prime up to 43. All 14 fail."),
("prime","Because twenty twenty seven is a prime number.","Because 2027 is a prime number."),
("years","The last prime year was twenty seventeen. The next? Twenty twenty nine.","The last prime year was 2017. The next? 2029."),
("end","So no, you can't break it.","So no, you can't break it.")]
def voice():
    k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin");scenes=[];audio=[]
    for name,say,cap in S:
        s,sr=k.create(say,voice="am_michael",speed=1.1,lang="en-us")
        nz=np.where(np.abs(s)>0.01)[0];s=s[nz[0]:nz[-1]+1]
        n=round((len(s)/SR+0.22)*FPS);a=np.zeros(int(n*SR/FPS));a[:len(s)]=s[:len(a)]
        scenes.append((name,cap,n,len(s)/SR));audio.append(a)
        print(name,round(len(s)/SR,2))
    return scenes,np.concatenate(audio)
def ease(u): u=max(0,min(1,u));return u*u*(3-2*u)
def back(g,top,bot,t):
    bg(g,top,bot);rnd=random.Random(8)
    for i in range(34):
        x=rnd.uniform(40,1040);y=(rnd.uniform(0,1920)-t*rnd.uniform(30,90))%1920
        text(g,rnd.choice("23571"),x,y,rnd.uniform(40,90),"ffffff",False,.09)
def bigyear(g,x,y,size,t,c="ffffff",shake=0):
    text(g,"2027",x+shake*math.sin(t*55),y+shake*math.cos(t*47),size,c)
def hammer(g,x,y,a):
    g.save();g.translate(x,y);g.rotate(a)
    box(g,-22,-330,44,330,20,"b0845a");box(g,-140,-440,280,150,30,"8d93ab");g.restore()
def blocks(g,per,u,t):
    # 2027 = rows*per + rest, drawn as groups
    rest=2027%per
    for i in range(per):
        x=540+(i-(per-1)/2)*(860/per);h=420*ease(u*1.4)
        box(g,x-370/per,1240-h,740/per,h,18,"4da6ff")
        if u>.5: text(g,str(2027//per),x,1200-h,min(90,260/per*1.5),"ffffff")
    if u>.6:
        for j in range(rest):
            ell(g,540+(j-(rest-1)/2)*90,1350+14*math.sin(t*9+j),36,36,"ff5d5d")
def draw(g,name,t,d):
    p=t/d
    if name=="hook":
        back(g,"e0463e","6d1f4e",t)
        s=1+.05*math.sin(t*12);g.save();g.translate(540,860);g.scale(s,s);bigyear(g,0,90,370,t,"ffe14d",shake=14*max(0,p-.45));g.restore()
        hammer(g,880,1330,-1.3*ease((p-.15)*1.6)+.25)
        text(g,"CAN YOU",540,340,170);text(g,"BREAK IT?",540,520,170,"ffe14d")
    elif name=="split":
        back(g,"14285a","2d5fa8",t)
        n=[2,3,4,5][min(3,int(p*4))]
        text(g,"EQUAL",540,310,150,"ffe14d");text(g,"GROUPS?",540,470,150,"ffe14d")
        bigyear(g,540,640,140,t);blocks(g,n,(p*4)%1*.5+.5 if p<1 else 1,t)
    elif name=="small":
        back(g,"2a1650","6b3aa0",t)
        k=0 if p<.4 else (1 if p<.7 else 2); per=(2,3,7)[k]
        u=(p-(0,.4,.7)[k])/(.4,.3,.3)[k]
        text(g,"GROUPS OF %d"%per,540,340,115,"ffe14d");blocks(g,per,.55+u,t)
        text(g,"%d LEFT OVER"%(2027%per),540,560,100,"ff8a8a")
    elif name=="all":
        back(g,"0f3d3a","2f8f7a",t)
        text(g,"EVERY PRIME",540,310,120,"ffe14d");text(g,"UP TO 43",540,450,130,"ffe14d")
        P=[2,3,5,7,11,13,17,19,23,29,31,37,41,43]
        done=int(ease(p*1.15)*14+.001)
        for i,q in enumerate(P):
            x=190+(i%4)*233;y=630+(i//4)*200
            if i>=12: x=423+(i-12)*233
            hit=i<done
            box(g,x-100,y-80,200,160,30,"e0463e" if hit else "fffaf0")
            text(g,str(q),x,y+(0 if hit else 30),70 if hit else 85,"ffffff" if hit else "1d1b2e",False)
            if hit: text(g,"left %d"%(2027%q),x,y+58,42,"ffe14d",False)
    elif name=="prime":
        back(g,"ff9d2e","c2416b",t)
        for i in range(14):
            a=i*math.pi/7+t*.5;g.move_to(540,880);g.line_to(540+1600*math.cos(a),880+1600*math.sin(a));g.line_to(540+1600*math.cos(a+.2),880+1600*math.sin(a+.2));g.close_path();fill(g,"ffffff",.10,False)
        s=.6+.4*ease(p*3)+.03*math.sin(t*9);g.save();g.translate(540,880);g.scale(s,s);bigyear(g,0,0,380,t);text(g,"PRIME!",0,260,240,"ffe14d");g.restore()
        text(g,"ONLY 1 AND ITSELF",540,390,84)
    elif name=="years":
        back(g,"14285a","4a2a7a",t)
        text(g,"PRIME YEARS",540,340,125,"ffe14d")
        for i,(yr,when,c) in enumerate((("2017",0,"4fa36b"),("2027",.15,"e0463e"),("2029",.68,"ff9d2e"))):
            if p<when: continue
            u=ease((p-when)*6);y=640+i*290
            if u>.2: box(g,540-340*u,y-110,680*u,220,50,c)
            if u>.8: text(g,yr,540,y+55,160)
        stroke(g,[(140,640),(140,640+580*ease(p*1.3))],"ffffff",18,.7)
    else:
        back(g,"e0463e","6d1f4e",t)
        bigyear(g,540,950,370,t,"ffe14d")
        hammer(g,880,1330,.25-1.3*(1-ease(p*2)))
        text(g,"UNBREAKABLE",540,450,120)
        for i in range(8):
            a=.4+i*.33;stroke(g,[(760+90*math.cos(a+3),1000+90*math.sin(a+3)),(760+(140+60*p)*math.cos(a+3),1000+(140+60*p)*math.sin(a+3))],"ffffff",14,max(0,1-p))
scenes,a=voice()
surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H)
print("seconds",len(a)/SR)
if sys.argv[1]=="stills":
    from PIL import Image
    sheet=Image.new("RGB",(360*7,640*3))
    for row,fr in enumerate((.12,.55,.95)):
        for k,sc in enumerate(scenes):
            frame(sc,int(sc[2]*fr),surf);surf.write_to_png("s.png");sheet.paste(Image.open("s.png").resize((360,640)),(k*360,row*640))
    sheet.save("sheet.jpg");sys.exit()
exec("rng="+tail.split("rng=",1)[1].replace("Chocolate_Accident_Short.mp4","Prime_Year_2027_Short.mp4"))
