"""Festive offer graphics + 8 s vertical Short for the two NovaProHome holiday offers.
Usage: python3 make_holiday_promo.py OUTDIR"""
import os, random, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
F = '/usr/share/fonts/opentype/inter/'
fb = lambda s: ImageFont.truetype(F + 'Inter-Black.otf', s)
fs = lambda s: ImageFont.truetype(F + 'Inter-SemiBold.otf', s)
logo = Image.open(HERE + 'logo.png').convert('RGBA')
THEMES = {
 'home-for-the-holidays': dict(top=(14, 64, 44), bot=(120, 18, 30), accent=(255, 214, 102), lights=True,
    kicker='HOME FOR THE HOLIDAYS', big='10% OFF', sub='installation labor', line1='Get your cameras up before you travel',
    line2='Now through Dec 24', fine='Installation labor only. Not valid on equipment.'),
 'got-a-ring-for-christmas': dict(top=(10, 40, 80), bot=(120, 190, 230), accent=(255, 255, 255), lights=False,
    kicker='GOT A RING FOR CHRISTMAS?', big='10% OFF', sub='installing your new devices', line1="We'll install it and set up the app",
    line2='Dec 26 to Jan 10', fine='Installation labor only. Not valid on equipment.'),
}
def grad(W, H, a, b):
    t = np.linspace(0, 1, H)[:, None, None]
    return Image.fromarray((np.array(a) * (1 - t) + np.array(b) * t).repeat(W, 1).astype(np.uint8))
def snow(im, seed, n, drift=0.0):
    r = random.Random(seed); d = ImageDraw.Draw(im, 'RGBA'); W, H = im.size
    for _ in range(n):
        x = r.random() * W; y = (r.random() * H + drift * (0.5 + r.random()) * H) % H; s = r.choice([3, 4, 5, 7, 9])
        d.ellipse((x, y, x + s, y + s), fill=(255, 255, 255, r.randint(120, 230)))
def lights(im, t=0.0):
    W = im.width; d = ImageDraw.Draw(im, 'RGBA'); cols = [(255, 70, 70), (255, 214, 102), (90, 220, 120), (90, 170, 255)]
    pts = [(x, 30 + 28 * np.sin(x / W * np.pi * 3)) for x in range(-20, W + 40, 6)]
    d.line(pts, fill=(30, 30, 30, 255), width=4)
    for i, x in enumerate(range(20, W, 70)):
        y = 34 + 28 * np.sin(x / W * np.pi * 3); c = cols[i % 4]
        on = 0.55 + 0.45 * np.sin(t * 6 + i * 1.7)
        glow = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(glow).ellipse((x - 26, y - 6, x + 26, y + 46), fill=c + (int(110 * on),))
        im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(10)))
        d.ellipse((x - 9, y + 6, x + 9, y + 30), fill=c + (255,))
def card(th, W, H, t=0.0, phone=True):
    im = grad(W, H, th['top'], th['bot']).convert('RGBA')
    snow(im, 7, int(W * H / 9000), drift=t * 0.06)
    if th['lights']: lights(im, t)
    d = ImageDraw.Draw(im); cx = W / 2
    def c(y, s, f, fill): d.text((cx - d.textlength(s, font=f) / 2, y), s, font=f, fill=fill)
    l = logo.copy(); l.thumbnail((int(W * 0.42), 999)); pad = Image.new('RGBA', (l.width + 40, l.height + 24), (255, 255, 255, 255))
    pad.alpha_composite(l, (20, 12)); y = int(H * (0.20 if H / W > 1.5 else 0.10)); im.alpha_composite(pad, (int(cx - pad.width / 2), y)); y += pad.height + int(H * 0.05)
    k = th['kicker']; ks = 66 if W > 1000 else 54
    while d.textlength(k, font=fb(ks)) > W * 0.9: ks -= 2
    c(y, k, fb(ks), th['accent']); y += int(ks * 1.6)
    c(y, th['big'], fb(int(W * 0.2)), (255, 255, 255)); y += int(W * 0.24)
    c(y, th['sub'], fs(int(W * 0.055)), (255, 255, 255)); y += int(W * 0.11)
    c(y, th['line1'], fs(int(W * 0.042)), (235, 240, 245)); y += int(W * 0.08)
    bw = d.textlength(th['line2'], font=fb(int(W * 0.05))) + 60
    d.rounded_rectangle((cx - bw / 2, y, cx + bw / 2, y + int(W * 0.085)), 30, fill=th['accent'])
    c(y + int(W * 0.012), th['line2'], fb(int(W * 0.05)), th['top']); y += int(W * 0.14)
    c(y, 'novaprohome.com' + ('  ·  (571) 241-9569' if phone else ''), fs(int(W * 0.04)), (255, 255, 255)); y += int(W * 0.07)
    c(y, th['fine'], fs(int(W * 0.028)), (230, 235, 240))
    return im.convert('RGB')
for slug, th in THEMES.items():
    card(th, 1080, 1350).save(f'{OUT}/{slug}.jpg', quality=92)
    W, H, FPS, D = 1080, 1920, 30, 8
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
        '-f', 'lavfi', '-t', str(D), '-i', 'anullsrc=r=48000:cl=stereo', '-shortest', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20',
        '-c:a', 'aac', '-movflags', '+faststart', f'{OUT}/{slug}_short.mp4'], stdin=subprocess.PIPE)
    for k in range(FPS * D): ff.stdin.write(np.asarray(card(th, W, H, k / FPS, phone=False)).tobytes())
    ff.stdin.close(); ff.wait()
    print(slug)
