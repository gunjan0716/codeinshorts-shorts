# 14 theory reels built on interview_render's  drawing kit.
import sys, math
import interview_render as G
from interview_render import *
ck=lambda d,x,y,r,c:(d.c.new_path(),d.c.arc(x,y,r,0,7),d.col(c),d.c.fill())
def foot(d,t,at,txt,c,y=1040):
  if txt: fade(d,t,at,lambda:(d.rr(60,y,960,110,20,CARD,c),d.text(txt,540,y+70,42,c,'c',maxw=900)))
def ST(*it,f=None,fc=GRN):
  C4=[YE,CY,PU,GRN]
  return lambda d,t:(steps(d,t,410,[(a,b,C4[i]) for i,(a,b) in enumerate(it)],1.5 if len(it)<4 else 1.3),foot(d,t,5,f,fc) if len(it)<4 else None)
def CP(a,b,rows,f=None):
  def g(d,t):
    n=len(rows); d.rr(60,410,960,100+n*122,24,CARD,(.25,.29,.42)); d.text(a,510,478,40,PU,'c',maxw=300); d.text(b,840,478,40,CY,'c',maxw=300)
    for i,r in enumerate(rows):
      def q(i=i,r=r):
        y=505+i*122; d.rr(80,y,920,106,14,HEAD); d.text(r[0],104,y+66,32,DIM,maxw=230); d.text(r[1],510,y+66,34,WH,'c',maxw=300); d.text(r[2],840,y+66,34,WH,'c',maxw=300)
      fade(d,t,.3+i*.9,q)
    foot(d,t,5,f,GRN,y=1040)
  return g
def FL(*n,f=None,fc=GRN):
  def g(d,t):
    N=len(n); h=min(118,(600-(N-1)*46)/N); s=[PU,CY,YE,GRN,RED]
    for i,(a,b) in enumerate(n):
      y=410+i*(h+46)
      def q(i=i,a=a,b=b,y=y):
        d.rr(130,y,820,h,20,CARD,s[i%5],3); d.text(a,540,y+h*.45,40,WH,'c',maxw=780); d.text(b,540,y+h*.82,30,DIM,'c',b=False,maxw=780)
      fade(d,t,.3+i*1.1,q)
      if i: d.arrow(540,y-44,540,y-12,DIM,ease((t-.1-i*1.1)/.3),6)
    foot(d,t,5.2,f,fc)
  return g
def CO(title,lines,hl=None,at=2.6,f=None,fc=GRN,sz=34):
  def paint(on): return [[(s[0],WH if on and i in (hl or ()) and s[1]==CM else s[1],YE if on and i in (hl or ()) else None) for s in ln] for i,ln in enumerate(lines)]
  def g(d,t): editor(d,410,title,[(0,paint(0)),(at,paint(1))],t,120+int(len(lines)*sz*1.62),sz=sz); foot(d,t,4.6,f,fc)
  return g
def J(s):  # tiny Java colouring
  import re; out=[]
  for w in re.findall(r"(?://|--).*|\"[^\"]*\"|\w+|\s+|[^\w\s]",s):
    c=CM if w[:2] in('//','--') else STR if w[0]=='"' else NUM if w[0].isdigit() else KW if w in('class','private','public','void','new','return','extends','int','double','abstract','super','protected','boolean','final','BEGIN','COMMIT','UPDATE','SET','WHERE') else (.45,.85,.9) if w[0].isupper() else WH
    out.append((w,c))
  return out or [(" ",WH)]
JV=lambda *l:[J(x) for x in l]
def lock(d,x,y,c,s=1): d.col(c); d.c.set_line_width(6*s); d.c.new_path(); d.c.arc(x,y-14*s,13*s,math.pi,0); d.c.stroke(); d.rr(x-20*s,y-14*s,40*s,32*s,6*s,c)
def BK(cells,lk=None,f=None,fc=GRN,hi=None,idx=None):
  # hash map buckets: cells={bucket:[(key,time)]}
  def g(d,t):
    if idx: d.text(idx,540,450,38,YE,'c',f=MONO,b=False,maxw=940)
    for i in range(6):
      y=(480 if idx else 420)+i*92; lc=RED if lk and (lk=='all' or i in lk) and t>1.4 else (.25,.29,.42)
      d.rr(70,y,110,78,12,HEAD,lc,4); d.text(str(i),125,y+52,36,DIM if i!=hi else YE,'c')
      if lc==RED: lock(d,980,y+42,RED)
      x=215
      for k,at in cells.get(i,[]):
        def q(k=k,x=x,y=y): d.arrow(x-33,y+39,x-4,y+39,DIM,1,4); d.rr(x+8,y,205,78,12,CARD,CY); d.text(k,x+110,y+52,34,WH,'c',maxw=180)
        fade(d,t,at,q); x+=250
    foot(d,t,4.8,f,fc,y=1060)
  return g
def TL(rows,f=None,fc=GRN):
  # core timelines: rows=[(name,"ABAB")]
  def g(d,t):
    for i,(nm,s) in enumerate(rows):
      y=450+i*250; d.text(nm,70,y,38,DIM); d.rr(60,y+24,960,150,18,CARD,(.25,.29,.42)); w=930/len(s); p=min(1,max(0,(t-.4)/3.6))*len(s)
      for k,ch in enumerate(s):
        if p>k: ww=min(1,p-k)*w; d.rr(75+k*w,y+40,max(3,ww-6),118,min(10,ww/3),PU if ch=='A' else CY); 
        if p>k+.7: d.text(ch,75+k*w+w/2-3,y+116,46,(.05,.05,.1),'c')
      if t>1: 
        for j,(n,c) in enumerate((("Loop A",PU),("Loop B",CY))): d.rr(340+j*230,450+len(rows)*250-20,34,34,8,c); d.text(n,388+j*230,450+len(rows)*250+8,34,WH)
    foot(d,t,4.4,f,fc)
  return g
def pages(d,t):
  d.text("Process sees",230,450,36,PU,'c'); d.text("Real RAM",850,450,36,CY,'c'); mp=[3,0,4]
  for i in range(3): d.rr(80,480+i*130,300,105,14,CARD,PU); d.text(f"Page {i}",230,545+i*130,38,WH,'c')
  for i in range(5):
    u=i in mp and t>1.4+mp.index(i)*.8; d.rr(700,480+i*100,300,84,14,CARD,GRN if u else (.25,.29,.42)); d.text(f"Frame {i}",850,534+i*100,36,WH if u else DIM,'c')
  for i,m in enumerate(mp): d.arrow(385,532+i*130,690,522+m*100,GRN,ease((t-1.2-i*.8)/.5))
  foot(d,t,4.8,"Next to each other for the app, scattered in RAM",YE)
def graph(d,t):
  N={'Root':(200,480,YE),'A':(500,480,GRN),'B':(820,480,GRN),'C':(500,700,GRN),'X':(240,900,RED),'Y':(640,900,RED)}
  for a,b in(('Root','A'),('A','B'),('A','C')):
    (x1,y1,_),(x2,y2,_)=N[a],N[b]; v=abs(y2-y1)>9; d.arrow(x1+(0 if v else 90),y1+(50 if v else 0),x2-(0 if v else 95),y2-(55 if v else 0),DIM,ease((t-.8)/.6))
  u=ease((t-.8)/.6); d.arrow(328,885,545,885,DIM,u); d.arrow(552,915,335,915,DIM,u)
  for k,(x,y,c) in N.items(): dead=c==RED and t>3; d.a=.45 if dead else 1; d.rr(x-85,y-45,170,90,20,CARD,c if t>1.6 or k=='Root' else DIM,4); d.text(k,x,y+15,42,WH,'c'); d.a=1
  if t>3: d.text("not reachable",892,912,36,RED,'c',maxw=280)
  foot(d,t,4.6,"Not reachable from a root = garbage",RED)
def lru(d,t):
  S=[(0,["C","B","A"],"Cache is full (size 3)",WH),(1.8,["A","C","B"],"Use A: it moves to the front",CY),(4,["D","A","C"],"Add D: B is removed",GRN)]
  s=[q for q in S if q[0]<=t][-1]; d.text("newest",190,470,34,GRN,'c'); d.text("oldest",890,470,34,RED,'c')
  for i,k in enumerate(s[1]):
    x=70+i*350; new=s[0]>0 and i==0; d.rr(x,500,240,200,26,CARD,YE if new else PU,5); d.text(k,x+120,630,96,YE if new else WH,'c')
    if i<2: d.arrow(x+252,600,x+336,600,DIM)
  d.rr(60,770,960,120,20,HEAD); d.text(s[2],540,845,46,s[3],'c')
  if s[0]==4: d.text("B was the least recently used",540,970,40,RED,'c')
def curve(d,t):
  d.col(DIM); d.c.set_line_width(5); d.c.new_path(); d.c.move_to(140,430); d.c.line_to(140,960); d.c.line_to(1000,960); d.c.stroke(); d.text("CPU use",160,450,34,DIM); d.text("more processes  >",1000,1012,34,DIM,'r')
  p=min(1,t/4); F=lambda u:940-460*math.sin(min(u,.62)/.62*math.pi/2) if u<.62 else 480+430*(1-math.exp(-(u-.62)*13))
  d.c.set_line_width(10); d.c.new_path()
  for i in range(int(p*200)+1): u=i/200; d.col(GRN if u<.62 else RED); d.c.line_to(150+u*830,F(u)); (d.c.stroke(),d.c.move_to(150+u*830,F(u)))
  if t>2.9: d.text("thrashing starts",700,440,38,RED,'c')
MS=lambda *l:[("MICROSOFT",CY,132),("INTERVIEW",WH,132)]+[(x,YE,z) for x,z in l]
def reel(top,hook,sub,items): return dict(top=top,hook=MS(*hook),sub=sub,items=items,q=("Could you answer this","in 30 seconds?"),cm="Comment YES or NO",note=None)
B={
'49_ms_url':reel("You Type a URL",[("You type a URL.",92),("What happens?",92)],"Answer it in 3 steps",[
 ("Find the address",FL(("Browser and OS cache","Asked before? Use the saved answer"),("DNS server","Turns the name into an IP address"),("IP address found","like 142.250.0.1"),f="DNS: name in, IP address out"),[(0,"Computers need a number",WH),(2.4,"DNS is the internet's phone book",YE)]),
 ("Connect safely",FL(("TCP handshake","SYN, SYN-ACK, ACK"),("TLS handshake","Check the certificate, agree on keys"),("HTTPS is ready","Everything is encrypted now"),f="Bonus: HTTP/3 uses QUIC, not TCP",fc=YE),[(0,"Now open a connection",WH),(2.4,"TLS puts the S in HTTPS",GRN)]),
 ("Get it and draw it",ST(("Send the request","GET / over HTTPS"),("Server sends HTML","The browser starts reading it"),("Fetch CSS, JS, images","More requests, often in parallel"),("Render the page","Layout, then paint")),[(0,"Request, response, render",WH),(4.6,"Page is on the screen",GRN)])]),
'50_ms_hashmap':reel("How HashMap Works",[("How does a",92),("HashMap work?",100)],"#2 is the follow-up question",[
 ("Key becomes a number",BK({2:[("cat",2)],5:[("dog",3)]},hi=2,idx='hash("cat") -> bucket 2',f="Go straight to the bucket: O(1) average"),[(0,"put(\"cat\", 1)",WH),(2,"The hash picks the bucket",YE)]),
 ("Two keys, one bucket",BK({2:[("cat",.2),("cow",1.6),("cap",2.6)],5:[("dog",.2)]},hi=2,f="Java 8+: a long chain becomes a tree",fc=YE),[(0,"This is a collision",RED),(1.6,"Keep both in a chain",YE),(3.6,"equals() finds the right key",GRN)]),
 ("It grows by itself",ST(("Start with 16 buckets","Java's default size"),("More than 75% full?","That means more than 12 entries"),("Double the buckets","Then spread the entries again"),f="Know the size? Set it at the start"),[(0,"Full maps get slow",WH),(3,"So it doubles",GRN)])]),
'51_ms_mutex':reel("Mutex vs Semaphore",[("Mutex vs",100),("Semaphore?",100)],"They are not the same thing",[
 ("Mutex: one key",ST(("Thread A takes the lock","Now A is the owner"),("Thread B has to wait","Only one inside at a time"),("A unlocks, B goes in","Only the owner should unlock"),f="Like a bathroom with one key"),[(0,"Mutex = mutual exclusion",WH),(3,"One thread at a time",YE)]),
 ("Semaphore: N permits",ST(("Start with 3 permits","Three threads can enter"),("The 4th thread waits","The count is now 0"),("Someone leaves","The count goes up, one more enters"),f="Like a parking lot with 3 spots"),[(0,"Semaphore = a counter",WH),(3,"Up to N threads at a time",YE)]),
 ("Say the difference",CP("Mutex","Semaphore",[("Inside","1 thread","N threads"),("Owner","Yes","No"),("Who frees it","The owner","Any thread"),("Use it to","Protect data","Limit access")],"A binary semaphore still has no owner"),[(0,"Now compare them",WH),(4.6,"Ownership is the key point",GRN)])]),
'52_ms_tcp_udp':reel("TCP vs UDP",[("TCP vs UDP?",110),("Which app uses which?",80)],"Real examples win this one",[
 ("TCP checks everything",ST(("Connect first","SYN, SYN-ACK, ACK"),("Lost data is sent again","The receiver confirms what it got"),("Data arrives in order","Even if packets do not"),f="Like registered post"),[(0,"TCP = reliable",WH),(4,"Safe, but more work",YE)]),
 ("UDP just sends",ST(("No connection","Send the first packet right away"),("No resend","A lost packet stays lost"),("No order","The app must deal with it"),f="Like shouting across a room",fc=YE),[(0,"UDP = fast and simple",WH),(4,"Less delay, no promises",YE)]),
 ("Which one, when?",CP("TCP","UDP",[("Lost data","Sent again","Gone"),("Order","Kept","Not kept"),("Delay","Higher","Lower"),("Used for","Login, files","Calls, games")],"Need every byte: TCP. Need it now: UDP."),[(0,"Compare, then give examples",WH),(4.6,"A late video frame is useless",GRN)])]),
'53_ms_two_loops':reel("Two Infinite Loops",[("2 infinite loops,",92),("1 CPU core. Parallel?",88)],"It is a trick question",[
 ("The short answer: no",TL([("1 core","ABABABAB")],f="One core runs one thread at a time",fc=RED),[(0,"Watch a single core",WH),(4.2,"Never both at the same moment",RED)]),
 ("But both keep running",ST(("Scheduler gives A a slice","A few milliseconds"),("A timer interrupts it","Even inside while(true)"),("Now B gets a slice","Then A again, and so on"),f="This is concurrency"),[(0,"So why do both make progress?",WH),(2.8,"The OS takes the CPU back",YE)]),
 ("Two cores: yes",TL([("Core 1","AAAAAAAA"),("Core 2","BBBBBBBB")],f="This is parallelism"),[(0,"Now give them two cores",WH),(4.2,"Concurrent is not parallel",GRN)])]),
'54_ms_acid':reel("ACID Properties",[("Explain ACID",110),("in databases",92)],"Use one bank transfer",[
 ("A: all or nothing",CO("transfer.sql",JV("BEGIN;","UPDATE acc SET bal = bal - 500","  WHERE id = 1;","-- crash here?","UPDATE acc SET bal = bal + 500","  WHERE id = 2;","COMMIT;"),hl=(3,),f="Atomicity: both updates, or none"),[(0,"Send 500 from one account to another",WH),(2.6,"Crash? The first update is undone",YE)]),
 ("C and I: stay correct",ST(("Consistency","The rules hold before and after"),("Example","Balance can never go below 0"),("Isolation","Transactions do not disturb each other"),f="Isolation has levels: ask which one",fc=YE),[(0,"C = rules are never broken",WH),(3,"I = no half-done data leaks out",YE)]),
 ("D: it survives a crash",FL(("Write to the log","Change is saved on disk first"),("Say 'committed'","The user sees success"),("Power cut","Memory is lost, the log is not"),f="Durability: replay the log on restart"),[(0,"Committed means permanent",WH),(3.4,"The log brings it back",GRN)])]),
'55_ms_virtual_memory':reel("Virtual Memory",[("What is",92),("virtual memory?",104)],"Not just 'extra RAM'",[
 ("Every app gets its own map",pages,[(0,"Apps never see real addresses",WH),(1.4,"Each page maps to a RAM frame",GRN)]),
 ("Who translates?",FL(("Virtual address","The app asks for its data"),("TLB","A tiny, fast cache of recent answers"),("Page table","Checked when the TLB misses"),f="The CPU's MMU does this every time"),[(0,"Every access is translated",WH),(2.4,"The TLB keeps it fast",YE)]),
 ("Why do we need it?",ST(("Protection","One app cannot read another's memory"),("Bigger than RAM","Unused pages can wait on disk"),("Simple for apps","Memory looks like one clean block"),f="Protection first, then 'more memory'"),[(0,"Give three reasons",WH),(4,"Do not stop at the second one",YE)])]),
'56_ms_oop':reel("4 Pillars of OOP",[("4 pillars of OOP",100),("with examples",84)],"One example for each",[
 ("Encapsulation + Abstraction",CO("Account.java",JV("class Account {","  private int balance;","  public void deposit(int x) {","    if (x > 0) balance += x;","  }","}"),hl=(1,),f="Hide the data. Show simple methods."),[(0,"Nobody can set balance = -100",WH),(2.6,"private hides the inside",YE)]),
 ("Inheritance",CO("Savings.java",JV("class Savings","    extends Account {","  void addInterest() {","    deposit(50);","  }","}"),hl=(1,),f="Savings IS an Account: reuse its code"),[(0,"A child gets the parent's methods",WH),(2.6,"Use it only for 'is a'",YE)]),
 ("Polymorphism",CO("Main.java",JV("Shape a = new Circle(2);","Shape b = new Square(3);","","a.area(); // circle's version","b.area(); // square's version"),hl=(3,4),f="Same call, different behaviour"),[(0,"Both are just a Shape",WH),(2.6,"Java picks the method at run time",GRN)])]),
'57_ms_gc':reel("Garbage Collection",[("How does garbage",88),("collection work?",96)],"Start with one word: reachable",[
 ("What is garbage?",graph,[(0,"Start from the roots",WH),(1.6,"Follow every reference",GRN),(3,"X and Y point to each other. Still garbage!",RED)]),
 ("How it cleans up",ST(("Mark","Find every object still in use"),("Sweep","Free the ones not marked"),("Compact","Move the rest together, no gaps"),f="You never call free() in Java"),[(0,"Three classic steps",WH),(4,"Memory is clean again",GRN)]),
 ("Why it is fast",FL(("Young: Eden","New objects start here"),("Young: Survivor","Still alive after a cleanup"),("Old generation","Lived long enough"),f="Most objects die young",fc=YE),[(0,"Java sorts objects by age",WH),(3,"Clean the young area more often",YE)])]),
'58_ms_lru':reel("LRU Cache",[("Design an",92),("LRU cache",112)],"#3 is only a few lines",[
 ("The idea",lru,[(0,"LRU = least recently used",WH),(4,"The oldest one goes out",YE)]),
 ("Two structures, O(1)",ST(("HashMap","Find any key in O(1)"),("Doubly linked list","Keeps the order of use"),("Together","Move or remove a node in O(1)"),f="The map points to the list nodes"),[(0,"One structure is not enough",WH),(4,"get and put are both O(1)",GRN)]),
 ("Shortcut in Java",CO("LRU.java",JV("class LRU<K,V> extends","    LinkedHashMap<K,V> {","  final int cap;","  LRU(int c) {","    super(c, 0.75f, true);","    cap = c;","  }","  protected boolean removeEldestEntry(","      Map.Entry<K,V> e) {","    return size() > cap; }","}"),hl=(4,9),sz=32,at=2.4),[(0,"Java already has the list + map",WH),(2.4,"true = keep the order of use",YE),(5,"But be ready to build it by hand",RED)])]),
'59_ms_page_fault':reel("Page Fault",[("What is a",92),("page fault?",112)],"It is not always an error",[
 ("The page is not ready",FL(("App reads an address","The CPU checks the page table"),("Page is not in RAM","The entry says 'not present'"),("CPU calls the OS","This is the page fault"),f="It is a signal, not a crash"),[(0,"A normal read...",WH),(2.4,"...but the data is not there",RED)]),
 ("How the OS fixes it",ST(("Pause the thread","Check that the address is valid"),("Find a free frame","Or remove an old page"),("Load the page from disk","This is the slow part"),("Update the table, retry","The app never notices")),[(0,"Four steps",WH),(4.6,"The same instruction runs again",GRN)]),
 ("Three kinds",ST(("Minor","Page is in RAM, just not mapped"),("Major","Must be read from disk: slow"),("Invalid","Bad address: segmentation fault"),f="Only the last one kills your app",fc=RED),[(0,"This makes you stand out",YE)])]),
'60_ms_aggregation':reel("Aggregation vs Composition",[("Aggregation vs",96),("Composition?",104)],"Ask: who dies with whom?",[
 ("Aggregation: can live alone",CO("Team.java",JV("class Team {","  private List<Player> players;","","  Team(List<Player> p) {","    players = p;","  }","}"),hl=(3,),f="Team is gone? Players still exist."),[(0,"A team HAS players",WH),(2.6,"Players come from outside",YE)]),
 ("Composition: part of it",CO("House.java",JV("class House {","  private final Room room;","","  House() {","    room = new Room();","  }","}"),hl=(4,),f="House is gone? The room is gone too.",fc=RED),[(0,"A house HAS rooms",WH),(2.6,"The house creates its own room",YE)]),
 ("Say it in one table",CP("Aggregation","Composition",[("Bond","Weak","Strong"),("Part made by","Someone else","The owner"),("Lifetime","Separate","Same"),("Example","Team, player","House, room")],"Both mean 'has a'"),[(0,"Compare them",WH),(4.6,"Lifetime is the key word",GRN)])]),
'61_ms_thrashing':reel("Thrashing",[("What is",92),("thrashing?",120)],"Why your PC freezes",[
 ("Busy doing nothing",FL(("Too many programs","Not enough RAM for all"),("Pages go out to disk","And are needed again at once"),("Non-stop page faults","The disk works, the CPU waits"),f="More swapping than real work",fc=RED),[(0,"RAM is full",WH),(2.4,"Pages keep going in and out",RED)]),
 ("What it looks like",curve,[(0,"More programs, more CPU use...",GRN),(2.9,"...until it suddenly falls",RED)]),
 ("How to fix it",ST(("Run fewer programs","Pause some until RAM is free"),("Working set","Give each one the pages it really uses"),("Add more RAM","The simple fix"),f="Adding more programs makes it worse",fc=RED),[(0,"Three good answers",WH),(3,"'Working set' is the term to say",YE)])]),
'62_ms_concurrent_map':reel("ConcurrentHashMap",[("How does",88),("ConcurrentHashMap",92),("lock?",92)],"Hint: not the whole map",[
 ("Old way: lock it all",BK({1:[("A",.2)],2:[("cat",.2)],4:[("B",.2)]},lk='all',f="One writer blocks everyone",fc=RED),[(0,"Hashtable has one big lock",WH),(1.4,"Every thread waits",RED)]),
 ("New way: lock one bucket",BK({1:[("A",.2)],2:[("cat",.2),("cow",2.6)],4:[("B",.2)]},lk=(2,),f="Empty bucket? No lock, just CAS"),[(0,"Java 8+ locks a single bucket",WH),(2.6,"Others keep writing",GRN)]),
 ("Say the difference",CP("Hashtable","Concurrent",[("Lock on","Whole map","One bucket"),("Reads","Locked","No lock"),("Threads","Wait in line","Work together"),("null keys","No","No")],"HashMap itself is not thread-safe"),[(0,"Now compare",WH),(4.6,"Reads never wait",GRN)])]),
}
G.R.clear(); G.R.update(B)
if __name__=='__main__': G.main()
