import numpy as np, wave, sys
sys.path.insert(0,'/tmp/claude-0/-home-user-video-ads-KIT-VIDEO-AI-BEGINNER-Atok--Facebook/37d72c8a-7ab4-520d-b964-1ae28a17451d/scratchpad/work')
exec(open('/tmp/claude-0/-home-user-video-ads-KIT-VIDEO-AI-BEGINNER-Atok--Facebook/37d72c8a-7ab4-520d-b964-1ae28a17451d/scratchpad/work/timeline.py').read().split('if __name__')[0])
SR=48000; rng=np.random.default_rng(7)
N=int((TOTAL+1.2)*SR)
def tt(d): return np.arange(int(d*SR))/SR
def lp(x,fc):  # one-pole lowpass, fc scalar or array
    fc=np.broadcast_to(np.asarray(fc,float),x.shape); a=np.exp(-2*np.pi*fc/SR); y=np.empty_like(x); s=0.0
    for i in range(len(x)): s=(1-a[i])*x[i]+a[i]*s; y[i]=s
    return y
def lpf(x,fc):  # fast fixed lowpass via fft
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); X/= (1+(f/fc)**4)**0.5; return np.fft.irfft(X,len(x))
def hpf(x,fc):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR)+1e-9; X/= (1+(fc/f)**4)**0.5; return np.fft.irfft(X,len(x))
def bpf(x,lo,hi): return hpf(lpf(x,hi),lo)
def add(buf,sig,t,g=1.0):
    i=int(t*SR); j=min(len(buf),i+len(sig))
    if i<len(buf): buf[i:j]+=g*sig[:j-i]
# ---------------- MUSIC (original, synthesized) ----------------
BPM=120; beat=60/BPM; bar=4*beat
def midi(n): return 440*2**((n-69)/12)
def kick():
    t=tt(0.45); f=50+110*np.exp(-t*28); ph=2*np.pi*np.cumsum(f)/SR
    return np.sin(ph)*np.exp(-t*7)*1.0+0.3*rng.standard_normal(len(t))*np.exp(-t*300)
def clap():
    t=tt(0.25); n=bpf(rng.standard_normal(len(t)),900,5000)
    env=np.exp(-t*22)+0.6*np.exp(-((t-0.012)%0.012)*400)*(t<0.035)
    return n*env*0.55
def hat(open_=False):
    t=tt(0.18 if open_ else 0.05); return hpf(rng.standard_normal(len(t)),7000)*np.exp(-t*(18 if open_ else 90))*0.22
def saw(f,d):
    t=tt(d); ph=(f*t)%1; return 2*ph-1
def pluck(n,d=0.22):
    t=tt(d); f=midi(n); x=0.6*saw(f,d)+0.4*np.sign(np.sin(2*np.pi*f*t))
    return lpf(x,2500)*np.exp(-t*14)*0.18
def bassn(n,d):
    t=tt(d); f=midi(n); x=np.sin(2*np.pi*f*t)+0.5*saw(f,d)
    env=np.minimum(1,t/0.005)*np.exp(-t*4)
    return lpf(x,600)*env*0.45
def pad(notes,d):
    t=tt(d); x=sum(saw(midi(n),d)+saw(midi(n)*1.004,d) for n in notes)
    env=np.minimum(1,t/0.25)*np.minimum(1,(d-t)/0.3)
    return lpf(x,1400)*env*0.035
prog=[(57,[69,72,76]),(53,[65,69,72]),(48,[67,72,76]),(55,[67,71,74])]  # Am F C G
mus=np.zeros(N); K=kick(); C=clap()
nb=int(np.ceil((TOTAL+1)/bar))
arp=[0,7,12,7,3,7,12,15]
for b in range(nb):
    t0=b*bar; root,ch=prog[b%4]
    add(mus,pad(ch,bar),t0)
    for q in range(4):
        add(mus,K,t0+q*beat,0.9)
        if q in (1,3): add(mus,C,t0+q*beat)
        add(mus,hat(),t0+q*beat+beat/2); add(mus,hat(),t0+q*beat+beat*0.25,0.5); add(mus,hat(),t0+q*beat+beat*0.75,0.5)
        add(mus,bassn(root-12,beat/2*0.9),t0+q*beat+beat/2)
        add(mus,bassn(root-12,beat/4*0.9),t0+q*beat+beat*0.75,0.7)
    for s in range(16):
        n=root+12+[0,3,7,12,7,3,7,10][s%8] if root==57 else ch[0]+arp[s%8]-12
        add(mus,pluck(n),t0+s*beat/4,0.8 if s%4==0 else 0.55)
mus=np.tanh(mus*0.9)
# fade out tail
end=int((TOTAL+0.05)*SR); fo=int(0.9*SR); mus[end:]=0
mus[end-fo:end]*=np.linspace(1,0,fo)**1.5
# ---------------- SFX ----------------
def whoosh(d=0.45,up=True):
    t=tt(d); n=rng.standard_normal(len(t)); x=t/d
    fc=(300+5000*x**1.5) if up else (5300-5000*x**0.7)
    env=np.sin(np.pi*np.clip(x,0,1))**1.6
    return lp(n,fc)*env*0.9 - lp(n,fc*0.3)*env*0.3
def impact():
    t=tt(1.2); f=38+90*np.exp(-t*15); s=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*3.2)
    n=lpf(rng.standard_normal(len(t)),3000)*np.exp(-t*12)*0.6
    return np.tanh((s+n)*1.6)*0.8
def pop(f0=500):
    t=tt(0.09); f=f0+900*t/0.09; return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*45)*0.6
def ding(f=1568,d=1.2,g=0.35):
    t=tt(d); x=sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*k) for r,a,k in [(1,1,3),(2.76,0.4,6),(5.4,0.2,9),(2,0.3,4)])
    return x*g*np.minimum(1,t/0.002)
def chaching():
    x=np.zeros(int(1.3*SR)); add(x,ding(2637,1.0,0.25),0); add(x,ding(3136,1.1,0.3),0.09)
    t=tt(0.5); add(x,hpf(rng.standard_normal(len(t)),6000)*np.exp(-t*8)*0.15,0.08)
    add(x,0.5*np.tanh(rng.standard_normal(int(0.04*SR))*0.5)*np.linspace(1,0,int(0.04*SR)),0)
    return x
def riser(d=1.3):
    t=tt(d); x=t/d; n=lp(rng.standard_normal(len(t)),400+7000*x**2)
    s=np.sin(2*np.pi*np.cumsum(200+1200*x**2)/SR)*0.25
    return (n*0.7+s)*x**2*0.7
def click():
    t=tt(0.04); return (np.sin(2*np.pi*2200*t)*0.5+hpf(rng.standard_normal(len(t)),3000)*0.4)*np.exp(-t*160)
def glitch():
    t=tt(0.3); sq=np.sign(np.sin(2*np.pi*(180+600*(rng.random()))*t)); g=(np.floor(t*60)%2)
    return (sq*0.25+rng.standard_normal(len(t))*0.2)*g*np.exp(-t*6)
sfx=np.zeros(N)
add(sfx,impact(),0.0,0.9); add(sfx,glitch(),0.0,0.8)
add(sfx,whoosh(0.4),0.05,0.6); add(sfx,pop(700),0.42,0.6)
add(sfx,whoosh(0.35),EV['box'][0]-0.25,0.7); add(sfx,impact(),EV['box'][0]+0.05,0.45); add(sfx,ding(2093,1.4,0.25),EV['box'][0]+0.1)
add(sfx,pop(600),EV['beginner'][0],0.7); add(sfx,pop(750),EV['basic'][0],0.7)
for t in EV['scenes']: add(sfx,whoosh(0.5),t-0.3,0.65)
add(sfx,whoosh(0.35),EV['ebook'][0]-0.2,0.6); add(sfx,whoosh(0.3,False),EV['panduan'][0]-0.12,0.6); add(sfx,click(),EV['panduan'][0]+0.15,0.7)
add(sfx,pop(500),EV['support'][0]+0.05,0.7); add(sfx,pop(800),EV['support'][0]+0.35,0.6); add(sfx,pop(650),EV['support'][0]+0.6,0.6)
add(sfx,whoosh(0.3),EV['list'][0]-0.2,0.5)
for i,(_,t) in enumerate(EV['items']):
    if i==3: add(sfx,chaching(),t,0.9)
    else: add(sfx,pop(550+i*120),t,0.7); add(sfx,ding(1760+i*220,0.6,0.15),t+0.03)
add(sfx,whoosh(0.4),EV['feedback'][0]-0.25,0.6); add(sfx,impact(),EV['padu'],0.6)
add(sfx,riser(1.0),EV['cta'][0]-1.0,0.55); add(sfx,impact(),EV['cta'][0],0.5)
add(sfx,click(),EV['click'],1.0); add(sfx,ding(2349,1.0,0.25),EV['click']+0.05)
# ---------------- MIX ----------------
def readwav(p):
    w=wave.open(p); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)/32768; return a
v=readwav('voice.wav'); voice=np.zeros(N); voice[:len(v)]=v[:N]
voice*=10**((-14-(-16.5))/20)
# duck envelope
win=int(0.03*SR); e=np.sqrt(np.convolve(voice**2,np.ones(win)/win,'same')); act=(e>0.02).astype(float)
k=int(0.25*SR); act=np.convolve(act,np.ones(k)/k,'same'); act=np.clip(act*2,0,1)
duck=1-0.62*act
mix=voice + mus*0.30*duck + sfx*0.55
mix=np.tanh(mix*1.1)/1.1
pk=np.abs(mix).max(); mix=mix/pk*0.95 if pk>0.95 else mix
with wave.open('mix.wav','w') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
print("ok",len(mix)/SR)
