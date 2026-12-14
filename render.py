import sys, re, math, random, subprocess, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from content import VIDEOS

W, H, FPS = 1080, 1920, 30
HOOK, TRICK, END = 3.0, 9.5, 2.8
DUR = HOOK + 3 * TRICK + END
FD = "/usr/share/fonts/opentype/inter/"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
MONOB = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
SYM = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
_fc = {}
def F(name, size):
    k = (name, size)
    if k not in _fc:
        path = name if name.startswith("/") else FD + name
        _fc[k] = ImageFont.truetype(path, size)
    return _fc[k]

BG = (11, 13, 23); CARD = (22, 27, 41); CARDH = (30, 36, 54)
WHITE = (245, 247, 250); GRAY = (139, 148, 168); CYAN = (34, 211, 238)
PURPLE = (168, 85, 247); YELLOW = (250, 204, 21); RED = (248, 113, 113); GREEN = (74, 222, 128)
SYN = dict(kw=(198, 120, 221), str=(152, 195, 121), num=(209, 154, 102), com=(110, 118, 138),
           typ=(229, 192, 123), fn=(97, 175, 239), txt=(220, 223, 228))
KW = set("int long char boolean void final var new return if else for while switch case default class record private public static true false null break".split())
TOK = re.compile(r'(//.*$)|("(?:[^"\\]|\\.)*"?)|(\'(?:[^\'\\]|\\.)*\'?)|(\b\d[\d_]*L?\b)|([A-Za-z_]\w*)|(\s+)|(.)')

def tokens(line):
    out = []
    for m in TOK.finditer(line):
        s = m.group(0)
        if m.group(1): c = SYN["com"]
        elif m.group(2) or m.group(3): c = SYN["str"]
        elif m.group(4): c = SYN["num"]
        elif m.group(5):
            if s in KW: c = SYN["kw"]
            elif s[0].isupper(): c = SYN["typ"]
            elif line[m.end():m.end()+1] == "(": c = SYN["fn"]
            else: c = SYN["txt"]
        else: c = SYN["txt"]
        out.append((s, c))
    return out

def make_bg():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    img = np.zeros((H, W, 3), np.float32) + np.array(BG, np.float32)
    for cx, cy, r, col, a in [(150, 250, 700, PURPLE, .22), (950, 1650, 800, CYAN, .12)]:
        d = np.clip(1 - np.hypot(x - cx, y - cy) / r, 0, 1) ** 2 * a
        img += d[..., None] * (np.array(col, np.float32) - img)
    # subtle grid
    g = ((x % 60 < 1.5) | (y % 60 < 1.5)).astype(np.float32) * 6
    img += g[..., None]
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
BGIMG = make_bg()

def ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3
def pop(t):  # overshoot scale 0..1
    t = max(0, min(1, t)); return 1 + 2.7 * (t - 1) ** 3 + 1.7 * (t - 1) ** 2

def ctext(d, y, s, font, fill, cx=W // 2):
    w = d.textlength(s, font=font); d.text((cx - w / 2, y), s, font=font, fill=fill)

def wrap(d, s, font, maxw):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

def paste_scaled(base, layer, cx, cy, s):
    if s <= 0.02: return
    lw, lh = layer.size
    nw, nh = max(1, int(lw * s)), max(1, int(lh * s))
    l2 = layer.resize((nw, nh), Image.BILINEAR) if s != 1 else layer
    base.alpha_composite(l2, (int(cx - nw / 2), int(cy - nh / 2)))

def chip(text, font, fg, bg, pad=(28, 14)):
    tmp = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    b = tmp.textbbox((0, 0), text, font=font)
    w, h = b[2] - b[0] + 2 * pad[0], b[3] - b[1] + 2 * pad[1]
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius=h // 2, fill=bg)
    d.text((pad[0] - b[0], pad[1] - b[1]), text, font=font, fill=fg)
    return im

LH = 50  # code line height
def code_lines(t, which, d):
    s = t[which]
    if t["kind"] == "java": return s.split("\n")
    return wrap(d, s, F("Inter-Medium.otf", 42), 860)

def card_h(n): return 76 + n * LH + 34

def draw_card(im, d, t, which, y, nchars, label, col, done, flash):
    lines = code_lines(t, which, d)
    h = card_h(len(lines))
    d.rounded_rectangle((50, y, W - 50, y + h), radius=28, fill=CARD, outline=col if done else (48, 56, 78), width=4)
    d.rounded_rectangle((50, y, W - 50, y + 64), radius=28, fill=CARDH)
    d.rectangle((54, y + 36, W - 54, y + 64), fill=CARDH)
    for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        d.ellipse((84 + i * 34, y + 22, 104 + i * 34, y + 42), fill=c)
    lab = F("Inter-ExtraBold.otf", 30)
    tag = ("YOU  >  CLAUDE" if t["kind"] == "prompt" else ("Main.java"))
    d.text((200, y + 15), tag, font=F("Inter-SemiBold.otf", 28), fill=GRAY)
    lw = d.textlength(label, font=lab)
    d.rounded_rectangle((W - 90 - lw - 40, y + 12, W - 70, y + 52), radius=20, fill=col)
    d.text((W - 90 - lw - 20, y + 15), label, font=lab, fill=(15, 15, 20))
    # text
    left = nchars; yy = y + 84; x0 = 86
    font = F(MONO, 38) if t["kind"] == "java" else F("Inter-Medium.otf", 42)
    cur_pos = None
    for li, line in enumerate(lines):
        if left <= 0 and li > 0: break
        show = line[:max(0, left)]; left -= len(line) + 1
        x = x0
        if t["kind"] == "java":
            for s, c in tokens(show):
                d.text((x, yy), s, font=font, fill=c); x += d.textlength(s, font=font)
        else:
            d.text((x, yy - 2), show, font=font, fill=WHITE if which == "after" else (200, 205, 215)); x += d.textlength(show, font=font)
        cur_pos = (x, yy)
        yy += LH
    if not done and cur_pos and flash:
        d.rectangle((cur_pos[0] + 3, cur_pos[1] + 2, cur_pos[0] + 7, cur_pos[1] + 44), fill=CYAN)
    if done:
        sym = F(SYM, 46)
        mark = "✔" if col == GREEN else "✘"
        d.text((W - 110, y + h - 70), mark, font=sym, fill=col)
    return h

def caption(im, d, y, text, col, a):
    if a <= 0: return
    font = F("Inter-ExtraBold.otf", 52)
    lines = wrap(d, text, font, 900)
    layer = Image.new("RGBA", (W, 80 * len(lines) + 40), (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
    for i, l in enumerate(lines):
        w = ld.textlength(l, font=font)
        ld.rounded_rectangle((W / 2 - w / 2 - 26, i * 80, W / 2 + w / 2 + 26, i * 80 + 72), radius=16, fill=(0, 0, 0, 170))
        ld.text((W / 2 - w / 2, i * 80 + 4), l, font=font, fill=col)
    if a < 1:
        al = layer.split()[3].point(lambda v: int(v * a)); layer.putalpha(al)
    im.alpha_composite(layer, (0, int(y + (1 - a) * 30)))

def frame(v, t):
    im = BGIMG.convert("RGBA"); d = ImageDraw.Draw(im)
    blink = int(t * 2.5) % 2 == 0
    ctext(d, 64, "</>  CodeInShorts", F("Inter-Bold.otf", 34), GRAY)
    if t < HOOK:
        u = t
        h1, h2 = v["hook"]
        f1 = F("Inter-Black.otf", 92)
        l1 = Image.new("RGBA", (W, 130), (0, 0, 0, 0)); ImageDraw.Draw(l1).text((W/2 - d.textlength(h1, font=f1)/2, 0), h1, font=f1, fill=WHITE)
        paste_scaled(im, l1, W/2, 640, pop(u / 0.35))
        f2 = F("Inter-Black.otf", 96 if d.textlength(h2, font=F("Inter-Black.otf", 96)) < 1000 else 80)
        l2 = Image.new("RGBA", (W, 140), (0, 0, 0, 0)); ImageDraw.Draw(l2).text((W/2 - d.textlength(h2, font=f2)/2, 0), h2, font=f2, fill=YELLOW)
        paste_scaled(im, l2, W/2, 780, pop((u - 0.25) / 0.35))
        if u > 0.7:
            ctext(d, 900, v["sub"], F("Inter-Bold.otf", 52), CYAN)
        for i in range(3):
            s = pop((u - 1.0 - i * 0.25) / 0.3)
            c = chip(f"#{i+1}", F("Inter-Black.otf", 64), (15, 15, 20), [PURPLE, CYAN, YELLOW][i], (40, 22))
            paste_scaled(im, c, W/2 + (i - 1) * 230, 1130, s)
        if u > 2.0 and blink:
            ctext(d, 1260, "#3 is the best one", F("Inter-ExtraBold.otf", 48), WHITE)
    elif t < HOOK + 3 * TRICK:
        k = int((t - HOOK) // TRICK); u = (t - HOOK) - k * TRICK
        tr = v["tricks"][k]
        # title
        tf = F("Inter-ExtraBold.otf", 50)
        ctext(d, 130, v["short"], tf, WHITE)
        # header
        hc = chip(f"#{k+1}", F("Inter-Black.otf", 58), (15, 15, 20), [PURPLE, CYAN, YELLOW][k], (30, 12))
        s = pop(u / 0.3)
        nf = F("Inter-ExtraBold.otf", 54 if d.textlength(tr["name"], font=F("Inter-ExtraBold.otf", 54)) < 760 else 44)
        tw = hc.size[0] + 24 + d.textlength(tr["name"], font=nf); x0 = W/2 - tw/2
        paste_scaled(im, hc, x0 + hc.size[0]/2, 262, s)
        if u > 0.15:
            a = ease((u - 0.15) / 0.3)
            d.text((x0 + hc.size[0] + 24, 230 + (1 - a) * 20), tr["name"], font=nf, fill=WHITE)
        # step dots
        for i in range(3):
            c = [PURPLE, CYAN, YELLOW][i] if i <= k else (60, 66, 88)
            d.rounded_rectangle((W/2 - 105 + i * 75, 330, W/2 - 45 + i * 75, 340), radius=5, fill=c)
        bl = sum(len(x) + 1 for x in code_lines(tr, "before", d))
        al = sum(len(x) + 1 for x in code_lines(tr, "after", d))
        bt0, bt1 = 0.4, 0.4 + min(2.6, max(1.2, bl / 45))
        at0 = 4.0; at1 = at0 + min(3.0, max(1.3, al / 40))
        nb = int(bl * ease((u - bt0) / (bt1 - bt0)) if u < bt1 else bl) if u > bt0 else 0
        nb = int(bl * min(1, max(0, (u - bt0) / (bt1 - bt0))))
        y = 400
        bh = draw_card(im, d, tr, "before", y, nb, "BEFORE", RED, u > bt1 + 0.2, blink)
        if u > at0 - 0.3:
            na = int(al * min(1, max(0, (u - at0) / (at1 - at0))))
            ya = y + bh + 40
            ah = card_h(len(code_lines(tr, "after", d)))
            ae = ease((u - at0 + 0.3) / 0.3)
            # slide-in
            layer = Image.new("RGBA", (W, ah + 10), (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
            draw_card(layer, ld, tr, "after", 0, na, "AFTER", GREEN, u > at1 + 0.2, blink)
            if ae < 1:
                layer.putalpha(layer.split()[3].point(lambda q: int(q * ae)))
            im.alpha_composite(layer, (0, int(ya + (1 - ae) * 60)))
            capy = max(ya + ah + 50, 1240)
        else:
            capy = max(y + bh + 60, 1240)
        if u < at0 - 0.3:
            caption(im, d, capy, tr["bcap"], RED if u > bt1 else WHITE, ease((u - 0.8) / 0.3))
        else:
            caption(im, d, capy, tr["acap"], GREEN, ease((u - at1 + 0.2) / 0.3))
    else:
        u = t - HOOK - 3 * TRICK
        f1 = F("Inter-Black.otf", 76)
        l1 = Image.new("RGBA", (W, 220), (0, 0, 0, 0)); ld = ImageDraw.Draw(l1)
        for i, s_ in enumerate(["Which one did you", "NOT know?"]):
            ld.text((W/2 - ld.textlength(s_, font=f1)/2, i * 100), s_, font=f1, fill=[WHITE, YELLOW][i])
        paste_scaled(im, l1, W/2, 620, pop(u / 0.35))
        for i in range(3):
            c = chip(f"{i+1}", F("Inter-Black.otf", 80), (15, 15, 20), [PURPLE, CYAN, YELLOW][i], (52, 22))
            paste_scaled(im, c, W/2 + (i - 1) * 230, 900, pop((u - 0.3 - i * 0.15) / 0.3))
        if u > 0.9:
            ctext(d, 1040, "Comment 1, 2 or 3", F("Inter-ExtraBold.otf", 56), WHITE)
        if u > 1.3:
            c = chip("Follow for a new trick daily", F("Inter-ExtraBold.otf", 46), (15, 15, 20), CYAN, (40, 20))
            paste_scaled(im, c, W/2, 1220, pop((u - 1.3) / 0.3))
    # progress bar
    d.rectangle((0, 0, int(W * t / DUR), 10), fill=CYAN)
    return im.convert("RGB")

# ---------------- audio ----------------
SR = 44100
def audio(v, path):
    n = int(DUR * SR); out = np.zeros(n, np.float32); rng = np.random.default_rng(7)
    tt = np.arange(n) / SR
    bpm = 96; beat = 60 / bpm
    def add(sig, at, g=1.0):
        i = int(at * SR); j = min(n, i + len(sig))
        if i < n: out[i:j] += sig[:j - i] * g
    kick_t = np.arange(int(0.25 * SR)) / SR
    kick = np.sin(2 * np.pi * (50 + 90 * np.exp(-kick_t * 30)) * kick_t) * np.exp(-kick_t * 12)
    hat = rng.standard_normal(int(0.05 * SR)).astype(np.float32); hat = np.diff(hat, prepend=0) * np.exp(-np.arange(len(hat)) / SR * 80)
    b = 0; i = 0
    while b < DUR - END + 1.5:
        if i % 4 in (0, 2): add(kick, b, 0.55)
        add(hat, b + beat / 2, 0.08)
        b += beat; i += 1
    # pad chords (Am F C G)
    chords = [[220, 261.6, 329.6], [174.6, 220, 261.6], [130.8, 164.8, 196], [196, 246.9, 293.7]]
    bar = beat * 4
    pad = np.zeros(n, np.float32)
    for ci in range(int(DUR / bar) + 1):
        s, e = int(ci * bar * SR), min(n, int((ci + 1) * bar * SR))
        if s >= n: break
        seg = tt[s:e]
        env = np.minimum(1, np.minimum((seg - ci * bar) * 4, ((ci + 1) * bar - seg) * 4))
        for f in chords[ci % 4]:
            pad[s:e] += (np.sin(2 * np.pi * f * seg) + 0.3 * np.sin(2 * np.pi * 2 * f * seg)) * env * 0.05
    out += pad
    # typing clicks
    click = (rng.standard_normal(int(0.012 * SR)) * np.exp(-np.arange(int(0.012 * SR)) / SR * 500)).astype(np.float32)
    d = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    whoosh_n = int(0.4 * SR); wn = rng.standard_normal(whoosh_n).astype(np.float32)
    wenv = np.sin(np.linspace(0, np.pi, whoosh_n)) ** 2
    whoosh = np.convolve(wn, np.ones(30) / 30, "same") * wenv
    def ding(f):
        x = np.arange(int(0.6 * SR)) / SR
        return (np.sin(2 * np.pi * f * x) + 0.5 * np.sin(2 * np.pi * f * 1.5 * x)) * np.exp(-x * 6)
    add(whoosh, 0, 0.5); add(ding(880), 1.0, 0.15); add(ding(988), 1.25, 0.15); add(ding(1175), 1.5, 0.15)
    for k, tr in enumerate(v["tricks"]):
        t0 = HOOK + k * TRICK
        add(whoosh, t0 - 0.15, 0.5)
        for which, s0, rate, dur in [("before", 0.4, 45, 2.6), ("after", 4.0, 40, 3.0)]:
            L = sum(len(x) + 1 for x in code_lines(tr, which, d))
            span = min(dur, max(1.2 if which == "before" else 1.3, L / rate))
            for c in range(0, L, 2):
                add(click, t0 + s0 + span * c / L + rng.uniform(0, .01), rng.uniform(.12, .22))
            if which == "after": add(ding(1319), t0 + s0 + span + 0.2, 0.18)
            else: add(ding(330), t0 + s0 + span + 0.2, 0.12)
    add(whoosh, DUR - END - 0.15, 0.5)
    fade = np.ones(n, np.float32); fl = int(0.6 * SR); fade[-fl:] = np.linspace(1, 0, fl)
    out *= fade
    out /= max(1e-6, np.abs(out).max()) / 0.85
    pcm = (out * 32767).astype(np.int16)
    import wave
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())

def render(v, outdir="out"):
    os.makedirs(outdir, exist_ok=True)
    wav = f"{outdir}/{v['id']}.wav"; audio(v, wav)
    tmp = f"{outdir}/{v['id']}.tmp.mp4"; final = f"{outdir}/{v['id']}.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-b:v", "620k", "-maxrate", "800k", "-bufsize", "1600k",
                          "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "96k", "-shortest", "-movflags", "+faststart", tmp], stdin=subprocess.PIPE)
    for f in range(int(DUR * FPS)):
        p.stdin.write(frame(v, f / FPS).tobytes())
    p.stdin.close()
    if p.wait() == 0: os.replace(tmp, final)
    os.remove(wav)
    return final

if __name__ == "__main__":
    if sys.argv[1] == "still":
        v = VIDEOS[int(sys.argv[2])]
        for ts in sys.argv[3:]:
            frame(v, float(ts)).save(f"still_{v['id']}_{ts}.jpg", quality=90)
    else:
        for i in map(int, sys.argv[2:]):
            print(render(VIDEOS[i]), flush=True)
