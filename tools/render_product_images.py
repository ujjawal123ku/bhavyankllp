import math, random, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

L = np.array([-0.45, -0.55, 0.70]); L /= np.linalg.norm(L)
SS = 2  # supersampling for sprites

def sprite(path, radii, base, kind="plain", rough=0.06, spec=0.35, stripes=0, rings=0, stem=0.0, stemcol=(92, 84, 40)):
    """Smooth lit capsule/sphere grain: closest-point distance to the centre line gives cylinder shading."""
    pad = int(max(radii) + 4)
    xs = [p[0] for p in path]; ys = [p[1] for p in path]
    x0, y0 = min(xs) - pad, min(ys) - pad
    W = int(max(xs) - x0 + pad) * SS + 2; H = int(max(ys) - y0 + pad) * SS + 2
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    best = np.full((H, W), 9.0, np.float32); NX = np.zeros((H, W), np.float32); NY = np.zeros((H, W), np.float32)
    U = np.zeros((H, W), np.float32); T = np.zeros((H, W), np.float32)
    P = [((px - x0) * SS, (py - y0) * SS) for px, py in path]; R = [r * SS for r in radii]
    n = len(P); segs = max(1, n - 1)
    for i in range(segs):
        (ax, ay), (bx, by) = P[i], P[min(i + 1, n - 1)]
        ra, rb = R[i], R[min(i + 1, n - 1)]
        vx, vy = bx - ax, by - ay; ll = vx * vx + vy * vy
        t = np.clip(((xx - ax) * vx + (yy - ay) * vy) / ll, 0, 1) if ll > 0 else np.zeros_like(xx)
        cx, cy = ax + t * vx, ay + t * vy
        dx, dy = xx - cx, yy - cy
        r = ra + (rb - ra) * t
        ratio = np.hypot(dx, dy) / r
        m = ratio < best
        best = np.where(m, ratio, best)
        NX = np.where(m, dx / r, NX); NY = np.where(m, dy / r, NY)
        tl = math.sqrt(ll) or 1
        U = np.where(m, (-dx * vy + dy * vx) / (r * tl), U)
        T = np.where(m, (i + t) / segs, T)
    inside = best < 1
    nz = np.sqrt(np.clip(1 - best ** 2, 0, 1))
    dif = np.clip(NX * L[0] + NY * L[1] + nz * L[2], 0, 1)
    refl = np.clip(2 * dif * nz - L[2], 0, 1)
    shade = 0.40 + 0.80 * dif
    if stripes: shade = shade * (1 - 0.24 * (0.5 + 0.5 * np.cos(stripes * math.pi * U)))
    if rings: shade = shade * (1 - 0.20 * (0.5 + 0.5 * np.sin(T * rings)))
    col = np.array(base, np.float32)[None, None, :] * shade[..., None]
    if stem:
        w = np.clip((stem - T) / 0.04, 0, 1)[..., None]
        col = col * (1 - w) + np.array(stemcol, np.float32)[None, None, :] * shade[..., None] * w
    col = col + 255 * spec * (refl ** 12)[..., None]
    rng = np.random.default_rng(1)
    col = np.clip(col * (1 + rough * (rng.random((H, W, 1)) - 0.5) * 2), 0, 255)
    edge = np.clip((1 - best) * 9, 0, 1)  # soft edge
    img = Image.fromarray(np.dstack([col, np.where(inside, edge, 0) * 255]).astype(np.uint8), "RGBA")
    return img.resize((W // SS, H // SS), Image.LANCZOS)

def line(length, r0, r1, curve=0.0, steps=9, mid=1.0):
    pts, rad = [], []
    for i in range(steps):
        t = i / (steps - 1)
        pts.append((t * length, curve * math.sin(t * math.pi) * length))
        rad.append(max(1.2, (r0 + (r1 - r0) * t) * (0.55 + 0.45 * math.sin(t * math.pi) ** 0.6) * mid))
    return pts, rad

CFG = {
 "chilli": dict(n=150, scale=1.0, variants=lambda: [sprite(*line(120, 17, 5, c, 14, 1.0), (172 + v, 30, 22), spec=0.5, rough=0.05, stem=0.09) for c, v in [(0.10, 0), (-0.12, 25), (0.18, 45), (0.05, -10), (-0.06, 15), (0.14, 30)]]),
 "cumin": dict(n=1500, scale=1.0, variants=lambda: [sprite(*line(46, 6.2, 5.2, 0.05 * s), (150 + j, 112 + j, 58 + j // 2), stripes=5, rough=0.1, spec=0.12) for s, j in [(1, 0), (-1, 14), (2, -12), (0, 6), (-2, 22), (1, -6)]]),
 "fennel": dict(n=1200, scale=1.0, variants=lambda: [sprite(*line(54, 7.6, 6.4, 0.06 * s), (150 + j, 158 + j, 84 + j // 2), stripes=6, rough=0.09, spec=0.15) for s, j in [(1, 0), (-1, 14), (2, -14), (0, 8), (-2, 20), (1, -6)]]),
 "turmeric": dict(n=120, scale=1.0, variants=lambda: [sprite(*line(150, 21, 17, c, 13, 1.0), (205 + j, 138 + j, 24), rings=34, rough=0.14, spec=0.1) for c, j in [(0.06, 0), (-0.08, -14), (0.12, 10), (-0.03, 18), (0.0, -6)]]),
 "fenugreek": dict(n=1700, scale=1.0, variants=lambda: [sprite(*line(13, 8.5, 8.5, 0, 4, 1.0), (205 + j, 152 + j, 48 + j // 2), rough=0.12, spec=0.2) for j in (0, 14, -14, 8, -6, 20)]),
 "black pepper": dict(n=1500, scale=1.0, variants=lambda: [sprite([(0, 0)], [10.5 + s], (52 + j, 44 + j, 38 + j), rough=0.3, spec=0.3) for s, j in [(0, 0), (1, 10), (-1, 18), (0.6, -4), (-0.5, 24)]]),
 "coriander": dict(n=1300, scale=1.0, variants=lambda: [sprite([(0, 0)], [11.5 + s], (190 + j, 152 + j, 88 + j // 2), stripes=8, rough=0.1, spec=0.15) for s, j in [(0, 0), (1, 12), (-1, -10), (0.6, 18), (-0.5, 6)]]),
 "mustard seed": dict(n=3800, scale=1.0, variants=lambda: [sprite([(0, 0)], [6.2 + s], (196 + j, 146 + j, 26 + j // 3), rough=0.1, spec=0.4) for s, j in [(0, 0), (0.5, 14), (-0.4, -12), (0.3, 22), (-0.2, 6)]]),
 "makhana": dict(n=700, scale=1.0, variants=lambda: [sprite([(0, 0)], [23 + s], (216 + j, 202 + j, 174 + j), rough=0.2, spec=0.1) for s, j in [(0, 0), (2, -8), (-2, -14), (1, 4), (-1, -4)]]),
 "peanuts": dict(n=300, scale=1.0, variants=lambda: [sprite([(i * 7.0, 0.8 * s * math.sin(i * 0.7)) for i in range(9)], [12.5, 16.5, 17.5, 16, 12, 16, 17.5, 16.5, 12.5], (204 + j, 156 + j, 100 + j), rough=0.28, spec=0.1, stripes=0) for s, j in [(1, 0), (-1, -12), (2, 10), (0, 16), (-2, -6)]]),
}
for k in ("peanuts",):
    pass

def rim_y(x, cy=470, ry=170):
    u = (x - 600) / 500.0
    return cy + ry * math.sqrt(max(0, 1 - u * u))

def scene(name, seed=3):
    random.seed(seed); np.random.seed(seed)
    W, H = 1200, 900
    # background: soft linen
    yy = np.linspace(0, 1, H)[:, None, None]
    bg = np.array([240, 234, 221])[None, None, :] * (1 - yy) + np.array([214, 205, 188])[None, None, :] * yy
    bg = np.repeat(bg, W, 1)
    bg += (np.random.rand(H, W, 1) - 0.5) * 7
    img = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8)).convert("RGBA")
    # soft shadow under bowl
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(sh)
    d.ellipse((120, 760, 1090, 880), fill=(40, 25, 10, 120))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(26)))
    d = ImageDraw.Draw(img)
    # bowl: back rim and dark inside
    d.ellipse((100, 300, 1100, 640), fill=(120, 78, 44, 255))
    d.ellipse((128, 318, 1072, 622), fill=(58, 36, 20, 255))
    # grains
    cfg = CFG[name]; sp = cfg["variants"]()
    shadows = []
    for s in sp:
        a = np.array(s.split()[-1], dtype=np.float32) / 255
        sm = Image.fromarray((a * 110).astype(np.uint8), "L").filter(ImageFilter.GaussianBlur(2.2))
        shadows.append(sm)
    pts = []
    for _ in range(cfg["n"]):
        u, v = 1.0, 1.0
        while u * u + v * v > 0.86: u, v = random.uniform(-1, 1), random.uniform(-1, 1)
        h = 120 * (1 - (u * u + v * v) / 0.86) ** 0.8
        pts.append((600 + 425 * u, 470 + 138 * v, h, v))
    pts.sort(key=lambda p: p[3] + 0.0005 * p[2])
    for x, y, h, v in pts:
        k = random.randrange(len(sp)); s, sm = sp[k], shadows[k]
        ang = random.uniform(0, 360); sc = random.uniform(0.9, 1.1) * (1 + 0.1 * v)
        if sc != 1:
            s2 = s.resize((max(2, int(s.width * sc)), max(2, int(s.height * sc))), Image.BICUBIC); sm2 = sm.resize(s2.size, Image.BICUBIC)
        else: s2, sm2 = s, sm
        s2 = s2.rotate(ang, expand=True, resample=Image.BICUBIC); sm2 = sm2.rotate(ang, expand=True, resample=Image.BICUBIC)
        bright = random.uniform(0.9, 1.08)
        if bright != 1:
            r_, g_, b_, a_ = s2.split()
            r_, g_, b_ = [c.point(lambda p, b=bright: min(255, int(p * b))) for c in (r_, g_, b_)]
            s2 = Image.merge("RGBA", (r_, g_, b_, a_))
        px, py = int(x - s2.width / 2), int(y - h - s2.height / 2)
        img.paste((10, 6, 2), (px + 5, py + 7), sm2)
        img.alpha_composite(s2, (px, py)) if (0 <= px and 0 <= py and px + s2.width <= W and py + s2.height <= H) else img.paste(s2, (px, py), s2)
    # front wall of the bowl
    X = np.arange(100, 1101)
    wall = Image.new("RGBA", (W, H), (0, 0, 0, 0)); arr = np.zeros((H, W, 4), np.uint8)
    for x in X:
        top = rim_y(x); u = (x - 600) / 500.0
        bot = top + 190 * (1 - u * u) ** 0.7
        y0, y1 = int(top), int(bot)
        t = np.linspace(0, 1, max(1, y1 - y0))
        edge = 1 - 0.45 * abs(u) ** 1.6
        base = np.array([150, 100, 58])
        for i, yv in enumerate(range(y0, y1)):
            g = (0.62 + 0.5 * (1 - t[i]) ** 0.6) * edge * (1 + 0.05 * math.sin(yv * 0.55 + x * 0.02))
            arr[yv, x, :3] = np.clip(base * g, 0, 255); arr[yv, x, 3] = 255
    wall = Image.fromarray(arr, "RGBA")
    img.alpha_composite(wall)
    # rim highlight
    rim = Image.new("RGBA", (W, H), (0, 0, 0, 0)); rd = ImageDraw.Draw(rim)
    rd.arc((100, 300, 1100, 640), 0, 180, fill=(214, 160, 100, 220), width=9)
    img.alpha_composite(rim.filter(ImageFilter.GaussianBlur(1.4)))
    # photographic finish: vignette + grain + slight softness
    a = np.array(img.convert("RGB"), np.float32)
    ys, xs = np.mgrid[0:H, 0:W]
    vig = 1 - 0.28 * (((xs - W / 2) / (W / 2)) ** 2 + ((ys - H / 2) / (H / 2)) ** 2) / 2
    a = a * vig[..., None] + (np.random.rand(H, W, 1) - 0.5) * 8
    out = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.5))
    return out

if __name__ == "__main__":
    names = sys.argv[1:] or list(CFG)
    for n in names:
        im = scene(n); im.save("static/img/products/%s.jpg" % n.replace(" ", "-"), quality=84, optimize=True)
        print("rendered", n)
