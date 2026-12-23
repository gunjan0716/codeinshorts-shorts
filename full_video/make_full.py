# Full video: real source files on the left, the recorded app on the right.
import sys,json,subprocess,os; sys.path.insert(0,'..'); sys.path.insert(0,'.')
import cairocffi as C, numpy as np
from PIL import Image
from pygments.lexers import TypeScriptLexer
from pygments.token import Token as K
import interview_render as G
from interview_render import D,WH,DIM,RED,GRN,CY,PU,YE,CARD,HEAD,KW,STR,FN,NUM,CM,MONO
W,H,FPS=1920,1080,30; A='../fintech-app/'; BG=(.035,.045,.085)
clips=json.load(open('clips.json'))
def img(p):
  a=np.array(Image.open(p).convert('RGBA'))[...,[2,1,0,3]].copy(); return C.ImageSurface.create_for_data(bytearray(a.tobytes()),C.FORMAT_ARGB32,a.shape[1],a.shape[0])
cache={}
def getimg(p):
  if p not in cache: cache[p]=img(p)
  return cache[p]
def color(t,v):
  if t in K.Comment: return CM
  if t in K.String: return STR
  if t in K.Number: return NUM
  if t in K.Keyword: return KW
  if t in K.Name.Function: return FN
  if t in K.Name and v[:1].isupper(): return (.45,.85,.9)
  return WH
def load(f):
  src=open(A+f).read(); lines=[[]]
  for t,v in TypeScriptLexer().get_tokens(src):
    for i,x in enumerate(v.split('\n')):
      if i: lines.append([])
      if x: lines[-1].append((x,color(t,v)))
  return src.split('\n'),lines
files={}
def code(d,f,a,b,hl):
  if f not in files: files[f]=load(f)
  raw,tok=files[f]; i=next(n for n,l in enumerate(raw) if a in l); j=next(n for n in range(i,len(raw)) if b in raw[n]); n=j-i+1; assert n<=26,(f,a,n)
  h0=h1=None
  if hl: h0=next(n for n in range(i,j+1) if hl[0] in raw[n]); h1=next(n for n in range(h0,j+1) if hl[1] in raw[n])
  ind=min(len(l)-len(l.lstrip()) for l in raw[i:j+1] if l.strip()); lh=min(44,715/n); m=max(len(l.rstrip(chr(7))) for l in raw[i:j+1])-ind; sz=min(30,lh*.72)
  while True:
    d.font(sz,MONO,False); cw=d.tw('M')
    if cw*m<=1200: break
    sz-=.5
  ph=n*lh+58+44; d.window(120,ph,f,x=50,w=1310)
  for q in range(n):
    y=120+58+22+(q+.7)*lh; on=hl is None or h0<=i+q<=h1; d.a=1 if on else .32
    if hl and on: d.rr(56,y-lh*.7,1298,lh+1,2,(.2,.5,1),fa=.17)
    d.text(str(i+q+1),112,y,sz*.75,(.4,.44,.58),'r',MONO,False); x=135-cw*ind
    for v,c in tok[i+q]:
      if v.strip(): d.text(v,x,y,sz,c,f=MONO,b=False)
      x+=cw*len(v)
  d.a=1
PX,PY=1432,64
def phone(d,p,tap=None,u=0,px=PX):
  d.rr(px-10,PY-10,454,960,44,(.02,.025,.04),(.3,.34,.5),4); d.c.save()
  c=d.c; c.new_sub_path(); r=34; w,h=434,940
  import math
  c.arc(px+w-r,PY+r,r,-math.pi/2,0);c.arc(px+w-r,PY+h-r,r,0,math.pi/2);c.arc(px+r,PY+h-r,r,math.pi/2,math.pi);c.arc(px+r,PY+r,r,math.pi,1.5*math.pi);c.close_path();c.clip()
  c.set_source_rgb(11/255,16/255,32/255);c.paint(); s=getimg(p); c.set_source_surface(s,px,PY+34);c.paint(); d.text("1:00",px+30,PY+27,18,WH); d.rr(px+w-52,PY+13,26,14,4,WH)
  if tap:
    d.a=1-u*.7; d.col(YE,.45); c.new_path(); c.arc(px+tap[0],PY+34+tap[1],16+20*u,0,7); c.fill(); d.col(YE); c.set_line_width(4); c.new_path(); c.arc(px+tap[0],PY+34+tap[1],16+20*u,0,7); c.stroke(); d.a=1
  c.restore()
def cap(d,t,c=WH,x0=50,w=1310): d.rr(x0,962,w,72,16,(.01,.015,.04)); d.text(t,x0+w/2,1011,40,c,'c',maxw=w-50)
def bullets(items):
  def f(d,k):
    for i,(a,b,c) in enumerate(items[:k+1]):
      y=150+i*(780/len(items)); h=780/len(items)-18; d.rr(50,y,1310,h,20,CARD,c,3); d.c.new_path(); d.c.arc(120,y+h/2,30,0,7); d.col(c); d.c.fill(); d.text(str(i+1),120,y+h/2+13,34,(.05,.05,.1),'c'); d.text(a,180,y+h/2-4 if b else y+h/2+14,40,WH,maxw=1140)
      if b: d.text(b,180,y+h/2+38,30,DIM,b=False,maxw=1140)
  return f
# (chapter title, kind, data, [(seconds, caption, arg)], clip names, phone start image)
first=lambda k:clips[k][0][0]; last=lambda k:clips[k][-1][0]
S=[
("",'title',None,[(5.5,None,None)],[],last('dash')),
("What we will build",'bul',bullets([("Log in with a PIN","3 wrong tries and it locks",PU),("Dashboard with all services","Balance, 8 services, recent activity",CY),("Pay any bill","Check, confirm, success",GRN),("History","Every payment shows up at once",YE),("Log out safely","Session and wallet data are cleared",RED)]),[(2.2,None,0),(2.2,None,1),(2.2,None,2),(2.2,None,3),(3,None,4)],['dash'],first('dash')),
("Project files",'bul',bullets([("session.ts + AuthContext.tsx","Who is logged in",PU),("data.ts + WalletContext.tsx","Services, balance, payments",CY),("LoginScreen, DashboardScreen, PayScreen","What the user sees",GRN),("HistoryScreen, ProfileScreen","Past payments and log out",YE)]),[(2.2,None,0),(2.2,None,1),(2.2,None,2),(3,None,3)],[],first('login')),
("Step 1: Save the session safely",'code',('src/session.ts',"// Android keeps","};"),[(6,"One small file reads, saves and clears the login token",None),(7,"On Android, SecureStore encrypts it. Never use plain AsyncStorage for tokens.",("await SecureStore.setItemAsync","await SecureStore.setItemAsync")),(5,"clear() is what makes log out real",("clear: async","},"))],[],first('login')),
("Step 2: Log in",'code',('src/AuthContext.tsx',"// App opened again?","setToken(newToken)"),[(7,"On app start, restore the saved session",("// App opened","}, []);")),(5,"Ask the server to check the number and PIN",("const login","await loginApi")),(6,"Save the token, never the PIN",("await session.save","setToken(newToken)"))],[],first('login')),
("Step 3: Login screen",'code',('src/LoginScreen.tsx',"const locked","  };"),[(5,"No request until both fields are complete",("const locked","const valid")),(5,"Show 'Checking...' and block double taps",("setBusy(true)","setError('')")),(7,"Wrong PIN: clear it, count the try, lock after 3",("} catch","setBusy(false)"))],['login'],first('login')),
("Step 4: Choose the right screen",'code',('App.tsx',"function Root","\x00"),[(5,"No token? Only the login screen exists.",("if (!token)","if (!token)")),(7,"Wallet lives inside the login, so log out wipes it too",("// The wallet","</WalletProvider>"))],[],last('login')),
("Step 5: All services from one list",'code',('src/data.ts',"export const services","];"),[(6,"8 services. Each one says what to ask the user.",None),(6,"Need gas or insurance? Add one entry, no new screen.",("'loan'","'Loan number'"))],[],first('dash')),
("Step 6: Dashboard",'code',('src/DashboardScreen.tsx',"<View style={s.balanceCard}","Recent activity"),[(6,"Balance starts hidden. Tap the eye to show it.",("<Text style={s.balance}","</Pressable>")),(6.5,"One loop draws the whole services grid",("services.map","))}"))],['dash'],first('dash')),
("Step 7: Money rules",'code',('src/WalletContext.tsx',"export function walletReducer","\x01"),[(6,"Reject bad amounts, and anything above the balance",("const valid","return state")),(6,"Then add the payment and cut the balance together",("const txn","return { balance")),(6,"Money is stored in paise: 0.1 + 0.2 is not 0.3 in JavaScript",("paise: -pay.paise","paise: -pay.paise"))],[],first('pay')),
("Step 8: Pay a bill",'code',('src/PayScreen.tsx',"const [step","\x02"),[(5,"Three steps: form, confirm, done",("const [step","const [step")),(6.5,"'Continue' stays off until everything is valid",("const paise","const valid")),(5.5,"Money moves only after 'Confirm and pay'",("const confirm","};"))],['pay'],first('pay')),
("Step 9: History",'code',('src/HistoryScreen.tsx',"export function","\x03"),[(6.5,"Same wallet data, so the new payment is already there",("const { txns }","renderItem"))],['history'],first('history')),
("Step 10: Log out",'code',('src/ProfileScreen.tsx',"{asking ? (",")}"),[(4.5,"Ask first, so nobody logs out by mistake",("{asking ?","Stay logged in")),(5,"logout() clears the token and goes back to login",("onPress={logout}","onPress={logout}"))],['logout'],first('logout')),
("Full demo",'demo',None,[],['login','dash','pay','history','logout'],first('login')),
("Before you use this for real money",'bul',bullets([("Use a real backend over HTTPS","This demo has a fake server",PU),("Check balance and PIN on the server","Never trust the phone",CY),("Lock wrong PINs on the server","An app restart resets this demo's lock",YE),("Use a licensed payment partner","Follow RBI and UPI rules in India",GRN)]),[(2.8,None,0),(2.8,None,1),(2.8,None,2),(4,None,3)],[],last('logout')),
("",'end',None,[(8,None,None)],[],last('dash')),
]
raw=open(A+'App.tsx').read()
def endfix(seg):
  f,a,b=seg[2]; r=open(A+f).read().split('\n')
  if b[0] in '\x00\x01\x02\x03': # block ends at first closing brace in column 0 / matching indent
    i=next(n for n,l in enumerate(r) if a in l); stop={'\x02':'  };'}.get(b,'}')
    j=next(n for n in range(i,len(r)) if r[n]==stop); return j
  if a.startswith('const locked'): i=next(n for n,l in enumerate(r) if a in l); return next(n for n in range(i,len(r)) if r[n]=='  };')
  return None
import re
def code_seg(d,seg,hl):
  f,a,b=seg[2]; j=endfix(seg)
  if j is None: code(d,f,a,b,hl); return
  r=open(A+f).read().split('\n'); i=next(n for n,l in enumerate(r) if a in l)
  if f not in files: files[f]=load(f)
  raw,tok=files[f]; key=f+a
  # reuse code() on a cut-down copy that keeps the real line numbers
  mark='\x07'; save=raw[j]; raw[j]=save+mark
  try: code(d,f,a,mark,hl)
  finally: raw[j]=save
demo_cap={'login':"Wrong PIN first, then the right one",'dash':"Dashboard with all services",'pay':"Paying an electricity bill",'history':"The payment is in History",'logout':"Log out clears everything"}
tl=[];t=0;chap=[]
for q,s in enumerate(S):
  cl=[(k,*x) for k in s[4] for x in clips[k]]; cd=sum(x[2] for x in cl); sd=sum(x[0] for x in s[3]); off=1.0 if cl else 0
  dur=max(sd,cd+off+.6); tl.append((t,dur,s,cl,off,sd)); 
  if s[0]: chap.append((t,s[0]))
  t+=dur
TOT=t
def state(t):
  q=max(i for i,x in enumerate(tl) if x[0]<=t+1e-6); t0,dur,s,cl,off,sd=tl[q]; u=t-t0
  # stretch steps to fill the segment
  k=0;acc=0
  for i,x in enumerate(s[3]):
    if u>=acc*dur/sd-1e-6: k=i
    acc+=x[0]
  p,tap,tu,name=s[5],None,0,s[4][0] if s[4] else None; a=off
  for n,f,d_,tp in cl:
    if u>=a-1e-6: p,name=f,n; tap=tp; tu=min(1,(u-a)/d_) if tp else 0
    a+=d_
  if tap and u>=a: tap=None
  return q,k,p,tuple(tap) if tap else None,round(tu,2) if tap else 0,name
def draw(st,prog):
  q,k,p,tap,tu,name=st; s=S[q]; sf=C.ImageSurface(C.FORMAT_RGB24,W,H); c=C.Context(sf); c.set_source_rgb(*BG); c.paint(); d=D(c)
  if s[1]=='title':
    d.text("</> CodeInShorts",110,250,40,DIM); d.text("Build a Fintech App",110,420,112,WH); d.text("Login to Logout",110,550,112,YE); d.text("Login  >  Dashboard  >  Payments  >  History  >  Logout",110,660,42,WH); d.rr(110,720,560,76,38,PU); d.text("React Native + Expo for Android",390,770,32,WH,'c'); d.text("Demo app. No real money, no real accounts.",110,880,32,DIM)
  elif s[1]=='end':
    d.text("Run it yourself",110,230,84,WH); d.window(290,250,"terminal",x=110,w=1200)
    for i,l in enumerate(["cd fintech-app","npm install","npx expo start      # open in Expo Go on Android"]): d.text(l,150,410+i*48,34,GRN,f=MONO,b=False)
    d.text("Full code:",110,640,44,DIM); d.text("github.com/gunjan0716/codeinshorts-shorts",110,705,48,CY); d.pill("SUBSCRIBE",290,840,54,(1,.18,.2),WH,60); d.text("New coding short every day",560,858,44,WH)
  else:
    d.text(s[0],50,84,50,WH); 
    if s[1]=='bul': s[2](d,s[3][k][2])
    if s[1]=='code': code_seg(d,s,s[3][k][2]); cap(d,s[3][k][1])
    if s[1]=='demo':
      ks=list(demo_cap)
      for i,n in enumerate(ks):
        on=n==name; y=170+i*150; d.a=1 if on else .4; d.rr(50,y,1310,128,20,CARD,YE if on else (.25,.29,.42),4 if on else 2); d.text(f"{i+1}.  {demo_cap[n]}",100,y+80,46,YE if on else WH); d.a=1
  phone(d,p,tap,tu)
  d.rr(0,H-8,max(4,W*prog),8,1,CY); return sf
if __name__=='__main__':
  fm=lambda x:f"{int(x)//60}:{int(x)%60:02d}"
  print('total',round(TOT,1)); open('chapters.txt','w').write('\n'.join(["0:00 Intro"]+[f"{fm(a)} {b}" for a,b in chap])); print(open('chapters.txt').read())
  if sys.argv[1]=='test':
    pts=[]
    for t0,dur,s,cl,off,sd in tl:
      a=0
      for x in s[3]: a+=x[0]*dur/sd; 
      pts.append(t0+dur*.62)
    w,h=960,540; 
    for part in range(2):
      ps=pts[part*8:part*8+8]; sh=C.ImageSurface(C.FORMAT_RGB24,w*2,h*4); c=C.Context(sh)
      for i,t in enumerate(ps): c.save(); c.translate((i%2)*w,(i//2)*h); c.scale(.5,.5); c.set_source_surface(draw(state(t),t/TOT)); c.paint(); c.restore()
      sh.write_to_png(f't{part}.png')
    for s in S: # every step must resolve its highlight
      for k in range(len(s[3])): draw((S.index(s),k,s[5],None,0,None),0)
  else:
    G.TOT=TOT; G.HK=1e6; G.audio('m.wav',1)
    p=subprocess.Popen(f"ffmpeg -y -v error -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r {FPS} -i - -i m.wav -c:v libsvtav1 -preset 6 -crf 40 -g 300 -svtav1-params tune=0:scm=1 -pix_fmt yuv420p -af volume=0.45 -c:a aac -b:a 48k -shortest -movflags +faststart tmp.mp4".split(),stdin=subprocess.PIPE)
    prev=None;buf=None
    for n in range(int(TOT*FPS)):
      x=n/FPS; st=state(x); pr=int(x/TOT*W/2)*2/W
      if (st,pr)!=prev: buf=bytes(draw(st,pr).get_data()); prev=(st,pr)
      p.stdin.write(buf)
    p.stdin.close(); assert p.wait()==0; os.rename('tmp.mp4','fintech_app_full_video.mp4')
