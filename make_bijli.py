# Hinglish story with 3D characters (char3d.c) on 2D backgrounds. Helpers come from make.py.
src=open("make.py").read()
head,tail=src.split("scenes,a=voice()")
exec(head)
# name, Hindi text for the voice, Roman Hinglish caption
S=[("off","लाइट चली गई!","Light chali gayi!"),
("two","और फ़ोन में सिर्फ़ दो परसेंट।","Aur phone mein sirf 2 percent."),
("panic","वोल्ट बोला, भाई, आज तो गए।","Volt bola, bhai, aaj toh gaye."),
("save","उसने सब बंद कर दिया। वाई फ़ाई, ब्लूटूथ, यहाँ तक कि अपने सपने भी।","Usne sab band kar diya. Wi-Fi, Bluetooth, yahan tak ki apne sapne bhi."),
("candle","घबराकर उसने मोमबत्ती से पूछा, तुम चार्जर हो क्या?","Ghabrake usne mombatti se poocha, tum charger ho kya?"),
("idea","तभी उसे याद आया। पावर बैंक!","Tabhi usse yaad aaya. Power bank!"),
("sleep","लेकिन पावर बैंक सो रहा था।","Lekin power bank so raha tha."),
("wake","उठ जा भाई, इमरजेंसी है!","Uth ja bhai, emergency hai!"),
("ask","पावर बैंक बोला, पिछली बार मुझे चार्ज किसने किया था?","Power bank bola, last time mujhe charge kisne kiya tha?"),
("quiet","सन्नाटा।","Sannata."),
("how","वोल्ट बोला, वो सब छोड़। तेरे पास कितना है?","Volt bola, woh sab chhod. Tere paas kitna hai?"),
("one","एक परसेंट।","Ek percent."),
("cry","दोनों गले लगकर रोने लगे।","Dono gale lagke rone lage."),
("will","पावर बैंक बोला, अगर मैं न बचा, तो मेरी केबल तू रख लेना।","Power bank bola, agar main na bacha, toh meri cable tu rakh lena."),
("pray","दोनों ने दुआ माँगी। हे बिजली देवी, बस पाँच मिनट!","Dono ne dua maangi. He Bijli Devi, bas paanch minute!"),
("on","तभी लाइट आ गई! सब खुश!","Tabhi light aa gayi! Sab khush!"),
("end","फ़ोन चार्ज पर लगाया, और,","Phone charge pe lagaya, aur...")]
LINES=[(n,r) for n,h,r in S]
def voice():
    k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin");scenes=[];audio=[]
    for name,hi,roman in S:
        s,sr=k.create(hi,voice="hm_omega",speed=1.1,lang="hi")
        nz=np.where(np.abs(s)>0.01)[0];s=s[nz[0]:nz[-1]+1]
        n=round((len(s)/SR+0.35)*FPS);a=np.zeros(int(n*SR/FPS));a[:len(s)]=s[:len(a)]
        scenes.append((name,roman,n,len(s)/SR));audio.append(a)
        e=np.array([np.sqrt(np.mean(a[int(i*SR/FPS):int((i+1)*SR/FPS)+1]**2)) for i in range(n)]);env[name]=np.clip(e/(e.max()+1e-9)*1.4,0,1)
    return scenes,np.concatenate(audio)
env={};cache={}
rt=subprocess.Popen(["./char3d"],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
def ch(g,who,cx,feet,s,t,mood=0,level=.05,yaw=0,arms=(-.7,-.7),mouth=0,shake=0):
    key=(who,cx,int(t*15+1e-6))
    if key not in cache:
        tq=key[2]/15;blink=1 if (tq%2.7)>.12 else .1
        rt.stdin.write(f"{who} {mood} {level} {yaw} {arms[0]} {arms[1]} {mouth} {blink} {tq}\n".encode());rt.stdin.flush()
        buf=bytearray(rt.stdout.read(480*600*4))
        cache.clear() if len(cache)>6 else None
        cache[key]=(cairo.ImageSurface(cairo.FORMAT_ARGB32,480,600,memoryview(buf),1920),buf)
    sp=cache[key][0]
    k=2.7/480;footpx=600/2+(1.27-0.1)/k
    ell(g,cx,feet,190*s,34*s,"000000",.35,False)
    g.save();g.translate(cx+math.sin(t*47)*shake,feet);g.scale(s,s);g.set_source_surface(sp,-240,-footpx*.985);g.paint();g.restore()
def room(g,lit=False,candle=True,t=0):
    bg(g,*(("ffd98a","ffb36b","a9603a") if lit else ("0d1030","1d2350","141226")))
    box(g,110,380,330,420,20,"9fd8ff" if lit else "25306b");stroke(g,[(275,380),(275,800)],"1d1b2e",12);stroke(g,[(110,590),(440,590)],"1d1b2e",12)
    if lit:
        stroke(g,[(760,0),(760,260)],"1d1b2e",10);ell(g,760,330,75,85,"fff3a0")
        for i in range(10):
            a=i*math.pi/5;stroke(g,[(760+120*math.cos(a),330+120*math.sin(a)),(760+185*math.cos(a),330+185*math.sin(a))],"ffffff",12)
    else:
        ell(g,370,470,38,38,"f4f1c9")
        if candle:
            for r,al in ((230,.07),(150,.1),(90,.14)): ell(g,900,1010,r,r,"ffb347",al,False)
            box(g,872,1060,56,200,10,"f5f0dc");ell(g,900,1020+math.sin(t*17)*5,26,48+math.sin(t*23)*6,"ffb347",line=False);ell(g,900,1035,12,22,"fff3a0",line=False)
def draw(g,name,t,d):
    if name!=draw.last: cache.clear();draw.last=name
    p=t/d;fr=env.get(name);m=float(fr[min(len(fr)-1,int(t*FPS))]) if fr is not None else .5
    bob=math.sin(t*5)*.05
    if name=="off":
        if t<.45: room(g,True);ch(g,0,540,1420,1.6,t,0,.6,arms=(-.7,-.7))
        else: room(g,False,False,t);ch(g,0,540,1420,1.75,t,2,.03,arms=(.9,.9),mouth=m,shake=10);text(g,"LIGHT GAYI!",540,300,140,"ffe14d")
    elif name=="two":
        room(g,t=t);ch(g,0,520,1420,1.6,t,1,.04,yaw=bob*4,mouth=m*.4);text(g,"2%",540,330,260,"ff6b6b")
    elif name=="panic":
        room(g,t=t);ch(g,0,520,1420,1.55+p*.3,t,1,.04,yaw=.3,arms=(1.1,1.1),mouth=m,shake=6)
    elif name=="save":
        room(g,t=t);ch(g,0,360,1420,1.35,t,1,.04,yaw=-.35,arms=(-.4,.5),mouth=m)
        for i,w in enumerate(("WI-FI","BLUETOOTH","SAPNE")):
            u=(p-.22-i*.22)*4
            if u>0:
                y=420+i*230;box(g,560,y,420,150,75,"3a3f63");text(g,w,770,y+100,62,"ffffff")
                if u>.5: stroke(g,[(590,y+75),(950,y+75)],"ff4444",22)
    elif name=="candle":
        room(g,t=t);ch(g,0,520,1420,1.4,t,1,.04,yaw=.55,arms=(-.7,.5),mouth=m);text(g,"CHARGER HO?",540,320,130,"ffe14d")
    elif name=="pray":
        room(g,t=t);ch(g,1,710,1420,1.25,t,4,.25,yaw=-.25,arms=(.5,.5),mouth=m*.5);ch(g,0,320,1420,1.2,t,4,.03,yaw=.25,arms=(.5,.5),mouth=m)
        text(g,"HE BIJLI DEVI!",540,320,120,"ffe14d")
    elif name=="idea":
        room(g,t=t);ch(g,0,520,1420,1.6,t,0 if p>.4 else 1,.04,arms=(-.7,1.3 if p>.4 else -.7),mouth=m)
        if p>.55: z=1+.08*math.sin(t*14);g.save();g.translate(540,340);g.scale(z,z);text(g,"POWER BANK!",0,0,130,"ffe14d");g.restore()
    elif name=="sleep":
        room(g,t=t);box(g,130,1210,820,190,60,"7a3b5e");ch(g,1,540,1260,1.55,t,4,.25,yaw=.2,arms=(-1.1,-1.1),mouth=.15+.15*math.sin(t*3))
        for i in range(3):
            u=(t*.6+i/3)%1;text(g,"Z",700+u*200,760-u*420,60+u*90,"ffffff")
    elif name=="wake":
        room(g,t=t);ch(g,1,720,1420,1.3,t,4 if p<.6 else 0,.25,yaw=-.45,mouth=.1,shake=14)
        ch(g,0,300,1420,1.15,t,1,.04,yaw=.55,arms=(-.5,.3),mouth=m,shake=6);text(g,"UTH JA!",540,320,160,"ff6b6b")
    elif name=="ask":
        room(g,t=t);ch(g,1,540,1420,1.75,t,1,.25,yaw=bob*3,arms=(-.5,.6),mouth=m);text(g,"KISNE KIYA THA?",540,320,104,"ffe14d")
    elif name=="quiet":
        room(g,t=t);ch(g,1,720,1420,1.2,t,1,.25,yaw=-.4,mouth=0);ch(g,0,300,1420,1.15,t,0,.04,yaw=-.5 if p>.4 else .5,mouth=0);text(g,". . .",540,420,200,"ffffff")
    elif name in("how","one"):
        room(g,t=t)
        ch(g,1,720,1420,1.25,t,1,.25,yaw=-.45,mouth=m if name=="one" else 0)
        ch(g,0,310,1420,1.2,t,1,.04,yaw=.5,arms=(-.7,.4),mouth=m if name=="how" else (.9 if p>.6 else 0))
        if name=="one": text(g,"1%",720,520,230,"ff6b6b")
    elif name in("cry","will"):
        room(g,t=t);sw=math.sin(t*3)*14
        ch(g,1,665+sw,1420,1.3,t,1,.25,yaw=-.35,arms=(.2,-.3),mouth=m if name=="will" else .5+.3*math.sin(t*9))
        ch(g,0,385+sw,1420,1.25,t,1,.03,yaw=.4,arms=(-.3,.2),mouth=.4 if name=="will" else .5+.3*math.sin(t*11))
        if name=="will": text(g,"MERI CABLE...",540,330,120,"ffffff")
    elif name=="on":
        room(g,True);j=abs(math.sin(t*7))*90
        ch(g,1,720,1420-j,1.25,t,0,1,yaw=-.3,arms=(1.2,1.2),mouth=max(m,.5));ch(g,0,310,1420-abs(math.cos(t*7))*90,1.2,t,0,1,yaw=.3,arms=(1.2,1.2),mouth=max(m,.5))
        text(g,"LIGHT AA GAYI!",540,300,115,"ffffff")
    else:
        if p<.7: room(g,True);ch(g,0,540,1420,1.7,t,0,.3,arms=(-.2,-.2),mouth=m*.6)
        else: room(g,False,False);ch(g,0,540,1420,1.75,t,2,.03,arms=(.9,.9),mouth=.9,shake=12);text(g,"PHIR SE?!",540,320,160,"ffe14d")
draw.last=None
scenes,a=voice()
surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H)
print("seconds",len(a)/SR)
if sys.argv[1]=="stills":
    from PIL import Image
    sheet=Image.new("RGB",(270*6,480*3))
    for k,sc in enumerate(scenes):
        frame(sc,int(sc[2]*.78),surf);surf.write_to_png("s.png");sheet.paste(Image.open("s.png").resize((270,480)),((k%6)*270,(k//6)*480))
    sheet.save("sheet.jpg");sys.exit()
exec("rng="+tail.split("rng=",1)[1].replace("Chocolate_Accident_Short.mp4","Bijli_Gayi_Hinglish_Short.mp4"))
