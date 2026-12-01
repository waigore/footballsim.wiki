import json, sys
from PIL import Image, ImageDraw, ImageFont

SCALE = 9.0
PAD = 40
L, W = 105.0, 68.0

def img_size():
    return (int(L*SCALE)+PAD*2, int(W*SCALE)+PAD*2)

def tx(x): return PAD + x*SCALE
def ty(y): return PAD + y*SCALE

def font(sz):
    try:
        return ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", sz)
    except Exception:
        return ImageFont.load_default()

def _box(x0,x1,y0,y1):
    return [min(x0,x1),min(y0,y1),max(x0,x1),max(y0,y1)]

def draw_pitch(d):
    d.rectangle([tx(0),ty(0),tx(L),ty(W)], outline=(40,40,40), width=2)
    d.line([tx(L/2),ty(0),tx(L/2),ty(W)], fill=(120,120,120), width=2)
    d.ellipse([tx(L/2-9.15),ty(W/2-9.15),tx(L/2+9.15),ty(W/2+9.15)], outline=(120,120,120), width=2)
    for gx in (0.0, L):
        sign = 1 if gx==0 else -1
        d.rectangle(_box(tx(gx),tx(gx+sign*16.5),ty(W/2-20.16),ty(W/2+20.16)), outline=(120,120,120), width=2)
        d.rectangle(_box(tx(gx),tx(gx+sign*5.5),ty(W/2-9.16),ty(W/2+9.16)), outline=(120,120,120), width=2)
    d.rectangle(_box(tx(L),tx(L-0.3),ty(W/2-3.66),ty(W/2+3.66)), fill=(60,120,255))

def team_color(i):
    return (220,60,60) if i < 11 else (60,120,220)

def render(src, dst, title):
    data = json.load(open(src))
    frames = data["frames"]
    gf = int(data["goal"].get("goal_frame", -1))
    n = len(frames[0]["p"])//2
    im = Image.new("RGB", img_size(), (250,250,245))
    d = ImageDraw.Draw(im)
    draw_pitch(d)
    f = font(26)
    d.text((PAD, 6), title, fill=(20,20,20), font=f)
    # trails from frame 0 to goal frame
    for i in range(n):
        pts = []
        for fi in range(0, gf+1):
            p = frames[fi]["p"]
            pts.append((tx(p[i*2]), ty(p[i*2+1])))
        col = team_color(i)
        if len(pts) > 1:
            d.line(pts, fill=col, width=2)
        # start dot
        d.ellipse([pts[0][0]-3,pts[0][1]-3,pts[0][0]+3,pts[0][1]+3], fill=col)
        # goal-frame dot
        d.ellipse([pts[-1][0]-4,pts[-1][1]-4,pts[-1][0]+4,pts[-1][1]+4], fill=col, outline=(0,0,0))
    # ball at goal frame
    b = frames[gf]["b"]
    d.ellipse([tx(b[0])-5,ty(b[1])-5,tx(b[0])+5,ty(b[1])+5], fill=(255,210,0), outline=(0,0,0), width=2)
    d.text((PAD, ty(W)+PAD+2), "frames=%d goal_frame=%d seed=%d" % (len(frames), gf, data["seed"]), fill=(20,20,20), font=font(18))
    im.save(dst)
    print("rendered", dst)

render(sys.argv[1], sys.argv[2], sys.argv[3])
