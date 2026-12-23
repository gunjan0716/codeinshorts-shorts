import cairocffi as C, subprocess, sys, math, os, numpy as np
W,H,FPS=1080,1920,30
BG=(.035,.045,.085);WH=(.96,.97,1);DIM=(.58,.62,.74);RED=(1,.45,.4);GRN=(.29,.85,.5);CY=(.13,.75,.95);PU=(.69,.4,1);YE=(1,.78,.1);CARD=(.085,.105,.17);HEAD=(.13,.155,.24)
COL=[PU,CY,YE]; MONO="JetBrains Mono" if "JetBrains Mono" in subprocess.run("fc-list : family",shell=True,capture_output=True,text=True).stdout else "DejaVu Sans Mono"
KW=(.78,.57,1);STR=(.6,.88,.55);FN=(.45,.72,1);NUM=(1,.7,.4);CM=(.47,.52,.64)
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
class D:
  def __init__(s,c): s.c=c; s.a=1
  def col(s,c,a=1): s.c.set_source_rgba(*c,a*s.a)
  def font(s,sz,f="Inter",b=True): s.c.select_font_face(f,C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD if b else C.FONT_WEIGHT_NORMAL); s.c.set_font_size(sz)
  def tw(s,t): return s.c.text_extents(t)[4]
  def text(s,t,x,y,sz,c=WH,al='l',f="Inter",b=True,maxw=None):
    s.font(sz,f,b); w=s.tw(t)
    if maxw and w>maxw: sz*=maxw/w; s.font(sz,f,b); w=s.tw(t)
    s.col(c); s.c.move_to(x-(w/2 if al=='c' else w if al=='r' else 0),y); s.c.show_text(t); return w
  def rr(s,x,y,w,h,r,fill=None,line=None,lw=3,fa=1):
    c=s.c; c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
    if fill: s.col(fill,fa); c.fill_preserve() if line else c.fill()
    if line: s.col(line); c.set_line_width(lw); c.stroke()
  def pill(s,t,cx,cy,sz,c,tc=(.05,.05,.1),px=28):
    s.font(sz); w=s.tw(t)+2*px; h=sz*1.5; s.rr(cx-w/2,cy-h/2,w,h,h/2,c); s.text(t,cx,cy+sz*.36,sz,tc,'c'); return w
  def arrow(s,x1,y1,x2,y2,c,p=1,lw=7,dash=False):
    if p<=0: return
    x2=x1+(x2-x1)*p;y2=y1+(y2-y1)*p; k=s.c; s.col(c); k.set_line_width(lw)
    if dash: k.set_dash([18,12])
    k.move_to(x1,y1);k.line_to(x2,y2);k.stroke();k.set_dash([]); a=math.atan2(y2-y1,x2-x1)
    k.move_to(x2+8*math.cos(a),y2+8*math.sin(a)); [k.line_to(x2-26*math.cos(a+d),y2-26*math.sin(a+d)) for d in(.5,-.5)]; k.close_path();k.fill()
  def window(s,y,h,title,line=(.25,.29,.42),x=60,w=960):
    s.rr(x,y,w,h,22,CARD,line); s.rr(x+2,y+2,w-4,58,20,HEAD)
    for i,c in enumerate([(1,.37,.34),(1,.74,.2),(.16,.79,.27)]): s.c.new_path(); s.c.arc(x+34+i*30,y+31,9,0,7); s.col(c); s.c.fill()
    s.text(title,x+136,y+41,27,DIM)
def bgsurf():
  sf=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(sf);c.set_source_rgb(*BG);c.paint()
  for x,y,r,k,a in((150,240,650,PU,.26),(930,1600,750,CY,.17)):
    g=C.RadialGradient(x,y,0,x,y,r)
    for i in range(9): g.add_color_stop_rgba(i/8,*k,a*(1-i/8)**2)
    c.set_source(g);c.paint()
  # dither against banding
  b=np.frombuffer(sf.get_data(),np.uint8).reshape(H,W,4); n=np.random.default_rng(1).integers(-1,2,(H,W,1)); b[...,:3]=np.clip(b[...,:3].astype(int)+n,0,255); return sf
# code spans: (text,color[,bg]) ; "~" 4th = squiggle
def editor(d,y,title,states,t,h,sz=36,keys=None,press=None,install=None):
  cur=[s for s in states if s[0]<=t][-1]
  d.window(y,h,title)
  yy=y+118
  for i,ln in enumerate(cur[1]):
    d.text(str(i+1),104,yy,sz*.8,(.34,.38,.5),'c',MONO,False); x=136
    for sp in ln:
      d.font(sz,MONO,False); w=d.tw(sp[0])
      k=[q is sp for q in ln].index(True); prev=ln[k-1] if k else None
      if len(sp)>2 and sp[2] and not (prev and len(prev)>2 and prev[2]==sp[2]):
        full=0
        for q in ln[k:]:
          if len(q)<3 or q[2]!=sp[2]: break
          full+=d.tw(q[0])
        p=ease((t-cur[0])/.25); d.rr(x-4,yy-sz*.95,(full+8),sz*1.32,7,sp[2],None,fa=.42*p)
      d.text(sp[0],x,yy,sz,sp[1],f=MONO,b=False)
      if len(sp)>3:
        d.col(RED); d.c.set_line_width(4); d.c.move_to(x,yy+12)
        for q in range(int(w//10)+1): d.c.line_to(x+q*10,yy+12+(5 if q%2 else -1))
        d.c.stroke()
      x+=w
    yy+=sz*1.62
  if len(cur)>2 and cur[2]: cur[2](d,t-cur[0],y)
  ky=y+h+95
  if keys:
    d.font(48); ws=[d.tw(k)+76 for k in keys]; x=540-(sum(ws)+56*(len(ws)-1))/2; pr=press is not None and 0<=t-press<.35
    for i,(k,w) in enumerate(zip(keys,ws)):
      o=9 if pr else 0
      d.rr(x,ky-48+9,w,100,18,(.2,.24,.36)); d.rr(x,ky-48+o,w,92,18,YE if pr else (.9,.92,1)); d.text(k,x+w/2,ky+16+o,48,(.06,.07,.13),'c')
      x+=w
      if i<len(ws)-1: d.text("+",x+28,ky+16,48,DIM,'c'); x+=56
  if install:
    d.rr(150,ky-46,780,96,48,(.1,.13,.22),CY); d.c.new_path(); d.c.arc(212,ky-3,15,0,7); d.col(CY); d.c.set_line_width(5); d.c.stroke(); d.c.move_to(223,ky+9); d.c.line_to(236,ky+22); d.c.stroke()
    d.text(install,262,ky+17,42,WH); d.text("Free",890,ky+16,34,GRN,'r')
P=lambda s,c=WH,*r:(s,c)+r
SEL=(.2,.5,1)
# ---------- Reel A
def a1(d,t):
  def L(n,bg=None):
    return [[P("let ",KW),P(n,WH,bg if bg!='all' else SEL),P(" = "),P("getUser",FN),P("();")],[P("if",KW),P(" ("),P(n,WH,SEL if bg=='all' else None),P(".active) {")],[P("  save",FN),P("("),P(n,WH,SEL if bg=='all' else None),P(");")],[P("  log",FN),P("("),P(n,WH,SEL if bg=='all' else None),P(".name);")],[P("}")]]
  st=[(0,L("usr")),(1.1,L("usr",SEL)),(2.4,L("usr",'all'))]+[(4+.13*i,L("user"[:i+1],'all')) for i in range(4)]
  editor(d,410,"app.js",st,t,460,keys=["Ctrl","Shift","L"],press=2.4)
def a2(d,t):
  def L(n,b=None): return [[P("function ",KW),P(n,FN,b),P("(cart) {")],[P("  return ",KW),P("cart."),P("sum",FN),P("();")],[P("}")],[P("// used in 12 files",CM)],[P("show(",FN),P(n,FN,b),P("(cart));")]]
  def box(txt):
    def f(d,u,y): d.rr(330,y+140,520,82,12,(.05,.06,.11),CY); d.text(txt+("|" if int(u*3)%2==0 else ""),356,y+194,38,WH,f=MONO,b=False)
    return f
  w="getTotal"
  st=[(0,L("calc")),(1.1,L("calc",SEL)),(2.2,L("calc",SEL),box("calc"))]+[(3+.1*i,L("calc",SEL),box(w[:i+1])) for i in range(8)]+[(4.5,L(w,GRN))]
  editor(d,410,"cart.js",st,t,460,keys=["F2"],press=2.2)
def a3(d,t):
  body=lambda bad:[[P("function ",KW),P("Counter",FN),P("() {")],[P("  const ",KW),P("[n, setN] =")],[P("    "),P("useState",FN,None,1) if bad else P("useState",FN),P("("),P("0",NUM),P(");")],[P("}")]]
  imp=[P("import ",KW),P("{ useState } "),P("from ",KW),P("'react'",STR)]
  imp=[(s[0],s[1],GRN) for s in imp]
  def menu(sel):
    def f(d,u,y):
      d.rr(230,y+325,700,150,14,(.05,.06,.11),CY); d.rr(240,y+335,680,62,10,SEL,fa=.55 if sel else .25); d.text('Add import from "react"',262,y+378,34); d.text("Change spelling",262,y+446,34,DIM)
    return f
  st=[(0,[[]]+body(1)),(2.2,[[]]+body(1),menu(0)),(3.4,[[]]+body(1),menu(1)),(4.2,[imp]+body(0))]
  editor(d,410,"Counter.jsx",st,t,500,keys=["Ctrl","."],press=2.2)
# ---------- Reel C
def c1(d,t):
  L=lambda m:[[P("const ",KW),P("user = "),P("load",FN),P("();")],[P("user."),P("nmae",WH,None,1)]+([P("  "),P(" 'nmae' does not exist ",(1,.85,.83),RED)] if m else []),[P("save",FN),P("(user);")]]
  editor(d,410,"user.ts",[(0,L(0)),(3,L(1))],t,340,install="Error Lens")
  if t<3 and t>1: d.rr(420,560,540,76,12,(.05,.06,.11),DIM); d.text("Hover to see the error...",444,609,34,DIM)
def c2(d,t):
  L=lambda m:[[P("function ",KW),P("login",FN),P("(user) {")],[P("  if",KW),P(" (!user) "),P("return",KW),P(";")],[P("  sleep",FN),P("("),P("3000",NUM),P(");")]+([P("  "),P(" Riya, 2 months ago ",(.93,.87,1),PU)] if m else []),[P("}")]]
  def pop(d,u,y): d.rr(330,y+262,640,130,14,(.05,.06,.11),PU); d.text("Riya, 2 months ago",360,y+312,34,(.85,.72,1)); d.text('"temp fix, remove later"',360,y+364,34,WH)
  editor(d,410,"login.js",[(0,L(0)),(2.8,L(1)),(4.2,L(1),pop)],t,430,install="GitLens")
def c3(d,t):
  L=lambda a,b:[[P("function ",KW),P(a,FN,GRN) if b else P(a,FN,None,1),P("(msg) {")],[P("  log",FN),P("("),P("\"Mesage sent\"" if not b else "\"Message sent\"",STR,GRN) if b else P("\"Mesage sent\"",STR,None,1),P(");")],[P("}")]]
  editor(d,410,"mail.js",[(0,L("recieveMail",0)),(4,L("receiveMail",1))],t,340,install="Code Spell Checker")
# ---------- Reel B
def fade(d,t,t0,f):
  p=ease((t-t0)/.4)
  if p>0: d.a=p; d.c.save(); d.c.translate(0,(1-p)*40); f(); d.c.restore(); d.a=1
def proc(d,x,y,w,name,c,mem):
  d.rr(x,y,w,430,24,CARD,c,4); d.text(name,x+w/2,y+62,40,c,'c'); 
  d.rr(x+30,y+100,w-60,130,16,HEAD); d.text("Own code",x+w/2,y+178,36,WH,'c'); d.rr(x+30,y+255,w-60,140,16,c,fa=.28); d.text(mem,x+w/2,y+338,36,WH,'c')
def b1(d,t):
  fade(d,t,.2,lambda:proc(d,60,410,455,"Chrome",PU,"Own memory")); fade(d,t,1.4,lambda:proc(d,565,410,455,"VS Code",CY,"Own memory"))
  def f(): d.rr(60,900,960,130,20,CARD,GRN); d.text("One crashes, the other keeps running",540,980,44,GRN,'c',maxw=900)
  fade(d,t,3.8,f)
def b2(d,t):
  d.rr(60,410,960,480,24,CARD,CY,4); d.text("One process",540,472,40,CY,'c')
  for i in range(3):
    def f(i=i):
      x=100+i*300; d.rr(x,505,280,210,18,HEAD,COL[i]); d.text(f"Thread {i+1}",x+140,560,36,COL[i],'c'); d.text("own stack",x+140,690,32,DIM,'c')
      d.col(COL[i]); d.c.set_line_width(6); d.c.new_path()
      for q in range(41): d.c.line_to(x+40+q*5,615+22*math.sin(q*.35+t*6+i))
      d.c.stroke()
    fade(d,t,.3+.5*i,f)
  def g(): d.rr(100,745,880,110,18,GRN,fa=.28); d.text("Shared heap memory",540,815,42,WH,'c')
  fade(d,t,2.2,g)
  def h(): d.rr(60,920,960,130,20,CARD,RED); d.text("Same data = race conditions. Use locks.",540,1000,44,RED,'c',maxw=900)
  fade(d,t,4.4,h)
def b3(d,t):
  rows=[("Memory","Separate","Shared"),("Creation","Heavier","Lighter"),("A crash","Stays isolated","Can kill all"),("Talk via","IPC","Shared data")]
  d.rr(60,410,960,560,24,CARD,(.25,.29,.42)); d.text("Process",520,478,42,PU,'c'); d.text("Thread",845,478,42,CY,'c')
  for i,r in enumerate(rows):
    def f(i=i,r=r):
      y=510+i*112; d.rr(80,y,920,98,14,HEAD); d.text(r[0],110,y+63,36,DIM); d.text(r[1],520,y+63,38,WH,'c'); d.text(r[2],845,y+63,38,WH,'c')
    fade(d,t,.3+i*.9,f)
  def h(): d.rr(60,1000,960,130,20,CARD,GRN); d.text("Isolation: process.  Speed + sharing: thread.",540,1080,44,GRN,'c',maxw=900)
  fade(d,t,4.6,h)
# ---------- Reel D
def node(d,x,y,w,t,s,c,fill=HEAD): d.rr(x-w/2,y-65,w,130,20,fill,c,4); d.text(t,x,y-4,42,c,'c'); d.text(s,x,y+42,32,WH,'c')
def d1(d,t):
  T=lambda x,n,c:node(d,x,500,340,n,"transaction",c); R=lambda x,n:node(d,x,900,340,n,"locked row",WH)
  T(260,"T1",PU);T(820,"T2",CY);R(260,"Row A");R(820,"Row B")
  d.arrow(210,575,210,820,GRN,ease((t-.6)/.5)); d.arrow(870,575,870,820,GRN,ease((t-1.2)/.5))
  if t>.9:d.text("holds",192,712,34,GRN,'r')
  if t>1.5:d.text("holds",888,712,34,GRN)
  d.arrow(330,575,740,820,RED,ease((t-2.6)/.6),dash=True); d.arrow(750,575,340,820,RED,ease((t-3.3)/.6),dash=True)
  if t>3.9 : d.pill("DEADLOCK" ,540,697,38,RED)
  def f(): d.rr(60,1020,960,120,20,CARD,RED); d.text("Each one waits for the other",540,1095,46,RED,'c')
  fade(d,t,4.6,f)
def steps(d,t,y,items,gap):
  for i,(a,b,c) in enumerate(items):
    def f(i=i,a=a,b=b,c=c):
      yy=y+i*190; d.rr(60,yy,960,165,22,CARD,c,3); d.c.new_path(); d.c.arc(140,yy+82,42,0,7); d.col(c); d.c.fill(); d.text(str(i+1),140,yy+98,46,(.05,.05,.1),'c'); d.text(a,215,yy+72,44,WH,maxw=780); d.text(b,215,yy+125,35,DIM,b=False,maxw=780)
    fade(d,t,.3+i*gap,f)
def d2(d,t): steps(d,t,410,[("Database finds the cycle","T1 waits for T2, T2 waits for T1",YE),("It picks a victim","Usually the cheapest one to undo",RED),("Victim is rolled back","Its locks are released",PU),("Other one commits","Your app retries the victim",GRN)],1.4)
def d3(d,t):
  S=lambda r,ok=1:[P("UPDATE ",KW),P("acc "),P("SET",KW),P(" ... "),P("WHERE ",KW),P("id="),P(r,NUM,None if ok is None else (GRN if ok else RED))]
  bad=[[P("-- T1",CM)],S("1",None),S("2",None),[P("-- T2",CM)],S("2",0),S("1",0)]; good=bad[:4]+[S("1",1),S("2",1)]
  editor(d,410,"transfer.sql",[(0,bad),(2.8,good)],t,470,sz=36)
  for i,(s) in enumerate(["Same lock order everywhere","Short transactions","Retry on deadlock error"]):
    def f(i=i,s=s): d.rr(60,910+i*92,960,78,18,CARD,GRN,2); d.text("✓",100,962+i*92,38,GRN,f="DejaVu Sans"); d.text(s,160,962+i*92,40,WH)
    fade(d,t,3.2+i*.7,f)
# ---------- Reel E: SQL joins
def table(d,x,y,w,name,cols,rows,c,shown=99,hl=(),rh=58):
  d.text(name,x+4,y-14,34,c); d.rr(x,y,w,rh*(len(rows)+1),14,CARD,c,3)
  cw=w/len(cols)
  for i,k in enumerate(cols): d.text(k,x+cw*i+22,y+40,30,DIM)
  for r_,row in enumerate(rows):
    if r_>=shown: break
    if r_ in hl: d.rr(x+6,y+rh*(r_+1)+3,w-12,rh-6,8,hl[r_],fa=.35)
    for i,v in enumerate(row): d.text(v,x+cw*i+22,y+rh*(r_+1)+41,33,RED if v=="NULL" else WH)
US=[("1","Asha"),("2","Ravi"),("3","Meera")]; OR=[("1","Phone"),("2","Laptop"),("9","Mouse")]
def join(d,t,sql,cols,res,hu,ho,at=1.4):
  on=t>at
  table(d,60,440,455,"users",("id","name"),US,PU,hl=hu if on else {}); table(d,565,440,455,"orders",("user_id","item"),OR,CY,hl=ho if on else {})
  h=74+len(sql)*46; d.rr(60,700,960,h,18,CARD,(.25,.29,.42))
  for i,ln in enumerate(sql):
    x=92; yy=760+i*46
    for sp in ln: d.text(sp[0],x,yy,34,sp[1],f=MONO,b=False); d.font(34,MONO,False); x+=d.tw(sp[0])
  y=700+h+62
  if t>at+1: fade(d,t,at+1,lambda:table(d,60,y,960,"result",cols,res,GRN,shown=int((t-at-1)/.45)+1,rh=52))
SQ=lambda j:[[P("SELECT ",KW),P("name, item "),P("FROM ",KW),P("users")],[P(j,YE),P(" orders "),P("ON ",KW),P("id = user_id")]]
def e1(d,t): join(d,t,SQ("INNER JOIN"),("name","item"),[("Asha","Phone"),("Ravi","Laptop")],{0:GRN,1:GRN},{0:GRN,1:GRN})
def e2(d,t): join(d,t,SQ("LEFT JOIN"),("name","item"),[("Asha","Phone"),("Ravi","Laptop"),("Meera","NULL")],{0:GRN,1:GRN,2:YE},{0:GRN,1:GRN})
def e3(d,t): join(d,t,SQ("LEFT JOIN")+[[P("WHERE ",KW),P("user_id "),P("IS NULL",YE)]],("name","item"),[("Meera","NULL")],{2:YE},{})
R={
'43_vscode_cheatcodes':dict(top="VS Code Cheat Codes",hook=[("VS CODE",WH,150),("CHEAT CODES",YE,122),("that feel illegal",WH,82)],sub="#3 fixes your code for you",
 items=[("Edit every match",a1,[(0,"Renaming one by one? Stop.",RED),(2.4,"All matches selected at once",YE),(4.6,"Type once, change everywhere",GRN)]),("Rename in all files",a2,[(0,"Find + replace breaks code",RED),(2.2,"F2 renames the real symbol",YE),(4.5,"All 12 files updated safely",GRN)]),("Auto-fix errors",a3,[(0,"Red line? Don't google it.",RED),(2.2,"Open Quick Fix",YE),(4.2,"Import added for you",GRN)])],q=("Which one did you","NOT know?"),cm="Comment 1, 2 or 3",note="Mac: use Cmd instead of Ctrl"),
'44_ms_process_thread':dict(top="Process vs Thread",hook=[("MICROSOFT",CY,132),("INTERVIEW",WH,132),("Process vs Thread?",YE,92)],sub="Point 3 makes you stand out",
 items=[("Process = own memory",b1,[(0,"A process is a running program",WH),(1.8,"Each gets its own memory",YE),(3.8,"That is called isolation",GRN)]),("Thread = shared memory",b2,[(0,"Threads live inside a process",WH),(2.2,"They share the same heap",YE),(4.4,"Fast, but needs care",RED)]),("Compare, then conclude",b3,[(0,"Now give the comparison",WH),(4.6,"End with WHEN to use each",GRN)])],q=("Could you answer this","in 30 seconds?"),cm="Comment YES or NO",note=None),
'45_vscode_extensions':dict(top="VS Code Extensions",hook=[("3 FREE",YE,160),("VS CODE",WH,150),("extensions you need",WH,82)],sub="#2 exposes who wrote the bug",
 items=[("See errors inline",c1,[(0,"Hovering on every red line?",RED),(3,"Error shows right on the line",GRN)]),("Who wrote this line?",c2,[(0,"Who added sleep(3000)?!",RED),(2.8,"Author + date on the line",YE),(4.8,"No more git blame commands",GRN)]),("Catch typos in code",c3,[(0,"Typos survive code review",RED),(4,"Fixed before you commit",GRN)])],q=("Which one are you","installing first?"),cm="Comment 1, 2 or 3",note=None),
'46_ms_deadlock':dict(top="Database Deadlock",hook=[("MICROSOFT",CY,132),("INTERVIEW",WH,132),("How do you fix a",YE,84),("database deadlock?",YE,84)],sub="Answer it in 3 steps",
 items=[("Define the problem",d1,[(0,"Each holds one lock",WH),(2.6,"Each wants the other's lock",RED)]),("How the database fixes it",d2,[(0,"Most databases detect it",WH),(4.5,"So always code a retry",GRN)]),("How YOU prevent it",d3,[(0,"Opposite lock order = risk",RED),(2.8,"Same order = no cycle",GRN)])],q=("Could you answer this","in 30 seconds?"),cm="Comment YES or NO",note=None),
'47_ms_sql_joins':dict(top="SQL JOINs",hook=[("MICROSOFT",CY,132),("INTERVIEW",WH,132),("Explain SQL JOINs",YE,96)],sub="#3 is the follow-up question",
 items=[("INNER JOIN",e1,[(0,"Two tables, one question",WH),(1.4,"Only rows that match in both",GRN)]),("LEFT JOIN",e2,[(0,"Keep every row on the left",WH),(3.6,"No match? You get NULL",YE)]),("Users with no orders?",e3,[(0,"They will ask this next",YE),(2.6,"LEFT JOIN, then keep the NULLs",GRN)])],q=("Could you answer this","in 30 seconds?"),cm="Comment YES or NO",note=None)}
HK,IT,QT,CT=3.2,8.0,3.4,2.9; TOT=HK+3*IT+QT+CT
def frame(d,r,t):
  c=d.c; d.text("</> CodeInShorts",540,100,34,DIM,'c'); d.rr(0,0,max(2,W*t/TOT),10,1,CY)
  if t<HK:
    y=640
    for i,(s,k,sz) in enumerate(r['hook']):
      p=1 if i<2 else ease((t-.35)/.3); d.a=p; y+=sz*1.12; d.text(s,540,y,sz,k,'c',maxw=960); d.a=1
    p=ease((t-1.1)/.3); d.a=p; d.pill(r['sub'],540,y+130,46,PU,WH,40); d.a=1; return
  t-=HK
  if t<3*IT:
    i=int(t//IT); t-=i*IT; n,f,caps=r['items'][i]
    d.text(r['top'],540,190,48,WH,'c'); d.font(60); w=d.tw(n); m=min(1,790/w); w*=m; tot=w+130; x=540-tot/2
    s=1+.25*(1-ease(t/.3)); d.pill(f"#{i+1}",x+52,268,50*s,COL[i]); d.text(n,x+130,290,60*m,WH)
    for k in range(3): d.rr(435+k*75,340,60,9,4,COL[k] if k<=i else (.25,.28,.38))
    f(d,t); cp=[q for q in caps if q[0]<=t][-1]; u=ease((t-cp[0])/.25); d.font(50); w=min(d.tw(cp[1]),900)
    d.a=u; d.rr(540-w/2-28,1200+20*(1-u),w+56,86,14,(.01,.015,.04)); d.text(cp[1],540,1261+20*(1-u),50,cp[2],'c',maxw=900); d.a=1
    if r['note'] and i!=1: d.text(r['note'],540,1345,32,DIM,'c')
    return
  t-=3*IT
  if t<QT:
    d.text(r['q'][0],540,640,74,WH,'c',maxw=940); d.text(r['q'][1],540,740,84,YE,'c')
    if '1' in r['cm']:
      for k in range(3): u=ease((t-.2-.15*k)/.3); d.a=u; d.pill(str(k+1),340+k*200,900,74*(.7+.3*u),COL[k],px=46); d.a=1
    else:
      for k,s in enumerate(("YES","NO")): u=ease((t-.2-.15*k)/.3); d.a=u; d.pill(s,390+k*300,900,70,(GRN,RED)[k],px=54); d.a=1
    d.text(r['cm'],540,1060,56,WH,'c'); return
  t-=QT; s=1+.03*math.sin(t*7)
  d.text("New coding short",540,660,80,WH,'c'); d.text("every day, 1 PM IST",540,760,72,CY,'c'); d.pill("SUBSCRIBE",540,930,74*s,(1,.18,.2),WH,70); d.text("Save this for your interview" if 'ms_' in r['id'] else "Save this for later",540,1090,50,DIM,'c')
def audio(path,seed):
  sr=44100;n=int(TOT*sr);o=np.zeros(n+sr);rg=np.random.default_rng(seed);b=60/96
  def add(x,t,g):
    i=int(t*sr); x=x[:max(0,len(o)-i)]; o[i:i+len(x)]+=x*g
  T=lambda d:np.arange(int(d*sr))/sr
  root=[57,53,48,55] if seed%2 else [50,58,53,48]; f=lambda m:440*2**((m-69)/12)
  k=T(.28);kick=np.sin(2*np.pi*(45*k+5*(1-np.exp(-k*28))))*np.exp(-k*13); hh=T(.05);sn=T(.16)
  minor={57,50}
  bar=0
  while bar*4*b<TOT:
    t0=bar*4*b; r=root[bar%4]; ch=[r,r+(3 if r in minor else 4),r+7,r+12]; u=T(4*b); env=np.minimum(u/.15,1)*np.minimum((4*b-u)/.3,1)
    add(sum(np.sin(2*np.pi*f(m)*u)+.25*np.sin(4*np.pi*f(m)*u) for m in ch)*env,t0,.032)
    add(np.sin(2*np.pi*f(r-12)*u)*env,t0,.13)
    for q in range(8):
      e=T(.35); m=ch[(q*3+bar)%4]+12; add((np.sin(2*np.pi*f(m)*e)+.3*np.sin(4*np.pi*f(m)*e))*np.exp(-e*9)*np.minimum(e/.004,1),t0+q*b/2,.07)
      add(np.diff(rg.normal(size=len(hh)),append=0)*np.exp(-hh*90),t0+q*b/2,.03)
    for q in(0,2.5): add(kick,t0+q*b,.38)
    for q in(1,3): add(rg.normal(size=len(sn))*np.exp(-sn*30),t0+q*b,.055)
    bar+=1
  for t in [HK+i*IT for i in range(4)]:
    e=T(.4); add(np.cumsum(rg.normal(size=len(e)))/60*np.sin(np.pi*e/.4)**2,t-.25,.25); e=T(.3); add(np.sin(2*np.pi*880*e)*np.exp(-e*14),t,.13)
  o=o[:n]; o[-int(.6*sr):]*=np.linspace(1,0,int(.6*sr)); o=np.tanh(o*1.3); o*=.7/abs(o).max()
  import wave; w=wave.open(path,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((o*32767).astype('<i2').tobytes());w.close()
def main():
  os.makedirs('reels',exist_ok=True)
  bg=bgsurf(); ids=list(R)
  for i,k in enumerate(ids): R[k]['id']=k
  def draw(k,t):
    sf=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(sf);c.set_source_surface(bg);c.paint();frame(D(c),R[k],t);return sf
  if sys.argv[1]=='test':
    for k in ids:
      ts=[1.8]+[HK+i*IT+x for i in range(3) for x in(2.9,7.3)]
      sh=C.ImageSurface(C.FORMAT_RGB24,8*400,711);c=C.Context(sh)
      for j,t in enumerate(ts): c.save();c.translate(j*400,0);c.scale(400/W,400/W);c.set_source_surface(draw(k,t));c.paint();c.restore()
      sh.write_to_png(f"reels/test_{k}.png")
  else:
    k=sys.argv[1]; audio(f"reels/{k}.wav",ids.index(k)); tmp=f"reels/tmp_{k}.mp4"
    p=subprocess.Popen(f"ffmpeg -y -v error -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r {FPS} -i - -i reels/{k}.wav -c:v libx264 -preset veryfast -crf 20 -maxrate 800k -bufsize 1600k -pix_fmt yuv420p -c:a aac -b:a 96k -shortest -movflags +faststart {tmp}".split(),stdin=subprocess.PIPE)
    for n in range(int(TOT*FPS)): p.stdin.write(draw(k,n/FPS).get_data())
    p.stdin.close()
    if p.wait()==0: os.rename(tmp,f"reels/{k}.mp4")
if __name__=='__main__': main()
