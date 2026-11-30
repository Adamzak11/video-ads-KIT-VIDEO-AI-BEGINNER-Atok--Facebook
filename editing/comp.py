import sys, subprocess, math, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
WD='/tmp/claude-0/-home-user-video-ads-KIT-VIDEO-AI-BEGINNER-Atok--Facebook/37d72c8a-7ab4-520d-b964-1ae28a17451d/scratchpad/work/'
exec(open(WD+'timeline.py').read().split('if __name__')[0])
W,H,FPS=1080,1920,30
OUT=sys.argv[1]; ONLY=[float(x) for x in sys.argv[2:]]  # optional: only render these timestamps as PNG stills
Y,BK,WH=(255,212,0),(10,10,10),(255,255,255)
F=lambda n,s: ImageFont.truetype('/root/.fonts/'+n,s)
ANTON=lambda s:F('Anton.woff',s); MB=lambda s:F('Montserrat-Black.woff',s); MX=lambda s:F('Montserrat-ExtraBold.woff',s)
def clamp(x,a=0,b=1): return max(a,min(b,x))
def eob(x):
    x=clamp(x); c1=1.70158; c3=c1+1; return 1+c3*(x-1)**3+c1*(x-1)**2
def eo(x): x=clamp(x); return 1-(1-x)**3
def win(t,t0,t1,din=0.3,dout=0.15):
    if t<t0 or t>t1+0.001: return None
    return clamp((t-t0)/din), clamp((t1-t)/dout)
def fade(im,a):
    if a>=0.999: return im
    im=im.copy(); al=np.asarray(im.getchannel('A'),np.float32)*a; im.putalpha(Image.fromarray(al.astype(np.uint8))); return im
def put(dst,im,cx,cy,s=1.0,a=1.0,rot=0):
    if s<=0.01 or a<=0.01: return
    if abs(s-1)>0.001: im=im.resize((max(1,int(im.width*s)),max(1,int(im.height*s))),Image.BILINEAR)
    if rot: im=im.rotate(rot,expand=True,resample=Image.BICUBIC)
    im=fade(im,a); dst.paste(im,(int(cx-im.width/2),int(cy-im.height/2)),im)
def rrect(w,h,r,fill,outline=None,ow=0):
    im=Image.new('RGBA',(w,h),(0,0,0,0)); ImageDraw.Draw(im).rounded_rectangle((0,0,w-1,h-1),r,fill=fill,outline=outline,width=ow); return im
def glow(im,color=Y,rad=28,strength=1.6,pad=60):
    w,h=im.width+2*pad,im.height+2*pad
    a=Image.new('L',(w,h),0); a.paste(im.getchannel('A'),(pad,pad)); a=a.filter(ImageFilter.GaussianBlur(rad))
    a=a.point(lambda v:min(255,int(v*strength)))
    g=Image.new('RGBA',(w,h),color+(0,)); g.putalpha(a); g.paste(im,(pad,pad),im); return g
def pill(text,font,fg=BK,bg=Y,px=34,py=14,outline=None):
    tw=font.getbbox(text); w=tw[2]-tw[0]+2*px; h=tw[3]-tw[1]+2*py
    im=rrect(w,h,h//2,bg,outline,6 if outline else 0); ImageDraw.Draw(im).text((px-tw[0],py-tw[1]),text,font=font,fill=fg); return im
def card(path,w,radius=34,border=8):
    src=Image.open(path).convert('RGB'); h=int(src.height*w/src.width)
    src=src.resize((w,h),Image.LANCZOS)
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),radius,fill=255)
    im=Image.new('RGBA',(w+2*border,h+2*border),(0,0,0,0)); ImageDraw.Draw(im).rounded_rectangle((0,0,w+2*border-1,h+2*border-1),radius+border,fill=Y)
    s=src.convert('RGBA'); s.putalpha(m); im.paste(s,(border,border),s); return glow(im)
# ---------- assets ----------
BOX=card(IMG_BOX,860); BOX_S=card(IMG_BOX,380,22,6)
EBOOK=card(IMG_EBOOK,700)
FBSRC=Image.open(IMG_FB).convert('RGB')
def rays(size=1500,n=18):
    im=Image.new('RGBA',(size,size),(0,0,0,0)); d=ImageDraw.Draw(im); c=size/2
    for i in range(n):
        a0=2*math.pi*i/n; a1=a0+math.pi/n*0.8
        d.polygon([(c,c),(c+c*1.5*math.cos(a0),c+c*1.5*math.sin(a0)),(c+c*1.5*math.cos(a1),c+c*1.5*math.sin(a1))],fill=Y+(70,))
    yy,xx=np.mgrid[0:size,0:size]; r=np.hypot(xx-c,yy-c)/c; m=np.clip(1-r,0,1)**1.2
    al=(np.asarray(im.getchannel('A'),np.float32)*m).astype(np.uint8); im.putalpha(Image.fromarray(al)); return im
RAYS=rays(); RAYS_S=RAYS.resize((700,700))
yy,xx=np.mgrid[0:H,0:W]; vr=np.hypot((xx-W/2)/(W*0.75),(yy-H/2)/(H*0.7))
VIG=Image.new('RGBA',(W,H),(0,0,0,0)); VIG.putalpha(Image.fromarray((np.clip(vr-0.55,0,1)**1.5*330).clip(0,200).astype(np.uint8)))
def check_icon(sz=74):
    im=Image.new('RGBA',(sz,sz),(0,0,0,0)); d=ImageDraw.Draw(im); d.ellipse((0,0,sz-1,sz-1),fill=Y)
    d.line([(sz*.26,sz*.52),(sz*.43,sz*.7),(sz*.75,sz*.32)],fill=BK,width=int(sz*.13),joint='curve'); return im
CHK=check_icon()
# hook
def hook_img():
    l1=pill("VIDEO ATOK NI",ANTON(78),WH,BK,36,16,outline=Y)
    l2=pill("100% DIBUAT GUNA AI!",ANTON(108),BK,Y,40,18)
    return l1,l2
HOOK1,HOOK2=hook_img()
LBL_BOX=pill("PAKEJ PANDUAN BELAJAR",ANTON(66)); LBL_BEG=pill("LENGKAP UNTUK BEGINNER",ANTON(62),WH,(220,30,30),36,14)
LBL_BAS=pill("DARI BASIC SAMPAI ADVANCE",ANTON(76),BK,Y,40,18)
LBL_EB=pill("E-BOOK PANDUAN",ANTON(66)); LBL_VP=pill("VIDEO PANDUAN STEP-BY-STEP",ANTON(60))
LBL_FB=pill("FEEDBACK & HASIL STUDENT",ANTON(62))
CTA_P=pill("DAPATKAN SEKARANG!",ANTON(70),BK,Y,40,16)
def stamp(text):
    f=ANTON(170); bb=f.getbbox(text); im=Image.new('RGBA',(bb[2]+60,bb[3]+60),(0,0,0,0))
    ImageDraw.Draw(im).text((30-bb[0],30-bb[1]+bb[1]),text,font=f,fill=Y,stroke_width=12,stroke_fill=BK); return glow(im,(255,80,0),20,1.2,40)
PADU=stamp("PADU!")
# support card
def bubble(text,bg,fg,font,right=False,maxw=760):
    bb=font.getbbox(text); w=bb[2]-bb[0]+56; h=bb[3]-bb[1]+40
    im=Image.new('RGBA',(w+20,h+16),(0,0,0,0)); d=ImageDraw.Draw(im)
    x0=0 if not right else 20; d.rounded_rectangle((x0,0,x0+w-1,h-1),28,fill=bg)
    tx=x0+28 if not right else x0+w-28
    d.polygon([(x0+30,h-4),(x0+10,h+14),(x0+64,h-4)] if not right else [(x0+w-30,h-4),(x0+w-10,h+14),(x0+w-64,h-4)],fill=bg)
    d.text((x0+28-bb[0],20-bb[1]),text,font=font,fill=fg); return im
SUP_BG=rrect(960,500,40,(15,15,15,225),Y,6)
SUP_T=pill("GROUP SUPPORT DISEDIAKAN",ANTON(60))
BUB=[bubble("Saya tak faham part ni...",WH,BK,MX(38)),bubble("Jangan risau, kami bantu!",Y,BK,MX(38),True),bubble("Terima kasih, dah jadi!",WH,BK,MX(38))]
# checklist
LIST_BG=rrect(980,560,40,(12,12,12,215),Y,6)
LIST_T=pill("KELEBIHAN PAKEJ INI",ANTON(56))
def item_img(text):
    f=MB(46); bb=f.getbbox(text); im=Image.new('RGBA',(CHK.width+24+bb[2]+10,max(CHK.height,bb[3])+6),(0,0,0,0))
    im.paste(CHK,(0,0),CHK); ImageDraw.Draw(im).text((CHK.width+24,(CHK.height-(bb[3]+bb[1]))//2),text,font=f,fill=WH,stroke_width=2,stroke_fill=BK); return im
ITEMS=[(item_img(s),t) for s,t in EV['items']]
def chevron(w=110,h=60):
    im=Image.new('RGBA',(w,h+20),(0,0,0,0)); d=ImageDraw.Draw(im); d.line([(10,10),(w/2,h),(w-10,10)],fill=Y,width=22,joint='curve'); return glow(im,(255,140,0),10,1.3,20)
CHEV=chevron()
# ---------- captions ----------
CF=MB(96)
def caption(dst,t):
    c=next((c for c in CAPS if c['start']<=t<c['end']),None)
    if not c: return
    words=c['words']; sp=CF.getlength(' ')
    ws=[CF.getbbox(x[0]) for x in words]; widths=[b[2]-b[0] for b in ws]
    total=sum(widths)+sp*(len(words)-1)+40; sc=min(1.0,960/total)
    asc,desc=CF.getmetrics(); hh=asc+desc
    im=Image.new('RGBA',(int(total)+40,hh+60),(0,0,0,0)); d=ImageDraw.Draw(im); x=30
    for (tx,a,b,key),wd,bb in zip(words,widths,ws):
        active=a<=t<max(b,a+0.12) or (t>=b and tx==words[-1][0] and t<c['end'])
        if active:
            d.rounded_rectangle((x-14,18,x+wd+14,hh+34),20,fill=Y)
            d.text((x-bb[0],30),tx,font=CF,fill=BK)
        else:
            d.text((x-bb[0],30),tx,font=CF,fill=Y if key else WH,stroke_width=9,stroke_fill=BK)
        x+=wd+sp
    p=(t-c['start'])/0.14
    s=sc*(0.75+0.25*eob(p)) if p<1 else sc
    put(dst,im,W/2,1470,s)
# ---------- frame readers ----------
def reader(path,w,h,vf=None):
    cmd=['ffmpeg','-v','error','-i',path]+(['-vf',vf] if vf else [])+['-f','rawvideo','-pix_fmt','rgb24','-']
    p=subprocess.Popen(cmd,stdout=subprocess.PIPE,bufsize=10**8); n=w*h*3
    while True:
        b=p.stdout.read(n)
        if len(b)<n: break
        yield Image.frombuffer('RGB',(w,h),b,'raw','RGB',0,1)
base=reader(WD+'base.mp4',W,H,'eq=contrast=1.06:saturation=1.15:brightness=0.01,unsharp=5:5:0.6')
recframes=None; lastrec=None
def phone(fr):
    bz=24; w,h=fr.width+2*bz,fr.height+2*bz
    im=rrect(w,h,70,(18,18,18,255),(60,60,60,255),3)
    m=Image.new('L',fr.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,fr.width-1,fr.height-1),50,fill=255)
    f=fr.convert('RGBA'); f.putalpha(m); im.paste(f,(bz,bz),f); return glow(im,Y,30,1.4,60)
def seg_at(t):
    i=max(k for k,s in enumerate(SEGS) if s['o']<=t+1e-6); return i,SEGS[i]
BROLL=[EV['box'],EV['ebook'],EV['panduan'],EV['feedback']]
def render(t,fr):
    global recframes,lastrec
    i,s=seg_at(t); local=[k for k,x in enumerate(SEGS) if x['scene']==s['scene']].index(i)
    z=(1.0 if local%2==0 else 1.14)+0.04*(t-s['o'])/(s['b']-s['a'])
    if local==0: z+=0.18*(1-eo((t-s['o'])/0.3))
    if t<0.5: z+=0.35*(1-eo(t/0.5))
    cx,cy=370,800; x0,y0=cx-cx/z,cy-cy/z
    fr=fr.resize((W,H),Image.BILINEAR,box=(x0,y0,x0+W/z,y0+H/z))
    # glitch intro
    if t<0.32:
        a=np.asarray(fr).copy(); o=int(28*(1-t/0.32))+2
        a[:,:,0]=np.roll(a[:,:,0],o,1); a[:,:,2]=np.roll(a[:,:,2],-o,1)
        rs=np.random.default_rng(int(t*100))
        for _ in range(6):
            y=rs.integers(0,H-80); hgt=rs.integers(10,80); a[y:y+hgt]=np.roll(a[y:y+hgt],rs.integers(-60,60),1)
        fr=Image.fromarray(a)
    # b-roll background
    ba=0
    for t0,t1 in BROLL:
        if t0-0.001<=t<=t1+0.001: ba=max(ba,min(clamp((t-t0)/0.18) if not any(abs(t0-u1)<0.05 for _,u1 in BROLL) else 1, clamp((t1-t)/0.15) if not any(abs(t1-u0)<0.05 for u0,_ in BROLL) else 1))
    if ba>0:
        bl=fr.resize((108,192),Image.BILINEAR).filter(ImageFilter.GaussianBlur(5)).resize((W,H),Image.BILINEAR)
        bl=Image.blend(bl,Image.new('RGB',(W,H),(0,0,0)),0.45)
        fr=Image.blend(fr,bl,ba)
    fr.paste(VIG,(0,0),VIG)
    # ---- hook ----
    w_=win(t,*EV['hook'],0.35,0.25)
    if w_:
        pi,po=w_; y_off=-300*(1-po)
        put(fr,HOOK1,W/2,230+y_off-60*(1-eo(pi*1.3)),eob(pi*1.2),min(1,pi*4)*po)
        p2=clamp((t-0.25)/0.35); wob=1+0.04*math.sin(t*10) if p2>=1 else eob(p2)
        put(fr,HOOK2,W/2,375+y_off,wob,min(1,p2*4)*po,rot=3*math.sin(t*3))
    # ---- product box ----
    w_=win(t,*EV['box'],0.4,0.15)
    if w_:
        pi,po=w_; a=min(1,pi*3)*po
        r=RAYS.rotate(t*25,resample=Image.BILINEAR); put(fr,r,W/2,760,eob(pi),a)
        put(fr,BOX,W/2,770+10*math.sin(t*3),eob(pi)*(0.9+0.1*po)*(1+0.03*(t-EV['box'][0])/4),a,rot=(1-eo(pi))*-12)
        pl=clamp((t-EV['box'][0]-0.25)/0.3); put(fr,LBL_BOX,W/2,250,eob(pl),min(1,pl*4)*po)
    w_=win(t,*EV['beginner'],0.3,0.15)
    if w_:
        pi,po=w_; put(fr,LBL_BEG,W/2,1265,eob(pi)*(1+0.03*math.sin(t*12)),min(1,pi*4)*po,rot=-3)
    w_=win(t,*EV['basic'],0.3,0.15)
    if w_:
        pi,po=w_; put(fr,LBL_BAS,W/2,330,eob(pi)*(1+0.03*math.sin(t*10)),min(1,pi*4)*po,rot=-2*math.sin(t*3))
    # ---- ebook ----
    w_=win(t,*EV['ebook'],0.3,0.12)
    if w_:
        pi,po=w_; put(fr,EBOOK,W/2+600*(1-eo(pi))-300*(1-po),780,0.95+0.05*eo(pi),min(1,pi*3)*po,rot=(1-eo(pi))*-15)
        put(fr,LBL_EB,W/2,215,eob(pi),min(1,pi*4)*po)
    # ---- video panduan (screen recording in phone) ----
    w_=win(t,*EV['panduan'],0.3,0.15)
    if w_:
        if recframes is None: recframes=reader(WD+'rec.mp4',530,1152)
        lastrec=next(recframes,lastrec)
        pi,po=w_; ph=phone(lastrec)
        put(fr,ph,W/2-400*(1-eo(pi))*0+0,790+8*math.sin(t*3)+500*(1-eo(pi)),0.98+0.02*eo(pi),min(1,pi*3)*po,rot=2*math.sin(t*1.5))
        put(fr,LBL_VP,W/2,190,eob(clamp((t-EV['panduan'][0]-0.15)/0.3)),po)
    # ---- group support ----
    w_=win(t,*EV['support'],0.3,0.15)
    if w_:
        pi,po=w_; t0=EV['support'][0]
        lay=SUP_BG.copy(); lay.paste(SUP_T,((960-SUP_T.width)//2,30),SUP_T)
        ys=[150,255,360]; xs=[40,None,40]
        for k,(b,dt) in enumerate(zip(BUB,[0.05,0.35,0.6])):
            p=clamp((t-t0-dt)/0.22)
            if p<=0: continue
            bb=b.resize((max(1,int(b.width*eob(p))),max(1,int(b.height*eob(p)))))
            x=40 if xs[k] is not None else 960-40-b.width
            lay.paste(bb,(int(x+(b.width-bb.width)*(0 if xs[k] is not None else 1)),ys[k]+(b.height-bb.height)//2),bb)
        put(fr,lay,W/2,370,eob(pi)*(0.95+0.05*po),min(1,pi*4)*po)
    # ---- checklist ----
    w_=win(t,*EV['list'],0.3,0.2)
    if w_:
        pi,po=w_; lay=LIST_BG.copy(); lay.paste(LIST_T,((980-LIST_T.width)//2,26),LIST_T)
        for k,(im,ti) in enumerate(ITEMS):
            p=clamp((t-ti)/0.3)
            if p<=0: continue
            x=int(50-250*(1-eob(p))); y=128+k*104
            if k==3 and t-ti<0.6:  # highlight flash
                hl=rrect(900,96,24,Y+(int(110*(1-(t-ti)/0.6)),)); lay.paste(hl,(40,y-12),hl)
            lay.paste(fade(im,min(1,p*3)),(x,y),fade(im,min(1,p*3)))
        put(fr,lay,W/2,365,eob(pi),min(1,pi*4)*po)
    # ---- feedback ----
    w_=win(t,*EV['feedback'],0.35,0.15)
    if w_:
        pi,po=w_; t0,t1=EV['feedback']; k=clamp((t-t0-0.5)/(t1-t0-0.6)); k=k*k*(3-2*k)
        zz=1+0.55*k; fx,fy=960,1030  # zoom toward the highlighted testimonial
        cw,chh=FBSRC.width/zz,FBSRC.height/zz; bx=clamp(fx-cw/2,0,FBSRC.width-cw); by=clamp(fy-chh/2,0,FBSRC.height-chh)
        crop=FBSRC.resize((960,int(960*FBSRC.height/FBSRC.width)),Image.BILINEAR,box=(bx,by,bx+cw,by+chh))
        cimg=Image.new('RGBA',(crop.width+16,crop.height+16),(0,0,0,0)); ImageDraw.Draw(cimg).rounded_rectangle((0,0,cimg.width-1,cimg.height-1),40,fill=Y)
        m=Image.new('L',crop.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,crop.width-1,crop.height-1),32,fill=255)
        c2=crop.convert('RGBA'); c2.putalpha(m); cimg.paste(c2,(8,8),c2)
        put(fr,glow(cimg,Y,24,1.4,50),W/2,790,eob(pi)*(0.92+0.08*po),min(1,pi*3)*po,rot=(1-eo(pi))*8)
        put(fr,LBL_FB,W/2,250,eob(clamp((t-t0-0.15)/0.3)),po)
        ps=clamp((t-EV['padu'])/0.22)
        if ps>0: put(fr,PADU,800,1150,2.2-1.2*eo(ps),min(1,ps*3)*po,rot=12)
    # ---- CTA ----
    w_=win(t,*EV['cta'],0.35,0.01)
    if w_:
        pi,po=w_
        put(fr,RAYS_S.rotate(-t*30,resample=Image.BILINEAR),W/2,370,eob(pi),min(1,pi*3))
        put(fr,BOX_S,W/2,380+8*math.sin(t*4),eob(pi),min(1,pi*3))
        put(fr,CTA_P,W/2,110,eob(clamp((t-EV['cta'][0]-0.15)/0.3))*(1+0.05*math.sin(t*12)),1)
        for k in range(3):
            ph=(t*2.2-k*0.22)%1; a=clamp(math.sin(ph*math.pi))*min(1,pi*3)
            put(fr,CHEV,W/2,1650+k*75+12*math.sin(t*8),1,a)
        tc=t-EV['click']
        if 0<=tc<0.6:
            r=int(80+420*eo(tc/0.6)); ring=Image.new('RGBA',(2*r+20,2*r+20),(0,0,0,0))
            ImageDraw.Draw(ring).ellipse((10,10,2*r+10,2*r+10),outline=Y+(int(255*(1-tc/0.6)),),width=14); put(fr,ring,W/2,1700,1)
    caption(fr,t)
    # flash on scene changes
    for ts in [0.0]+EV['scenes']:
        if 0<=t-ts<0.2: fr=Image.blend(fr,Image.new('RGB',(W,H),WH),0.75*(1-(t-ts)/0.2))
    return fr
NF=int(round(TOTAL*FPS))
if ONLY:
    want={int(round(x*FPS)) for x in ONLY}; outs=[]
    for n,fr in enumerate(base):
        t=n/FPS
        if n>=NF: break
        if EV['panduan'][0]<=t<=EV['panduan'][1] or n in want:
            im=render(t,fr)
            if n in want: im.resize((360,640)).save(f'{OUT}_{t:05.2f}.png')
    sys.exit()
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',WD+'mix.wav',
    '-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
for n,fr in enumerate(base):
    if n>=NF: break
    enc.stdin.write(render(n/FPS,fr).tobytes())
    if n%60==0: print(n,'/',NF,flush=True)
enc.stdin.close(); enc.wait()
