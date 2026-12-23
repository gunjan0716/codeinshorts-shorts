# Runs the real app, checks every step, and saves the frames used in the video.
import json
from playwright.sync_api import sync_playwright, expect
VW,VH,S=390,814,434/390
import os; os.makedirs('cap',exist_ok=True)
clips={}; cur=None; n=0
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_context(viewport={'width':VW,'height':VH},device_scale_factor=S).new_page()
    errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
    def snap(d,tap=None):
        global n; n+=1; f=f'cap/{n:04d}.jpg'; pg.screenshot(path=f,type='jpeg',quality=95); clips[cur].append([f,d,tap])
    def start(c):
        global cur; cur=c; clips[c]=[]
    def tap(loc,after=.5,wait=120):
        bb=loc.bounding_box(); xy=[(bb['x']+bb['width']/2)*S,(bb['y']+bb['height']/2)*S]
        clips[cur][-1][1]+=.1; snap(.35,xy); loc.click(); pg.wait_for_timeout(wait); snap(after)
    def typ(label,txt,d=.09):
        l=pg.get_by_label(label,exact=True); l.click(); 
        for c in txt: pg.keyboard.type(c); snap(d)
    T=lambda t:pg.get_by_text(t,exact=True)
    B=lambda t:pg.get_by_role('button',name=t,exact=True)
    pg.goto('http://localhost:8099'); expect(T('Welcome back')).to_be_visible(); pg.wait_for_timeout(500)
    start('login'); snap(1.2)
    expect(B('Log in')).to_be_disabled()
    typ('Mobile number','98765abc43210'); expect(pg.get_by_label('Mobile number')).to_have_value('9876543210')
    typ('PIN','0000',.15); tap(B('Log in'),.6); expect(T('Wrong number or PIN. 2 tries left')).to_be_visible(); snap(2.4)
    typ('PIN','1234',.15); tap(B('Log in'),.6); expect(T('All services')).to_be_visible(); pg.wait_for_timeout(300); snap(3)
    start('dash'); snap(1.2); tap(pg.get_by_label('Show or hide balance'),1.6); expect(T('₹53,555.00')).to_be_visible()
    for i in range(12): pg.mouse.move(200,500); pg.mouse.wheel(0,18); pg.wait_for_timeout(40); snap(.05)
    snap(1.6)
    for i in range(12): pg.mouse.wheel(0,-18); pg.wait_for_timeout(40); snap(.05)
    snap(1)
    start('pay'); snap(.8); tap(B('Electricity'),.8); typ('Consumer number','123456789',.08); typ('Amount (₹)','99999',.12)
    expect(T('Not enough balance')).to_be_visible(); expect(B('Continue')).to_be_disabled(); snap(2)
    for _ in range(5): pg.keyboard.press('Backspace'); snap(.07)
    typ('Amount (₹)','1250',.14); snap(.5); tap(B('Continue'),1.6); tap(B('Confirm and pay'),2); expect(T('Payment successful')).to_be_visible()
    tap(B('Done'),1); expect(T('₹53,555.00')).to_have_count(0); tap(pg.get_by_label('Show or hide balance'),2.5); expect(T('₹52,305.00')).to_be_visible(); expect(T('- ₹1,250.00')).to_be_visible()
    start('history'); snap(.8); tap(pg.get_by_role('tab',name='History'),3); expect(T('Electricity')).to_be_visible()
    start('logout'); snap(.6); tap(pg.get_by_role('tab',name='Profile'),1.4); tap(B('Log out'),1.4); tap(B('Yes, log out'),3); expect(T('Welcome back')).to_be_visible()
    # after logout: wallet is reset, then lock after 3 wrong tries
    start('x'); snap(1); typ('Mobile number','9876543210'); typ('PIN','1234'); tap(B('Log in')); expect(T('All services')).to_be_visible(); tap(pg.get_by_label('Show or hide balance')); expect(T('₹53,555.00')).to_be_visible()
    tap(pg.get_by_role('tab',name='Profile')); tap(B('Log out')); tap(B('Yes, log out'))
    typ('Mobile number','9876543210')
    for i in range(3): typ('PIN','1111'); tap(B('Log in')); pg.wait_for_timeout(900)
    expect(T('Locked. Restart the app')).to_be_visible(); typ('PIN','1234'); expect(B('Log in')).to_be_disabled()
    print('ALL CHECKS PASSED; errors:',errs); clips.pop('x'); json.dump(clips,open('clips.json','w')); b.close()
for k,v in clips.items(): print(k,len(v),round(sum(x[1] for x in v),1),v[0][0],v[-1][0])
