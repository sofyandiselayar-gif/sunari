# Synthesised sound design for the sunari wordmark clip (10 s, 48 kHz stereo).
import numpy as np, wave, sys
SR=48000; N=SR*10; rng=np.random.default_rng(7)
L=np.zeros(N); Rt=np.zeros(N)
def put(sig,t,pan=0.0,g=1.0):
    i=int(t*SR); s=sig[:max(0,min(len(sig),N-i))]*g
    L[i:i+len(s)]+=s*np.sqrt((1-pan)/2); Rt[i:i+len(s)]+=s*np.sqrt((1+pan)/2)
def env(n,a,d):  # attack/decay seconds
    t=np.arange(n)/SR; return np.minimum(1,t/max(a,1e-4))*np.exp(-t/d)
def hp(x,k=0.92):
    y=np.zeros_like(x); p=0;px=0
    for i,v in enumerate(x): p=k*(p+v-px); px=v; y[i]=p
    return y
def lp(x,k):
    y=np.zeros_like(x); p=0
    for i,v in enumerate(x): p+=k*(v-p); y[i]=p
    return y
def tick(f=3200,d=0.006):
    n=int(.03*SR); t=np.arange(n)/SR
    return (hp(rng.standard_normal(n))*0.5+np.sin(2*np.pi*f*t))*env(n,.0005,d)
def pop(f0=260,f1=110,d=.07):
    n=int(.25*SR); t=np.arange(n)/SR; f=f1+(f0-f1)*np.exp(-t/.02)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,.002,d)
def key():
    n=int(.04*SR); t=np.arange(n)/SR
    return (lp(hp(rng.standard_normal(n),.85),.5)*0.7+0.35*np.sin(2*np.pi*1900*t))*env(n,.0005,.009)
def plink(f=2600,d=.22):
    n=int(.6*SR); t=np.arange(n)/SR
    return (np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*2*f*t)+.15*np.sin(2*np.pi*3.01*f*t))*env(n,.001,d)
def whoosh(dur=.8,peak=.3):
    n=int(dur*SR); t=np.arange(n)/SR
    e=np.sin(np.pi*np.clip(t/dur,0,1))**2*np.exp(-np.maximum(0,t-peak)/ (dur*.35))
    x=lp(hp(rng.standard_normal(n),.97),.08)
    return x*e
io=lambda t: 4*t**3 if t<.5 else 1-(-2*t+2)**3/2
# --- intro ---
put(pop(300,140,.05),0.02,0,.5)
prev=30
for k in range(1,400):
    tt=.05+.95*k/400; a=30+io(k/400)*(690)
    if int(a//90)!=int(prev//90): put(tick(3400,.005),tt,-.1,.28)
    prev=a
put(whoosh(.5,.2),1.0,.2,.18)
put(pop(240,100,.08),1.42,.3,.75)
# --- letters (snap ~60% into each fragment) ---
xs=[300,401,511,635,742]
for li in range(5):
    for fi in range(2):
        t0=1.62+li*.27+fi*.07+.30*.55
        put(key(),t0,(xs[li]-540)/540*.6,.55+.1*fi)
put(plink(2700,.25),3.47,.5,.38)
# --- exit ---
put(tick(2200,.01),7.0,.4,.35)
put(plink(1800,.12),7.28,.45,.18)
for k in range(5): put(tick(3000,.005),7.40+k*.14,.3-k*.15,.22)
put(tick(2400,.008),8.05,-.55,.35)
# backspace clicks across the sweep (rapid, denser at letters)
def ex(t): return 241+(833-241)*io(min(1,max(0,(t-8.1)/.95)))
tt=8.12
while tt<9.05:
    put(key(),tt,(ex(tt)-540)/540*.6,.45); tt+=.055
for c in xs:
    lo,hi=8.1,9.05
    for _ in range(30):
        m=(lo+hi)/2; lo,hi=(m,hi) if ex(m)<c else (lo,m)
    put(key(),lo,(c-540)/540*.6,.7)
put(whoosh(.75,.15),9.05,.5,.45)
# --- bed: room tone + minimal pad ---
t=np.arange(N)/SR
room=lp(rng.standard_normal(N),.02)*.012
padenv=np.clip(t/1.2,0,1)*np.clip((9.6-t)/1.6,0,1)*(1+.25*np.clip((t-3.5)/1,0,1))
pad=sum(a*np.sin(2*np.pi*f*t+ph)*(1+.15*np.sin(2*np.pi*.13*t+ph)) for f,a,ph in [(110,1,.0),(164.8,.6,1.),(220,.35,2.),(277.2,.25,.5)])
pad=pad*padenv*.028
L+=room+pad; Rt+=room*.9+pad
# master: gentle normalise to -3 dBFS peak, hard silence after 9.85 s
m=np.max(np.abs(np.r_[L,Rt])); L/=m/0.7; Rt/=m/0.7
fade=np.clip((9.9-t)/.08,0,1); L*=fade; Rt*=fade
out=(np.stack([L,Rt],1)*32767).astype('<i2')
with wave.open(sys.argv[1],'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(out.tobytes())
