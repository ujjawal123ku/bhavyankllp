"""Drawn product pictures (a heap in a wooden bowl) used until a photo is uploaded in the admin."""
from html import escape

ART = {
    "rice": ("e", 11, 3.6, ("#F6F0DC", "#EDE3C4", "#FFFBEA")),
    "basmati rice": ("e", 12, 3.4, ("#F6F0DC", "#EDE3C4", "#FFFBEA")),
    "non-basmati rice": ("e", 10, 3.8, ("#ECE4CE", "#DFD4B8", "#F5EFE0")),
    "millet": ("c", 4.2, 4.2, ("#E3C46B", "#D1A94A", "#EFD58A")),
    "sorghum": ("c", 6.5, 6.5, ("#EAE4D2", "#D8CEB8", "#FAF6EB")),
    "barley": ("e", 11, 4.5, ("#D2B77B", "#BFA060", "#E3CA92")),
    "quinoa": ("c", 3.8, 3.8, ("#E4DECD", "#D2C9B2", "#FAF5E6")),
    "chilli": ("e", 16, 4.6, ("#C8321E", "#A82614", "#E2492C")),
    "cumin": ("e", 8, 2.4, ("#8F6B34", "#7A5A2A", "#A98046")),
    "fennel": ("e", 9, 2.8, ("#9AAA55", "#7F9042", "#B3C26C")),
    "turmeric": ("r", 15, 6, ("#E0A21B", "#C98A0E", "#F0B93A")),
    "fenugreek": ("r", 6, 5, ("#C9962E", "#A9792A", "#DDAF4A")),
    "black pepper": ("c", 5, 5, ("#3A332E", "#2A2420", "#4B423B")),
    "coriander": ("c", 5.4, 5.4, ("#B59A55", "#9C8240", "#C9B070")),
    "mustard seed": ("c", 3.6, 3.6, ("#D4A817", "#B88F10", "#E6BE33")),
    "makhana": ("c", 11, 11, ("#F4EFE3", "#E4DCC8", "#FFFFFF")),
    "peanuts": ("p", 7, 7, ("#C79A66", "#B58450", "#D8AE7C")),
    "pulses": ("c", 7, 7, ("#C66838", "#A85024", "#DC824A")),
    "maize": ("r", 8, 7, ("#F2BA22", "#D99E10", "#FFD042")),
    "jute bag": ("r", 12, 12, ("#B38D56", "#99733E", "#CA9F64")),
    "pp bag": ("r", 12, 12, ("#E8ECED", "#CED5D7", "#F5F8F9")),
}


def _num(v):
    return ("%g" % v)


def product_svg(name):
    a = ART.get((name or "").lower().strip())
    if a is None:
        letter = escape((name or "?")[:1].upper())
        return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 300"><rect width="400" height="300" fill="#C9A15A"/>'
                '<text x="200" y="195" font-size="130" font-weight="800" text-anchor="middle" fill="#fff" '
                'font-family="Arial,sans-serif">%s</text></svg>' % letter)
    shape, w, h, cols = a
    seed = [7]

    def r():
        seed[0] = (seed[0] * 9301 + 49297) % 233280
        return seed[0] / 233280

    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 300"><rect width="400" height="300" fill="#EAF1E3"/>'
           '<ellipse cx="200" cy="268" rx="175" ry="22" fill="#0001"/><ellipse cx="200" cy="172" rx="162" ry="30" fill="#6E4524"/>']
    pts = []
    for _ in range(300):
        x = 60 + r() * 280
        top = 105 * (1 - ((x - 200) / 150) ** 2)
        pts.append((x, 178 - r() * top))
    pts.sort(key=lambda d: d[1])
    for x, y in pts:
        col = cols[int(r() * 3)]
        ang = int(r() * 180)
        xs, ys = "%.1f" % x, "%.1f" % y
        g = 'transform="rotate(%d %s %s)" fill="%s" stroke="#0003" stroke-width=".6"' % (ang, xs, ys, col)
        if shape == "e":
            out.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" %s/>' % (xs, ys, _num(w), _num(h), g))
        elif shape == "r":
            out.append('<rect x="%s" y="%s" width="%s" height="%s" rx="%s" %s/>' % (
                _num(float(xs) - w / 2), _num(float(ys) - h / 2), _num(w), _num(h), _num(h / 2), g))
        elif shape == "p":
            out.append('<g %s><circle cx="%s" cy="%s" r="%s"/><circle cx="%s" cy="%s" r="%s"/></g>' % (
                g, _num(float(xs) - 4), ys, _num(w * .7), _num(float(xs) + 4), ys, _num(w * .75)))
        else:
            out.append('<circle cx="%s" cy="%s" r="%s" %s/>' % (xs, ys, _num(w), g))
    out.append('<path d="M36 174Q200 238 364 174Q346 288 200 292Q54 288 36 174Z" fill="#8B5E34"/>'
               '<path d="M36 174Q200 238 364 174" fill="none" stroke="#B07C48" stroke-width="5"/></svg>')
    return "".join(out)
