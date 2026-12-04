import html
import math
import random

import numpy as np

W, H, T = 1000, 660, 30.0
FS, CW, RH = 7.2, 4.32, 7.6
BGC, BAR = "#050505", "#0b0b0b"
WH, GR, DG = "#f2f2f2", "#9a9a9a", "#3a3a3a"
YE, RD = "#ffd23f", "#ff3b3b"
MONO = "'JetBrains Mono','Fira Code','DejaVu Sans Mono',Menlo,'Lucida Console','Courier New',monospace"
PAL = {"a": "#ececec", "b": "#a4a4a4", "c": "#5f5f5f", "d": "#2c2c2c", "w": "#ededed", "y": YE, "z": "#a07c12"}
S1, S2, S3 = (0.0, 7.2), (7.2, 22.2), (22.2, T)
GLITCH = (7.04, 22.04, 29.76)
CX = W / 2
NB = " "
esc = html.escape


class Anim:
    def __init__(self):
        self.css, self.defs, self.n = [], [], 0

    def uid(self):
        self.n += 1
        return f"q{self.n:x}"

    def add(self, frames, timing="linear", origin=None, base="", dur=T):
        name = self.uid()
        keys = {}
        for t, p in sorted(frames, key=lambda f: f[0]):
            keys[f"{max(0.0, min(100.0, t / dur * 100)):.3f}%"] = p
        body = "".join(f"{k}{{{v}}}" for k, v in keys.items())
        o = f"transform-origin:{origin[0]:.1f}px {origin[1]:.1f}px;" if origin else ""
        self.css.append(f".{name}{{{base}{o}animation:{name} {dur}s {timing} infinite both}}@keyframes {name}{{{body}}}")
        return name

    def vis(self, spans, drop=False):
        off, on = ("display:none;visibility:hidden", "display:inline;visibility:visible") if drop else ("visibility:hidden", "visibility:visible")
        fr = [(0, off), (T, off)]
        for a, b in spans:
            if b > a:
                fr += [(a, on), (b, off)]
        return self.add(fr, "step-end", base="visibility:hidden;")

    def typer(self, x0, y, n, cw, a, dur, fill=BGC, h=14):
        x1 = x0 + n * cw + 2
        name = self.add([(0, "transform:scaleX(1)"),
                         (a, f"transform:scaleX(1);animation-timing-function:steps({max(n, 1)},end)"),
                         (a + dur, "transform:scaleX(0)"), (T, "transform:scaleX(0)")], origin=(x1, y))
        return f'<rect class="{name}" x="{x0 - 2:.1f}" y="{y - h + 4:.1f}" width="{x1 - x0 + 2:.1f}" height="{h}" fill="{fill}"/>'

    def strip(self, x, y, count, period=None, span=None, size=10, color=WH):
        lh = size * 1.3
        cid = self.uid()
        self.defs.append(f'<clipPath id="{cid}"><rect x="{x - 1:.1f}" y="{y - size:.1f}" width="{size * 0.62 + 2:.1f}" height="{lh:.1f}"/></clipPath>')
        tsp = "".join(f'<tspan x="{x:.1f}" y="{y + i * lh:.1f}">{i % 10}</tspan>' for i in range(count + 1))
        if span is None:
            name = self.uid()
            self.css.append(f".{name}{{animation:{name} {period}s steps({count},end) infinite}}"
                            f"@keyframes {name}{{to{{transform:translateY(-{count * lh:.1f}px)}}}}")
        else:
            a, b = span
            name = self.add([(0, "transform:translateY(0)"),
                             (a, f"transform:translateY(0);animation-timing-function:steps({count},end)"),
                             (b, f"transform:translateY(-{count * lh:.1f}px)"), (T, f"transform:translateY(-{count * lh:.1f}px)")])
        return f'<g clip-path="url(#{cid})"><g class="{name}"><text font-size="{size}" fill="{color}">{tsp}</text></g></g>'


def txt(x, y, s, size=None, fill=None, cls=None, extra="", cw=None):
    lead = len(s) - len(s.lstrip(" "))
    body = s.strip(" ")
    if not body:
        return ""
    cw = cw or (size or FS) * 0.6
    ls = cw - (size or FS) * 0.6
    attrs = (f' font-size="{size}"' if size else "") + (f' fill="{fill}"' if fill else "") + (f' class="{cls}"' if cls else "")
    attrs += f' letter-spacing="{ls:.2f}"' if abs(ls) > 0.01 else ""
    return f'<text x="{x + lead * cw:.1f}" y="{y:.1f}"{attrs}{extra}>{esc(body).replace(" ", NB)}</text>'


def art(x0, y0, chars, cls, cw=CW, rh=RH, dy=2.6):
    out = []
    for r, (row, crow) in enumerate(zip(chars, cls)):
        nz = [i for i, ch in enumerate(row) if ch != " "]
        if not nz:
            continue
        a, b = nz[0], nz[-1] + 1
        runs, cur, cc = [], [], None
        for i in range(a, b):
            ch = row[i]
            if ch == " ":
                cur.append(NB)
                continue
            c = crow[i]
            if cc is None:
                cc = c
            elif c != cc:
                runs.append((cc, "".join(cur)))
                cur, cc = [], c
            cur.append(esc(ch))
        runs.append((cc, "".join(cur)))
        inner = "".join(f'<tspan class="{c}">{t}</tspan>' if c else t for c, t in runs)
        out.append(f'<text x="{x0 + a * cw:.1f}" y="{y0 + (r + 0.5) * rh + dy:.1f}">{inner}</text>')
    return "".join(out)


def corners(x0, y0, x1, y1, k=9):
    return (f"M{x0:.1f} {y0 + k:.1f}V{y0:.1f}H{x0 + k:.1f}M{x1 - k:.1f} {y0:.1f}H{x1:.1f}V{y0 + k:.1f}"
            f"M{x0:.1f} {y1 - k:.1f}V{y1:.1f}H{x0 + k:.1f}M{x1 - k:.1f} {y1:.1f}H{x1:.1f}V{y1 - k:.1f}")


def tag(x0, y0, text, bg, fg="#000", size=8.5):
    cw = size * 0.64
    h = round(size * 1.45)
    return (f'<rect x="{x0:.1f}" y="{y0 - h - 1:.1f}" width="{len(text) * cw + 10:.1f}" height="{h}" fill="{bg}"/>'
            + txt(x0 + 5, y0 - 1 - h * 0.27, text, size, fg, extra=' font-weight="700"', cw=cw))


def spans_of(seq, t0, dt):
    out = {}
    for i, k in enumerate(seq):
        a, b = t0 + i * dt, t0 + (i + 1) * dt
        s = out.setdefault(k, [])
        if s and abs(s[-1][1] - a) < 1e-9:
            s[-1] = (s[-1][0], b)
        else:
            s.append((a, b))
    return out


def place(body, sx, sy, dx, dy, s):
    return f'<g transform="translate({dx - sx * s:.1f} {dy - sy * s:.1f}) scale({s})">{body}</g>'


LAND = [
    [(-168, 66), (-162, 70), (-150, 71), (-140, 70), (-128, 70), (-115, 68), (-100, 68), (-95, 72), (-82, 70), (-75, 64),
     (-65, 60), (-60, 55), (-56, 52), (-60, 47), (-66, 44), (-70, 42), (-74, 40), (-76, 35), (-80, 32), (-81, 27), (-80, 25),
     (-82, 26), (-84, 30), (-89, 30), (-94, 29), (-97, 27), (-97, 22), (-95, 19), (-91, 19), (-90, 21), (-87, 21), (-88, 16),
     (-84, 15), (-83, 10), (-79, 9), (-77, 8), (-80, 7), (-85, 10), (-88, 13), (-92, 14), (-96, 16), (-102, 18), (-106, 23),
     (-112, 29), (-117, 32), (-120, 34), (-124, 40), (-124, 46), (-125, 49), (-130, 54), (-135, 58), (-140, 60), (-150, 61),
     (-155, 58), (-160, 58), (-165, 55), (-162, 60), (-166, 62)],
    [(-125, 72), (-95, 74), (-75, 72), (-62, 67), (-62, 82), (-90, 82), (-120, 78)],
    [(-73, 78), (-60, 82), (-30, 83), (-20, 80), (-18, 75), (-22, 70), (-28, 68), (-40, 65), (-43, 60), (-50, 62), (-54, 67),
     (-58, 75), (-68, 77)],
    [(-78, 8), (-72, 12), (-63, 11), (-60, 8), (-52, 5), (-50, 1), (-44, -2), (-35, -5), (-35, -9), (-39, -14), (-40, -20),
     (-44, -23), (-48, -26), (-53, -33), (-57, -36), (-58, -39), (-63, -41), (-65, -45), (-68, -50), (-70, -53), (-72, -54),
     (-74, -50), (-75, -45), (-73, -40), (-72, -30), (-71, -20), (-75, -15), (-77, -11), (-81, -5), (-80, -1), (-78, 2)],
    [(-9, 37), (-9, 43), (-2, 43.5), (-1.5, 46), (-4.5, 48.5), (-1, 49.5), (2, 51), (4, 52), (5, 53.3), (8, 53.8), (8.5, 57),
     (10.5, 57.5), (10, 55), (12, 54.3), (14, 54), (19, 54.5), (21, 55.5), (21, 57), (24, 57.5), (24, 59.4), (30, 60),
     (28, 61), (22, 60.5), (21, 61.5), (25, 65), (22, 65.8), (17.5, 62.5), (19, 60), (18.5, 59.3), (16.5, 57), (14, 55.5),
     (12.8, 56.2), (11.5, 58), (10.5, 59.5), (8, 58), (5.5, 59), (5, 62), (8, 63.5), (13, 67), (16, 69), (20, 70), (25, 71),
     (28, 71), (32, 70), (40, 68), (44, 68.5), (53, 68.5), (60, 69), (68, 69), (73, 72), (80, 73), (87, 75), (95, 76),
     (104, 77.5), (112, 74), (120, 73), (130, 71.5), (140, 72.5), (150, 71), (160, 69.5), (170, 70), (180, 68.5), (180, 65),
     (178, 64), (173, 61), (165, 60), (163, 58), (162, 56), (157, 51), (156, 57), (152, 59), (143, 59.5), (138, 56), (140, 53),
     (141, 50), (140, 47), (136, 44), (133, 42.8), (130, 42.5), (129.4, 37), (127, 34.5), (126, 37), (124.5, 39.7), (122, 40.5),
     (119, 39.5), (118, 38.5), (120.5, 37.5), (122.5, 37), (120, 35), (121.5, 31.5), (122, 29), (119.5, 25.5), (116, 22.8),
     (113, 22), (110, 21), (108.5, 21.5), (106, 20), (106, 18), (108, 15), (109, 12), (107, 10.5), (105, 8.7), (104.5, 10.5),
     (103, 11), (100.5, 13.5), (99.5, 10), (100, 8), (101, 6.5), (103.5, 1.5), (101, 3), (99, 7.5), (98.5, 13), (97.5, 16.5),
     (94, 16), (92.5, 20.5), (91.5, 22.5), (89, 22), (86.5, 20), (84, 18), (80.3, 15.5), (80, 10.5), (77.5, 8), (76, 10),
     (74.5, 14.5), (73, 19), (72.5, 21.5), (70, 22.5), (68, 23.5), (66.5, 25.4), (61.5, 25.2), (57.5, 25.8), (56, 27),
     (50, 30), (48, 30), (49.5, 27), (51.5, 25.5), (54, 24), (56.3, 26.2), (56.5, 24.5), (58.5, 23.6), (59.8, 22.5),
     (58.5, 20.5), (57, 18.9), (55, 17.2), (52, 16), (48, 14), (45, 12.8), (43.3, 12.8), (42.7, 15.5), (40.5, 19.5), (39, 22),
     (37, 25.5), (35.2, 28), (34.3, 31.3), (35, 33), (35.9, 35.5), (34.5, 36.8), (32.5, 36.1), (30.5, 36.5), (28, 36.7),
     (26.5, 38.5), (26.2, 40), (24, 40.8), (22.9, 40.5), (23.8, 38.2), (22.5, 36.5), (21, 37.8), (20, 39.7), (19.4, 41.8),
     (16, 43.5), (15, 44.5), (13.6, 45.6), (12.3, 45.3), (12.5, 44), (14, 42.5), (16, 41.5), (18.5, 40.2), (17, 39),
     (16.5, 38), (15.6, 38), (15.7, 40), (14, 41), (12, 41.8), (10.5, 43), (8.5, 44.3), (7, 43.6), (4.5, 43.4), (3, 42.5),
     (3.2, 41.8), (0.5, 40.5), (-0.3, 39.5), (0, 38.7), (-1, 37.6), (-2.2, 36.7), (-4.5, 36.5), (-6, 36), (-7, 37.2)],
    [(-17, 21), (-17, 15), (-15, 11), (-12, 7.5), (-8, 4.5), (-2, 5), (5, 6), (9, 4), (10, -1), (13, -6), (12, -12), (13, -17),
     (15, -25), (17, -29), (18.5, -34.2), (20, -35), (26, -34), (31, -29), (33, -26), (35, -22), (35, -18), (40, -15), (40, -10),
     (40, -5), (43, -1), (48, 5), (51, 11), (44, 11), (43, 12), (39, 16), (37, 21), (35, 25), (33.5, 28), (32.5, 30), (32, 31),
     (25, 32), (20, 31), (15, 32), (11, 33.5), (10, 37), (3, 37), (-2, 35), (-6, 36), (-10, 31), (-13, 28)],
    [(44, -25), (47, -25), (50.5, -15.5), (49.3, -12), (44, -17)],
    [(-5.5, 50), (1.5, 51), (1.7, 52.7), (0, 53.5), (-1.5, 55), (-2, 57.6), (-4, 58.6), (-5.2, 58.5), (-6.2, 56.5), (-5, 55),
     (-3, 54), (-4.5, 53.3), (-4, 52), (-5, 51.6)],
    [(-10, 51.6), (-6, 52), (-6, 54.8), (-8, 55.3), (-10, 54)],
    [(-24, 64), (-18, 63.4), (-13.5, 65), (-15, 66.4), (-22.5, 66.4)],
    [(130, 31), (132, 34), (135, 34), (140, 35), (141, 38), (142, 41), (141.5, 45.5), (145, 44), (143, 42), (140, 40),
     (139.5, 37.5), (137, 37), (133, 35.5), (130.5, 33.8)],
    [(79.8, 6), (81.8, 7), (80.2, 9.8)],
    [(120, 18.5), (122.5, 18.5), (124, 13), (126.5, 7), (124, 6), (122, 7.5), (120.5, 14.5)],
    [(109, 1.5), (113, 3), (117, 7), (119, 5), (118, 1), (116, -4), (110, -3)],
    [(95.3, 5.6), (98, 4), (104, -2), (106, -5.8), (104.5, -5.8), (101, -3), (97, 1.5)],
    [(105.2, -6), (110, -6.4), (114.5, -7.5), (114.3, -8.7), (108, -7.8), (105.5, -7)],
    [(119, -1), (121, 1.3), (125, 1.5), (121, -1), (123, -5.5), (120.5, -5.5)],
    [(131, -1), (135, -3.3), (141, -2.6), (145, -4.5), (150, -6), (150, -10.6), (147, -8.5), (143, -9.2), (141, -9.2),
     (138, -8.4), (136, -5), (132, -4)],
    [(113.5, -22), (114, -26.5), (115, -34.3), (118, -35), (123.5, -34), (129, -31.6), (134, -32.5), (136, -35), (138, -34.8),
     (140, -37.8), (146, -39), (150, -37.5), (153, -32), (153.5, -26), (150.5, -22.5), (146.5, -19), (145.4, -15),
     (142.5, -10.7), (141.5, -16.5), (139.5, -17.5), (136.5, -15), (137, -12), (132.5, -11.5), (130, -13), (129.5, -15),
     (126.5, -14), (122.5, -17), (121, -19.5), (117, -20.7)],
    [(144.6, -40.7), (148.3, -40.9), (147, -43.6), (145.2, -42.2)],
    [(172.7, -34.5), (175, -36.5), (178.5, -37.7), (177, -39.5), (175, -41.5), (174.5, -39.5), (174, -37)],
    [(172.5, -40.6), (174, -41.3), (173.5, -42.5), (171, -44.5), (169, -46.6), (166.5, -46), (168, -44), (170.5, -42.5)],
    [(-85, 21.8), (-82, 23.2), (-77, 21.5), (-74.2, 20.2), (-77.5, 19.8), (-80, 21.7), (-83, 22)],
    [(-74.5, 18.5), (-72, 19.9), (-68.5, 19), (-68.5, 18.2), (-72, 18), (-74.4, 18.2)],
    [(108.6, 19.2), (110.5, 20.1), (111, 19.6), (109.5, 18.2)],
    [(120.1, 23), (121.5, 25.2), (122, 25), (121, 22)],
    [(142, 46), (143.5, 49), (143, 54), (142.2, 54.3), (141.8, 51), (142.1, 47)],
    [(11, 78), (18, 80.5), (27, 80), (22, 77.2), (15, 76.5)],
    [(52, 71.5), (55, 73.5), (60, 76.2), (68, 76.8), (60, 75), (56, 72.5), (54, 70.7)],
]
WATER = [
    [(-95, 60), (-88, 56), (-80, 52), (-78, 58), (-82, 62), (-87, 64), (-93, 63)],
    [(27.5, 42.5), (28, 44.5), (29.7, 45.3), (31, 46.6), (33.5, 46), (35, 45.3), (36.5, 45.2), (38, 47), (39.3, 47.1),
     (38, 45.5), (37.5, 44.7), (39.5, 43.5), (41.6, 41.6), (38, 40.9), (35, 42), (33, 41.9), (31, 41.1), (29, 41.2)],
    [(47, 44.5), (47.5, 46.5), (49.5, 46.6), (51.5, 46.9), (53.2, 45), (52.5, 42), (54, 41), (54, 37.4), (50.5, 37),
     (49, 38.5), (49.5, 40.5), (48.5, 41.8)],
]
NODES = {"NYC": (40.7, -74.0), "MEX": (19.4, -99.1), "GRU": (-23.5, -46.6), "LOS": (6.5, 3.4), "LHR": (51.5, -0.1),
         "FRA": (50.1, 8.7), "CPT": (-33.9, 18.4), "SFO": (37.8, -122.4), "DXB": (25.2, 55.3), "DEL": (28.6, 77.2),
         "SIN": (1.35, 103.8), "NRT": (35.7, 139.7), "SYD": (-33.9, 151.2), "SVO": (55.75, 37.6)}
RELAY = (27.0, -38.0)


def inpoly(poly, X, Y):
    inside = np.zeros(X.shape, bool)
    for i in range(len(poly)):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % len(poly)]
        if y1 == y2:
            continue
        cond = (y1 > Y) != (y2 > Y)
        inside ^= cond & (X < (x2 - x1) * (Y - y1) / (y2 - y1) + x1)
    return inside


def land_map():
    X, Y = np.meshgrid(np.arange(-180, 180) + 0.5, np.arange(-90, 90) + 0.5)
    m = np.zeros(X.shape, bool)
    for p in LAND:
        m |= inpoly(p, X, Y)
    for p in WATER:
        m &= ~inpoly(p, X, Y)
    return m | (Y < -66)


def scene_globe(A, top, bottom):
    t0, t1 = S1
    cx, cy, R, tilt = 600.0, 288.0, 132.0, 0.40
    st, ct = math.sin(tilt), math.cos(tilt)
    g = np.random.default_rng(7)
    C, Rr = int(R / CW) + 2, int(R / RH) + 2
    nc, nr = 2 * C + 1, 2 * Rr + 1

    def geo(dx, dy):
        X, Y = np.meshgrid((np.arange(nc) - C) * CW + dx, (np.arange(nr) - Rr) * RH + dy)
        nx, ny = X / R, Y / R
        rr = nx * nx + ny * ny
        nz = np.sqrt(np.clip(1 - rr, 0, None))
        vy = -ny
        wy = vy * ct + nz * st
        wz = -vy * st + nz * ct
        return nx, vy, nz, rr <= 1, np.degrees(np.arcsin(np.clip(wy, -1, 1))), np.degrees(np.arctan2(nx, wz))

    nx, vy, nz, disk, lat, rel = geo(0, 0)
    _, _, _, dU, latU, _ = geo(0, -RH / 2)
    _, _, _, dD, latD, _ = geo(0, RH / 2)
    _, _, _, dL, _, relL = geo(-CW / 2, 0)
    _, _, _, dR, _, relR = geo(CW / 2, 0)
    par = disk & dU & dD & (np.floor(latU / 30) != np.floor(latD / 30))
    Lv = np.array([-0.55, 0.5, 0.67])
    Lv /= np.linalg.norm(Lv)
    diff = nx * Lv[0] + vy * Lv[1] + nz * Lv[2]
    Hv = Lv + np.array([0, 0, 1.0])
    Hv /= np.linalg.norm(Hv)
    spec = np.clip(nx * Hv[0] + vy * Hv[1] + nz * Hv[2], 0, 1) ** 60
    noise, noise2 = g.random((nr, nc)), g.random((nr, nc))
    land = land_map()
    ramp = np.array(list(" .:-=+*#%@"))

    clat, clon = [], []
    while len(clat) < 420:
        la, lo = g.uniform(-42, 62), g.uniform(-180, 180)
        if land[int(la + 90), int(lo + 180) % 360]:
            clat.append(la)
            clon.append(lo)
    for la, lo in NODES.values():
        for _ in range(8):
            a, b = la + g.normal(0, 2.5), lo + g.normal(0, 3.5)
            if land[int(np.clip(a + 90, 0, 179)), int(b + 180) % 360]:
                clat.append(a)
                clon.append(b)
    clat, clon = np.array(clat), np.array(clon)

    def project(la, lo, lc):
        rl, ph = np.radians(np.asarray(lo) - lc), np.radians(np.asarray(la))
        x, y, z = np.cos(ph) * np.sin(rl), np.sin(ph), np.cos(ph) * np.cos(rl)
        v_y, v_z = y * ct - z * st, y * st + z * ct
        return np.rint(x * R / CW).astype(int) + C, np.rint(-v_y * R / RH).astype(int) + Rr, v_z

    def frame(lc, reveal):
        lon = (rel + lc + 180) % 360 - 180
        isl = disk & land[np.clip((lat + 90).astype(int), 0, 179), ((lon + 180).astype(int)) % 360]
        ch = np.full((nr, nc), " ", "<U1")
        cl = np.full((nr, nc), "", "<U1")
        mer = disk & dL & dR & (np.floor((relL + lc) / 30) != np.floor((relR + lc) / 30)) & (np.abs(relR - relL) < 60) & (np.abs(lat) < 76)
        ocean = disk & ~isl
        grid = ocean & (par | mer)
        ch[grid] = "."
        cl[grid & (diff < 0.12)] = "d"
        gl = ocean & (spec > 0.3)
        ch[gl] = np.where(spec[gl] > 0.75, "*", "~")
        cl[gl] = "a"
        day = isl & (diff > 0.06)
        idx = 3 + (np.clip(diff, 0, 1) * 6.99).astype(int)
        ch[day] = ramp[idx][day]
        cl[day] = np.where(diff[day] > 0.6, "a", "")
        night = isl & ~day
        ch[night] = np.where(noise[night] < 0.5, ".", ":")
        cl[night] = "d"
        cc, rr, vz = project(clat, clon, lc)
        seen = {}
        for c, r, z in zip(cc, rr, vz):
            if z > 0.05 and 0 <= r < nr and 0 <= c < nc and isl[r, c] and diff[r, c] < 0.14:
                seen[(r, c)] = seen.get((r, c), 0) + 1
        for (r, c), k in seen.items():
            ch[r, c] = "*" if k > 1 else "."
            cl[r, c] = "y"
        for la, lo in NODES.values():
            c, r, z = project(la, lo, lc)
            if z > 0.12:
                ch[r, c], cl[r, c] = "o", "y"
        c, r, z = project(*RELAY, lc)
        if z > 0.1:
            ch[r, c], cl[r, c] = "@", "y"
        if reveal < 1:
            ch[noise2 > reveal] = " "
        return ch.tolist(), cl.tolist()

    w0, td, ts, lce = 27.0, 3.6, 4.9, -52.0

    def lc_at(tau):
        if tau <= td:
            return lce + w0 * (ts - td) / 2 + w0 * (td - tau)
        if tau < ts:
            return lce + w0 * (ts - tau) ** 2 / (2 * (ts - td))
        return lce

    gx0, gy0 = cx - (C + 0.5) * CW, cy - (Rr + 0.5) * RH
    times, tau = [], 0.12
    while tau <= ts + 1e-6:
        times.append(tau)
        tau += 1 / 12
    globe_svg = []
    for k, tau in enumerate(times):
        a = t0 + tau
        b = t0 + times[k + 1] if k + 1 < len(times) else t1
        ch, cl = frame(lc_at(tau), min(1.0, (k + 1) / 7))
        globe_svg.append(f'<g class="{A.vis([(a, b)], True)}" fill="#8f8f8f">{art(gx0, gy0, ch, cl)}</g>')

    def spin(rate):
        end = rate * (t1 - t0)
        return A.add([(0, "transform:rotate(0deg)"), (t0, "transform:rotate(0deg)"), (t1, f"transform:rotate({end:.0f}deg)"),
                      (T, f"transform:rotate({end:.0f}deg)")], origin=(cx, cy))

    def arc_d(r, a0, a1):
        p0 = (cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0)))
        p1 = (cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1)))
        return f"M{p0[0]:.1f} {p0[1]:.1f}A{r} {r} 0 0 1 {p1[0]:.1f} {p1[1]:.1f}"

    ticks = "".join(f"M{cx + (R + 44) * math.cos(math.radians(d)):.1f} {cy + (R + 44) * math.sin(math.radians(d)):.1f}"
                    f"L{cx + (R + (50 if d % 30 == 0 else 47)) * math.cos(math.radians(d)):.1f} "
                    f"{cy + (R + (50 if d % 30 == 0 else 47)) * math.sin(math.radians(d)):.1f}" for d in range(0, 360, 6))
    rings = (f'<circle cx="{cx}" cy="{cy}" r="{R + 7}" fill="none" stroke="#fff" stroke-opacity=".05" stroke-width="10"/>'
             f'<circle cx="{cx}" cy="{cy}" r="{R + 1}" fill="none" stroke="#7a7a7a" stroke-opacity=".55"/>'
             f'<g class="{spin(15)}"><circle cx="{cx}" cy="{cy}" r="{R + 17}" fill="none" stroke="{WH}" stroke-opacity=".25" stroke-dasharray="1 5"/></g>'
             f'<g class="{spin(-30)}"><path d="{"".join(arc_d(R + 30, a, a + 52) for a in (0, 90, 180, 270))}" fill="none" stroke="{GR}" stroke-opacity=".55" stroke-width="1.3"/></g>'
             f'<g class="{spin(90)}"><path d="{arc_d(R + 30, -30, 10)}" fill="none" stroke="{YE}" stroke-width="2.2"/></g>'
             f'<path d="{ticks}" stroke="{GR}" stroke-opacity=".35"/>'
             f'<path d="M{cx - R - 66} {cy}h14M{cx + R + 52} {cy}h14M{cx} {cy - R - 66}v14M{cx} {cy + R + 52}v14" stroke="{WH}" stroke-opacity=".6"/>')

    left, lx = [], 46
    left.append(tag(lx, 92, "SWEEP LOG", WH))
    left.append(f'<path d="M{lx} 98H{lx + 270}" stroke="#2a2a2a"/>')
    lines = [("> indexing public signals", GR), ("> handles · repos · ctf boards", GR), ("> candidates      12 480", GR),
             ("> filtered           312", GR), ("> correlated           7", GR), ("> match   1   [p=0.997]", YE)]
    for k, (s, col) in enumerate(lines):
        y, a = 122 + k * 21, t0 + 0.55 + k * 0.68
        left.append(f'<g class="{A.vis([(a, t1)])}">{txt(lx, y, s, 10, col, cw=6.0)}{A.typer(lx, y, len(s), 6.0, a, 0.32)}</g>')
    left.append(f'<path d="M{lx} 262H{lx + 270}" stroke="#2a2a2a"/>')
    left.append(tag(lx, 290, "NODES", WH))
    codes = list(NODES)
    for k, code in enumerate(codes):
        x, y = lx + (k % 4) * 68, 312 + (k // 4) * 18
        a = t0 + 0.4 + k * 0.22
        left.append(f'<g class="{A.vis([(a, t1)])}">{txt(x, y, code, 9, GR, cw=5.8)}'
                    f'<rect x="{x + 22}" y="{y - 6}" width="5" height="5" fill="{YE if k % 3 else WH}"/></g>')

    right, rx = [], 878
    right.append(tag(rx, 92, "INTERCEPT // RAW", WH))
    right.append(f'<path d="M{rx} 98H{rx + 276}" stroke="#2a2a2a"/>')
    rnd = random.Random(3)
    hexl = []
    for i in range(26):
        bs = [rnd.randint(0, 255) for _ in range(8)]
        asc = "".join(chr(b) if 48 <= b < 123 and chr(b).isalnum() else "." for b in bs)
        hexl.append(f"{0x7ffd4000 + i * 16:08x}  {' '.join(f'{b:02x}' for b in bs)}  {asc}")
    cid = A.uid()
    A.defs.append(f'<clipPath id="{cid}"><rect x="{rx}" y="104" width="280" height="150"/></clipPath>')
    sname = A.add([(0, "transform:translateY(0px)"), (t0, "transform:translateY(0px)"), (t1, f"transform:translateY(-{26 * 12}px)"),
                   (T, f"transform:translateY(-{26 * 12}px)")])
    stream = "".join(txt(rx, 116 + i * 12, s, 8.5, DG if i % 5 else GR, cw=5.1) for i, s in enumerate(hexl + hexl))
    right.append(f'<g clip-path="url(#{cid})"><g class="{sname}">{stream}</g></g>')
    right.append(f'<path d="M{rx} 262H{rx + 276}" stroke="#2a2a2a"/>')
    right.append(tag(rx, 290, "SIGNAL", WH))
    for k in range(30):
        x = rx + k * 9.2
        fr, t = [(0, "transform:scaleY(.15)"), (t0, "transform:scaleY(.15)")], t0
        while t < t1 - 0.3:
            t += rnd.uniform(0.18, 0.34)
            fr.append((t, f"transform:scaleY({rnd.uniform(0.12, 1):.2f})"))
        fr += [(t1, "transform:scaleY(.15)"), (T, "transform:scaleY(.15)")]
        bar = A.add(fr, "ease-in-out", origin=(x, 384))
        right.append(f'<rect class="{bar}" x="{x:.1f}" y="324" width="5.5" height="60" fill="{YE if k in (11, 12, 19) else GR}" '
                     f'fill-opacity="{0.9 if k in (11, 12, 19) else 0.55}"/>')
    right.append(f'<path d="M{rx} 384H{rx + 276}" stroke="#2a2a2a"/>')
    right.append(txt(rx, 404, "FREQ  2.4GHZ   GAIN  +18DB", 9, DG, cw=5.8))
    left.append(txt(lx, 404, "SAT-7  ORBIT  LEO  ·  T+00:42", 9, DG, cw=5.8))

    lc = lce
    cpos = {}
    for code, (la, lo) in NODES.items():
        c, r, z = project(la, lo, lc)
        if z > 0.3:
            cpos[code] = (cx + (int(c) - C) * CW, cy + (int(r) - Rr) * RH + 0.6)
    c, r, _ = project(*RELAY, lc)
    tx, ty = cx + (int(c) - C) * CW, cy + (int(r) - Rr) * RH + 0.6
    chain = [k for k in ("LHR", "FRA", "LOS", "GRU", "MEX", "NYC") if k in cpos]
    lock_t = t0 + 4.95
    ov = []
    ret = A.add([(0, "transform:scale(1)"), (lock_t, "transform:scale(2.6)"), (lock_t + 0.22, "transform:scale(1)"),
                 (t0 + 6.6, "transform:scale(1);animation-timing-function:cubic-bezier(.7,0,1,.6)"), (t0 + 7.0, "transform:scale(16)"),
                 (T, "transform:scale(16)")], "cubic-bezier(.2,.7,.3,1)", origin=(tx, ty))
    ov.append(f'<g class="{A.vis([(lock_t, t1)])}"><g class="{ret}">'
              f'<path d="{corners(tx - 20, ty - 20, tx + 20, ty + 20, 7)}" stroke="{YE}" stroke-width="1.8" fill="none"/>'
              f'<circle cx="{tx}" cy="{ty}" r="5" fill="none" stroke="{YE}"/></g></g>')
    ov.append(f'<g class="{A.vis([(lock_t, lock_t + 0.35)])}">{tag(tx - 20, ty - 23, "TARGET", WH)}</g>')
    ov.append(f'<g class="{A.vis([(lock_t + 0.35, t1)])}">{tag(tx - 20, ty - 23, "SIGNAL LOCKED", YE)}'
              + f'<rect x="{tx - 20}" y="{ty + 25}" width="96" height="27" fill="{BGC}" fill-opacity=".85"/>'
              + txt(tx - 16, ty + 36, "RELAY 07", 9, WH, extra=' font-weight="700"', cw=5.8)
              + txt(tx - 16, ty + 48, "ORIGIN", 8, GR, cw=5.2)
              + f'<rect x="{tx + 18}" y="{ty + 41}" width="34" height="8" fill="#d0d0d0"/></g>')
    hl = A.add([(0, "stroke-dashoffset:260"), (lock_t + 0.1, "stroke-dashoffset:260"), (lock_t + 0.45, "stroke-dashoffset:0"), (T, "stroke-dashoffset:0")])
    ov.append(f'<g class="{A.vis([(lock_t, t1)])}"><path class="{hl}" d="M{tx - 24} {ty}H{cx - R - 60}M{tx + 24} {ty}H{cx + R + 60}'
              f'M{tx} {ty - 24}V{cy - R - 60}M{tx} {ty + 24}V{cy + R + 60}" stroke="{YE}" stroke-opacity=".45" stroke-dasharray="260 260"/></g>')
    prev = (tx, ty)
    for k, code in enumerate(chain):
        nx_, ny_ = cpos[code]
        mx, my = (prev[0] + nx_) / 2, (prev[1] + ny_) / 2
        vx, vy_ = mx - cx, my - cy
        nv = math.hypot(vx, vy_) or 1
        dist = math.hypot(nx_ - prev[0], ny_ - prev[1])
        qx, qy = mx + vx / nv * (0.3 * dist + 8), my + vy_ / nv * (0.3 * dist + 8)
        pts = [((1 - s) ** 2 * prev[0] + 2 * (1 - s) * s * qx + s * s * nx_, (1 - s) ** 2 * prev[1] + 2 * (1 - s) * s * qy + s * s * ny_)
               for s in [i / 24 for i in range(25)]]
        ln = sum(math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]) for i in range(24))
        a = t0 + 5.45 + k * 0.19
        dash = A.add([(0, f"stroke-dashoffset:{ln:.1f}"), (a, f"stroke-dashoffset:{ln:.1f}"), (a + 0.26, "stroke-dashoffset:0"), (T, "stroke-dashoffset:0")])
        ov.append(f'<g class="{A.vis([(a, t1)])}"><path class="{dash}" d="M{prev[0]:.1f} {prev[1]:.1f}Q{qx:.1f} {qy:.1f} {nx_:.1f} {ny_:.1f}" '
                  f'fill="none" stroke="{YE}" stroke-width="1.3" stroke-dasharray="{ln:.1f} {ln:.1f}"/></g>')
        ov.append(f'<g class="{A.vis([(a + 0.26, t1)])}"><rect x="{nx_ - 3:.1f}" y="{ny_ - 3:.1f}" width="6" height="6" fill="none" stroke="{YE}"/>'
                  + txt(nx_ + 6, ny_ - 5, code, 8, WH, extra=' font-weight="700"', cw=5.2) + "</g>")
        prev = (nx_, ny_)

    top.append(f'<g class="{A.vis([(t0, t1)])}">{txt(104, 22, "GLOBAL SWEEP // SIGNAL TRIANGULATION", 10, GR, cw=7.2)}</g>')
    top.append(f'<g class="{A.vis([(t0 + 0.3, lock_t)])}"><g class="blink">{txt(CX - 50, 22, "SCANNING", 10, WH, cw=7.6)}</g></g>')
    for k in range(len(chain) + 1):
        a = lock_t if k == 0 else t0 + 5.45 + (k - 1) * 0.19 + 0.26
        b = t0 + 5.45 + k * 0.19 + 0.26 if k < len(chain) else t1
        s = f"PROXY HOPS {k}/{len(chain)}"
        top.append(f'<g class="{A.vis([(a, b)])}">{txt(CX - len(s) * 3.8, 22, s, 10, YE if k == len(chain) else WH, cw=7.6)}</g>')
    top.append(f'<g class="{A.vis([(t0, t1)])}">{txt(W - 90, 22, "CAM 01", 10, GR, cw=7.2)}</g>')
    logs = [(t0 + 0.4, "> sweep :: indexing public signals"), (t0 + 2.4, "> correlating handles · repos · ctf boards"),
            (lock_t, "> signal locked :: relay 07 · origin redacted"), (t0 + 5.45, "> tracing proxy chain :: 6 hops")]
    for k, (a, s) in enumerate(logs):
        b = logs[k + 1][0] if k + 1 < len(logs) else t1
        lw = len(s) * 6.0
        bottom.append(f'<g class="{A.vis([(a, b)])}">{txt(CX - lw / 2, H - 13, s, 10, YE if k == 2 else GR, cw=6.0)}'
                      f'{A.typer(CX - lw / 2, H - 13, len(s), 6.0, a, 0.4, BAR, 16)}</g>')
    return (place(rings + "".join(globe_svg) + "".join(ov), cx, cy, CX, 345, 1.15)
            + place("".join(left), 46, 248, 40, 345, 0.95) + place("".join(right), 878 + 276, 248, W - 40, 345, 0.95))


def scene_eye(A, top, bottom):
    t0, t1 = S2
    cx, cy = 600.0, 282.0
    hw, ut, lb, Ri = 292.0, 120.0, 98.0, 104.0
    rnd = random.Random(42)
    gx0, gy0 = cx - (hw + 44), cy - ut - 100
    cols, rows = int(2 * (hw + 44) / CW), int((ut + 100 + lb + 62) / RH)
    N1 = [[rnd.random() for _ in range(cols)] for _ in range(rows)]
    N2 = [[rnd.random() for _ in range(cols)] for _ in range(rows)]
    ramp = " .'`^,:;Il!i><~+_-?][}{1)(|/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"

    def shade(b):
        b = 0.0 if b < 0 else 1.0 if b > 1 else b
        return ramp[int(b * (len(ramp) - 1))]

    def top_(x):
        u = x / hw
        return 10 * u - ut * (1 - u * u) ** 0.85 if abs(u) < 1 else 10 * u

    def bot_(x):
        u = x / hw
        return 10 * u + lb * (1 - u * u) ** 1.15 if abs(u) < 1 else 10 * u

    def closed(x):
        return 10 * (x / hw) + 0.82 * (bot_(x) - 10 * (x / hw))

    def cell(x, y):
        return int((y + cy - gy0) // RH), int((x + cx - gx0) // CW)

    def lash_char(deg):
        d = deg % 180
        if d < 22 or d >= 158:
            return "-"
        if 68 <= d < 112:
            return "|"
        return "\\" if d < 90 else "/"

    def render(e):
        def tp(x):
            return closed(x) + (top_(x) - closed(x)) * e

        def bt(x):
            return bot_(x) - (1 - e) * (bot_(x) - closed(x))

        ch = [[" "] * cols for _ in range(rows)]
        cl = [[""] * cols for _ in range(rows)]

        def put(x, y, c):
            r, k = cell(x, y)
            if 0 <= r < rows and 0 <= k < cols and ch[r][k] == " ":
                ch[r][k], cl[r][k] = c, "w"

        for k in range(cols):
            px = gx0 + (k + 0.5) * CW - cx
            if abs(px / hw) >= 0.995:
                continue
            for fn, flat in ((tp, "_"), (bt, "-")):
                y0, y1 = fn(px), fn(px + CW)
                s = (y1 - y0) / CW
                c = flat if abs(s) < 0.3 else "/" if s < 0 else "\\"
                r0, r1 = sorted((cell(px, y0)[0], cell(px, y1)[0]))
                for r in range(r0, r1 + 1):
                    if 0 <= r < rows and ch[r][k] == " ":
                        ch[r][k], cl[r][k] = c, "w"
        lr = random.Random(7)
        x = -hw * 0.9
        while x < hw * 0.94:
            u = x / hw
            length = (14 + 17 * (1 - u * u)) * lr.uniform(0.8, 1.15) * (0.55 + 0.45 * e)
            a_open, a_closed = -90 + 62 * u + lr.uniform(-6, 6), 90 - 38 * u
            ang = math.radians(a_closed + (a_open - a_closed) * e)
            bend = math.radians(16 if u >= 0 else -16) * (2 * e - 1)
            lx, ly = x, tp(x) + (-2 if e > 0.5 else 2)
            n = max(int(length), 1)
            for j in range(n):
                a = ang + bend * j / n
                lx += math.cos(a)
                ly += math.sin(a)
                put(lx, ly, lash_char(math.degrees(a)))
            x += lr.uniform(6.5, 9.5)
        x = -hw * 0.75
        while x < hw * 0.85:
            u = x / hw
            length = (6 + 6 * (1 - u * u)) * lr.uniform(0.7, 1.2)
            ang = math.radians(90 - 50 * u)
            lx, ly = x, bt(x) + 3
            for _ in range(int(length)):
                lx += math.cos(ang)
                ly += math.sin(ang)
                put(lx, ly, lash_char(math.degrees(ang)))
            x += lr.uniform(11, 17)
        for r in range(rows):
            py = gy0 + (r + 0.5) * RH - cy
            for k in range(cols):
                if ch[r][k] != " ":
                    continue
                px = gx0 + (k + 0.5) * CW - cx
                u = px / hw
                inside = abs(u) < 1
                if inside and tp(px) < py < bt(px):
                    continue
                if inside and top_(px) <= py <= tp(px):
                    b = 0.2 + 0.14 * (1 - u * u) + (N1[r][k] - 0.5) * 0.12 - 0.08 * max(0.0, (py - tp(px) + 14) / 14)
                    ch[r][k] = shade(b)
                    continue
                if inside and bt(px) <= py <= bot_(px):
                    ch[r][k] = shade(0.17 + (N1[r][k] - 0.5) * 0.1)
                    continue
                if inside:
                    d = top_(px) - py if py < top_(px) else py - bot_(px)
                else:
                    d = math.hypot(abs(px) - hw, py - (10 if u > 0 else -10))
                ee = (px / (hw + 44)) ** 2 + (py / ((ut + 100) if py < 0 else (lb + 62))) ** 2
                fade = max(0.0, 1 - ee ** 3)
                b = (0.3 * math.exp(-max(d, 0) / 52) + (N1[r][k] - 0.5) * 0.08) * fade
                if abs(u) < 0.93 and abs(py - (top_(px) * 1.42 - 16)) < 3.2:
                    b = max(b, 0.5 * (1 - abs(u) ** 3) * fade)
                if abs(u) < 0.8 and abs(py - (bot_(px) * 1.28 + 12)) < 2.6:
                    b = max(b, 0.26 * (1 - u * u) * fade)
                if b > 0.035 and N2[r][k] < min(1.0, 0.2 + b * 3.2):
                    ch[r][k] = shade(b)
        return ch, cl, tp, bt

    rb0, rb1 = cell(0, -ut - 46)[0], cell(0, lb + 26)[0]
    cb0, cb1 = cell(-hw - 8, 0)[1], cell(hw + 8, 0)[1]
    bx0, by0 = gx0 + cb0 * CW, gy0 + rb0 * RH
    bx1, by1 = gx0 + (cb1 + 1) * CW, gy0 + (rb1 + 1) * RH

    full, fcl, _, _ = render(1.0)
    outer = [[full[r][k] if not (rb0 <= r <= rb1 and cb0 <= k <= cb1) else " " for k in range(cols)] for r in range(rows)]
    outer_cl = [[""] * cols for _ in range(rows)]
    scl = [[" "] * cols for _ in range(rows)]
    for r in range(rows):
        py = gy0 + (r + 0.5) * RH - cy
        for k in range(cols):
            px = gx0 + (k + 0.5) * CW - cx
            u = px / hw
            if abs(u) < 1 and top_(px) < py < bot_(px) and full[r][k] == " ":
                tp, bt = top_(px), bot_(px)
                st = 0.42 + 0.58 * (1 - math.exp(-(py - tp) / 24))
                sb = 0.72 + 0.28 * (1 - math.exp(-(bt - py) / 9))
                corner = 1 - 0.6 * abs(u) ** 2.4
                b = 0.86 * st * sb * corner + (N1[r][k] - 0.5) * 0.07
                if abs(u) > 0.42 and N2[r][k] < 0.015:
                    b *= 0.55
                scl[r][k] = shade(b)

    def lens_pts(tp, bt):
        pts = [(xx, tp(xx)) for xx in [(-1 + 2 * k / 80) * hw for k in range(81)]]
        pts += [(xx, bt(xx)) for xx in [(1 - 2 * k / 80) * hw for k in range(81)]]
        return "M" + "L".join(f"{cx + px:.1f} {cy + py:.1f}" for px, py in pts) + "Z"

    lens = lens_pts(top_, bot_)
    OPEN = [0.0, 0.14, 0.32, 0.55, 0.8, 1.0]
    L = t1 - t0
    keys = [(0.0, 0), (0.1, 0), (0.42, 5), (6.3, 5), (6.4, 0), (6.47, 0), (6.62, 5), (L - 0.6, 5), (L - 0.3, 0), (L, 0)]

    def oidx(tau):
        for (ta, ia), (tb, ib) in zip(keys, keys[1:]):
            if ta <= tau <= tb:
                return int(round(ia + (ib - ia) * (tau - ta) / (tb - ta) if tb > ta else ib))
        return 0

    seq = [oidx(i / 60) for i in range(int(L * 60))]
    spans = spans_of(seq, t0, 1 / 60)
    lid_svg = []
    for i, e in enumerate(OPEN):
        ch, cl, tp, bt = render(e)
        sub = [row[cb0:cb1 + 1] for row in ch[rb0:rb1 + 1]]
        subc = [row[cb0:cb1 + 1] for row in cl[rb0:rb1 + 1]]
        cover = f"M{bx0:.1f} {by0:.1f}H{bx1:.1f}V{by1:.1f}H{bx0:.1f}Z" + (lens_pts(tp, bt) if e > 0 else "")
        lid_svg.append(f'<g class="{A.vis(spans.get(i, []), True)}"><path d="{cover}" fill="{BGC}" fill-rule="evenodd"/>'
                       f'<g fill="#6b6b6b">{art(bx0, by0, sub, subc)}</g></g>')

    ic, ir = int(Ri / CW) + 1, int(Ri / RH) + 1
    bands = [(0.55, YE), (0.8, "#ece3c6"), (1.01, "#a3a3a3")]
    igrid = [[[" "] * (2 * ic + 1) for _ in range(2 * ir + 1)] for _ in bands]
    for r in range(2 * ir + 1):
        dy = (r - ir) * RH
        for c in range(2 * ic + 1):
            dx = (c - ic) * CW
            d = math.hypot(dx, dy) / Ri
            if d > 1 or d < 0.33:
                continue
            a = math.atan2(dy, dx)
            fib = 0.5 + 0.5 * math.sin(a * 41 + 2.4 * math.sin(a * 7) + d * 5)
            fib2 = 0.5 + 0.5 * math.sin(a * 13 - d * 8)
            b = 0.22 + 0.42 * fib * (1.1 - 0.55 * d) + 0.14 * fib2
            if 0.40 < d < 0.54:
                b += 0.3 * (1 - abs(d - 0.47) / 0.07)
            if d > 0.86:
                b = 0.1 + 0.25 * (1 - d) / 0.14
            b += (rnd.random() - 0.5) * 0.08
            band = next(i for i, (lim, _) in enumerate(bands) if d < lim)
            igrid[band][r][c] = shade(b)
    iris_svg = "".join(f'<g fill="{col}">{art(cx - (ic + 0.5) * CW, cy - (ir + 0.5) * RH, grid, [[""] * len(grid[0])] * len(grid))}</g>'
                       for (_, col), grid in zip(bands, igrid))

    skills = [("BINARY EXPLOITATION", "rop · heap · fmt-string", 92), ("REVERSE ENGINEERING", "ghidra · ida · radare2", 88),
              ("MALWARE ANALYSIS", "yara · volatility · sandbox", 86), ("NETWORK FORENSICS", "pcap · wireshark · zeek", 84),
              ("SHELLCODE x86-64", "pic · syscalls · encoders", 81), ("PRIVILEGE ESCALATION", "suid · caps · misconfig", 83),
              ("KERNEL EXPLOITATION", "uaf · race · rop", 67), ("RUST TOOLING", "zero-deps · fast · safe", 78)]
    LCW, DCW = 7.2, 5.7
    se, ECY = 1.2, 335.0
    first, step, dec = t0 + 0.75, 1.6, 0.6
    tF = first + (len(skills) - 1) * step + dec + 0.5
    nodes, conns = [], []
    gaze = [(0, "transform:translate(0px,0px)"), (first, "transform:translate(0px,0px)")]
    pupil = [(0, "transform:scale(1)")]
    prev = "0px,0px"
    glyphs = "#$%&@*+=?/\\|<>~^"
    for k, (name, tools, pct) in enumerate(skills):
        up = k < 4
        y = 74 if up else 590
        d1, d2 = f"{tools}  ::  ", f"{pct}%"
        w = max(len(name) * LCW, (len(d1) + len(d2)) * DCW)
        x = 40 + (k % 4) * 230 + (220 - w) / 2
        x0, y0, x1, y1 = x - 10, y - 17, x + w + 10, y + 22
        bxc, byc = (x0 + x1) / 2, (y0 + y1) / 2
        s = first + k * step
        t1k = s + dec
        noise = "".join(rnd.choice(glyphs) for _ in name)
        nodes.append(f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{x1 - x0:.1f}" height="{y1 - y0:.1f}" fill="{BGC}" fill-opacity=".88"/>')
        nodes.append(f'<g class="{A.vis([(t0 + 0.45, s)])}">{txt(x, y, noise, 12, DG, extra=" font-weight=\"700\"", cw=LCW)}'
                     f'{txt(x, y + 16, "-" * len(d1 + d2), 9.5, DG, cw=DCW)}</g>')
        for j in range(3):
            scr = "".join(ch if rnd.random() < 0.25 * j else rnd.choice(glyphs) for ch in name)
            nodes.append(f'<g class="{A.vis([(s + j * 0.2, s + (j + 1) * 0.2 if j < 2 else t1k)])}">'
                         f'{txt(x, y, scr, 12, WH, extra=" font-weight=\"700\"", cw=LCW)}</g>')
        nodes.append(f'<g class="{A.vis([(t1k, t1)])}">{txt(x, y, name, 12, WH, extra=" font-weight=\"700\"", cw=LCW)}'
                     f'{txt(x, y + 16, d1, 9.5, GR, cw=DCW)}{txt(x + len(d1) * DCW, y + 16, d2, 9.5, YE, extra=" font-weight=\"700\"", cw=DCW)}'
                     f'{A.typer(x, y + 16, len(d1 + d2), DCW, t1k, 0.4)}</g>')
        snap = A.add([(0, "transform:scale(1)"), (s, "transform:scale(1.35)"), (s + 0.16, "transform:scale(1)"), (T, "transform:scale(1)")],
                     "ease-out", (bxc, byc))
        nodes.append(f'<g class="{A.vis([(s, t1k)])}"><g class="{snap}"><path d="{corners(x0, y0, x1, y1)}" stroke="{WH}" stroke-width="1.6" fill="none"/>'
                     f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{x1 - x0:.1f}" height="{y1 - y0:.1f}" fill="none" stroke="{WH}" stroke-opacity=".25" stroke-dasharray="2 4"/>'
                     f'{tag(x0, y0, "ANALYZING", WH)}</g></g>')
        fl = A.add([(0, "opacity:1"), (t1k, "opacity:.15"), (t1k + 0.06, "opacity:1"), (t1k + 0.12, "opacity:.3"), (t1k + 0.18, "opacity:1"), (T, "opacity:1")], "step-end")
        nodes.append(f'<g class="{A.vis([(t1k, t1)])}"><g class="{fl}"><path d="{corners(x0, y0, x1, y1)}" stroke="{YE}" stroke-width="1.8" fill="none"/>'
                     f'{tag(x0, y0, f"MATCH {pct}%", YE)}</g></g>')
        ang = math.atan2((byc - ECY) / (118 * se), (bxc - CX) / (hw * se))
        ex, ey = CX + se * hw * 0.9 * math.cos(ang), ECY + se * 112 * math.sin(ang)
        nx, ny = (bxc, y1 + 5) if up else (bxc, y0 - 16)
        ln = math.hypot(ex - nx, ey - ny)
        cn = A.add([(0, f"stroke-dashoffset:{ln:.1f}"), (t1k, f"stroke-dashoffset:{ln:.1f}"), (t1k + 0.3, "stroke-dashoffset:0"), (T, "stroke-dashoffset:0")])
        conns.append(f'<g class="{A.vis([(t1k, t1)])}"><line class="{cn}" x1="{nx:.1f}" y1="{ny:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{YE}" '
                     f'stroke-opacity=".55" stroke-dasharray="{ln:.1f} {ln:.1f}"/></g>'
                     f'<g class="{A.vis([(t1k + 0.3, t1)])}"><rect x="{ex - 2.5:.1f}" y="{ey - 2.5:.1f}" width="5" height="5" fill="{YE}"/>'
                     f'<rect x="{nx - 2:.1f}" y="{ny - 2:.1f}" width="4" height="4" fill="{YE}"/></g>')
        gx = max(-150.0, min(150.0, (bxc - CX) / se * 0.45))
        gy = max(-30.0, min(30.0, (byc - ECY) / se * 0.22))
        gaze += [(s, f"transform:translate({prev})"), (s + 0.32, f"transform:translate({gx:.0f}px,{gy:.0f}px)")]
        prev = f"{gx:.0f}px,{gy:.0f}px"
        pupil += [(t1k, "transform:scale(1)"), (t1k + 0.08, "transform:scale(.8)"), (t1k + 0.5, "transform:scale(1)")]
    gaze += [(tF - 0.3, f"transform:translate({prev})"), (tF + 0.15, "transform:translate(0px,0px)"), (T, "transform:translate(0px,0px)")]
    pupil += [(tF, "transform:scale(1)"), (tF + 0.5, "transform:scale(1.45)"), (t1, "transform:scale(1.45)"), (T, "transform:scale(1)")]
    gz = A.add(gaze, "cubic-bezier(.5,0,.2,1)")
    pp = A.add(pupil, "ease-in-out", origin=(cx, cy))
    spin = A.add([(0, "transform:rotate(0deg)"), (t0, "transform:rotate(0deg)"), (t1, f"transform:rotate({30 * (t1 - t0):.0f}deg)"),
                  (T, f"transform:rotate({30 * (t1 - t0):.0f}deg)")], origin=(cx, cy))
    done = (f'<g class="{A.vis([(tF, t1)])}">{tag(CX - 76, ECY + se * (lb + 50), "8/8 SIGNATURES MATCHED", YE, size=10)}</g>')

    for k in range(len(skills) + 1):
        a = t0 + 0.3 if k == 0 else first + (k - 1) * step + dec
        b = first + k * step + dec if k < len(skills) else tF
        s = f"SIGNATURES {k}/{len(skills)}"
        top.append(f'<g class="{A.vis([(a, b)])}">{txt(CX - len(s) * 3.8, 22, s, 10, WH, cw=7.6)}</g>')
    top.append(f'<g class="{A.vis([(tF, t1)])}"><g class="blink">{txt(CX - 62, 22, "PROFILE COMPILED", 10, YE, extra=" font-weight=\"700\"", cw=7.8)}</g></g>')
    top.append(f'<g class="{A.vis([(t0, t1)])}">{txt(104, 22, "OBSERVATION // SUBJECT ANALYSIS", 10, GR, cw=7.2)}</g>')
    top.append(f'<g class="{A.vis([(t0, t1)])}">{txt(W - 90, 22, "CAM 07", 10, GR, cw=7.2)}</g>')
    logs = [(first + k * step, f"> isolating signal :: {n.lower()}") for k, (n, _, _) in enumerate(skills)] + [(tF, "> profile compiled :: 8/8 matches")]
    for k, (a, s) in enumerate(logs):
        b = logs[k + 1][0] if k + 1 < len(logs) else t1
        lw = len(s) * 6.0
        bottom.append(f'<g class="{A.vis([(a, b)])}">{txt(CX - lw / 2, H - 13, s, 10, YE if k == len(skills) else GR, cw=6.0)}'
                      f'{A.typer(CX - lw / 2, H - 13, len(s), 6.0, a, 0.4, BAR, 16)}</g>')

    lid_id = A.uid()
    A.defs.append(f'<clipPath id="{lid_id}"><path d="{lens}"/></clipPath>')
    return (place(f'<g fill="#6b6b6b">{art(gx0, gy0, outer, outer_cl)}</g>'
            f'<g clip-path="url(#{lid_id})"><path d="{lens}" fill="#0b0b0b"/><g fill="#d4d4d4">{art(gx0, gy0, scl, outer_cl)}</g>'
            f'<g class="{gz}"><circle cx="{cx}" cy="{cy}" r="{Ri + 1}" fill="#020202"/>{iris_svg}'
            f'<circle class="{pp}" cx="{cx}" cy="{cy}" r="{Ri * 0.33:.1f}" fill="#000"/>'
            f'<circle cx="{cx - Ri * 0.33:.1f}" cy="{cy - Ri * 0.36:.1f}" r="9" fill="#fff" fill-opacity=".18"/>'
            f'<circle cx="{cx - Ri * 0.33:.1f}" cy="{cy - Ri * 0.36:.1f}" r="5.5" fill="#fff" fill-opacity=".45"/>'
            f'<circle cx="{cx - Ri * 0.33:.1f}" cy="{cy - Ri * 0.36:.1f}" r="3.2" fill="#fff"/>'
            f'<circle cx="{cx + Ri * 0.22:.1f}" cy="{cy + Ri * 0.2:.1f}" r="2" fill="#fff" fill-opacity=".7"/>'
            f'<g class="{spin}"><circle cx="{cx}" cy="{cy}" r="{Ri + 9}" fill="none" stroke="{WH}" stroke-opacity=".45" stroke-dasharray="3 9"/></g>'
            f'<path d="M{cx - Ri - 20} {cy}h12M{cx + Ri + 8} {cy}h12M{cx} {cy - Ri - 20}v12M{cx} {cy + Ri + 8}v12" stroke="{YE}" stroke-width="1.5"/></g></g>'
            + "".join(lid_svg), cx, cy, CX, ECY, se) + "".join(conns) + "".join(nodes) + done)


def lock_sdf(P, lift):
    x, y, z = P[:, 0], P[:, 1], P[:, 2]
    qx = np.abs(x) - 0.49
    qy = np.abs(y + 0.2) - 0.33
    qz = np.abs(z) - 0.17
    body = (np.sqrt(np.maximum(qx, 0) ** 2 + np.maximum(qy, 0) ** 2 + np.maximum(qz, 0) ** 2)
            + np.minimum(np.maximum(qx, np.maximum(qy, qz)), 0) - 0.07)
    k2 = np.minimum(np.sqrt(x * x + (y + 0.1) ** 2) - 0.072, np.maximum(np.abs(x) - 0.03, np.abs(y + 0.22) - 0.12))
    body = np.maximum(body, -np.maximum(k2, z + 0.16))
    yc = 0.3 + lift
    yb = np.where(x < 0, 0.02 + lift, -0.12 + lift)
    arc = np.sqrt((np.sqrt(x * x + (y - yc) ** 2) - 0.34) ** 2 + z * z) - 0.072
    leg = np.sqrt((np.abs(x) - 0.34) ** 2 + np.maximum(yb - y, 0) ** 2 + z * z) - 0.072
    shk = np.where(y > yc, arc, leg)
    return np.minimum(body, shk), body <= shk, k2


def lock_frame(yaw, lift, gold, cols=62, rows=40, scale=172.0, pitch=0.32):
    X, Y = np.meshgrid((np.arange(cols) - (cols - 1) / 2) * CW / scale, -(np.arange(rows) - (rows - 1) / 2) * RH / scale + 0.16)
    cy_, sy_ = math.cos(yaw), math.sin(yaw)
    cp, sp = math.cos(pitch), math.sin(pitch)
    Ry = np.array([[cy_, 0, -sy_], [0, 1, 0], [sy_, 0, cy_]])
    Rx = np.array([[1, 0, 0], [0, cp, -sp], [0, sp, cp]])
    M = Ry @ Rx
    n = X.size
    O = np.stack([X.ravel(), Y.ravel(), np.full(n, -4.0)], 1) @ M.T
    D = M @ np.array([0, 0, 1.0])
    t = np.zeros(n)
    hit = np.zeros(n, bool)
    act = np.ones(n, bool)
    for _ in range(120):
        d = lock_sdf(O + D * t[:, None], lift)[0]
        new = act & (d < 1e-3)
        hit |= new
        act &= ~new
        t = np.where(act, t + d * 0.9, t)
        act &= t < 9
    P = O + D * t[:, None]
    e = 1e-3
    nrm = np.stack([lock_sdf(P + v, lift)[0] - lock_sdf(P - v, lift)[0] for v in np.eye(3) * e], 1)
    nrm /= np.linalg.norm(nrm, axis=1, keepdims=True) + 1e-9
    _, isbody, k2 = lock_sdf(P, lift)
    Lo = M @ (np.array([0.35, 0.6, -0.72]) / np.linalg.norm([0.35, 0.6, -0.72]))
    Vo = M @ np.array([0, 0, -1.0])
    Ho = (Lo + Vo) / np.linalg.norm(Lo + Vo)
    diff = np.clip(nrm @ Lo, 0, 1)
    spec = np.clip(nrm @ Ho, 0, 1) ** 28
    rim = (1 - np.clip(nrm @ Vo, 0, 1)) ** 2.5
    b = np.clip(0.1 + 0.8 * diff + 0.55 * spec + 0.12 * rim, 0, 1)
    ramp = np.array(list(".,-~:;=!*#$@"))
    ch = np.where(hit, ramp[np.clip((b * 11.99).astype(int), 0, 11)], " ")
    hole = hit & isbody & (k2 < 0.006) & (P[:, 2] > -0.235)
    groove = hit & isbody & ~hole & (nrm @ np.array([0, 0, -1.0]) > 0.6) & ((np.abs(P[:, 1] - 0.06) < 0.024) | (np.abs(P[:, 1] + 0.47) < 0.024))
    if gold:
        cl = np.where(b > 0.55, "y", "z")
        cl = np.where(isbody, cl, np.where(b > 0.72, "a", np.where(b > 0.4, "b", "c")))
    else:
        cl = np.where(b > 0.72, "a", np.where(b > 0.42, "b", "c"))
    ch = np.where(groove, "-", ch)
    cl = np.where(groove, "z" if gold else "c", cl)
    ch = np.where(hole, " ", ch)
    cl = np.where(hit, cl, "")
    return ch.reshape(rows, cols).tolist(), cl.reshape(rows, cols).tolist()


def scene_lock(A, top, bottom):
    t0, t1 = S3
    lx, ly = 600.0, 268.0
    cols, rows = 62, 40
    ax, ay = lx - cols / 2 * CW, ly - rows / 2 * RH
    yaws = list(range(-44, 5, 4))
    frames = {("w", yw): lock_frame(math.radians(yw), 0.0, False) for yw in yaws}
    lifts = [0.07, 0.14, 0.21, 0.27]
    for i, lf in enumerate(lifts):
        frames[("u", i)] = lock_frame(math.radians(-20), lf, False)
    frames[("g", 0)] = lock_frame(math.radians(-20), 0.27, True)
    tu = 3.05
    seq = []
    for i in range(int(round((tu - 0.15) * 12))):
        tau = 0.15 + i / 12
        yw = -20 + 22 * math.sin(2 * math.pi * (tau - 0.15) / 1.45)
        seq.append(("w", min(yaws, key=lambda v: abs(v - yw))))
    spans = spans_of(seq, t0 + 0.15, 1 / 12)
    for i in range(len(lifts)):
        spans.setdefault(("u", i), []).append((t0 + tu + i * 0.07, t0 + tu + (i + 1) * 0.07))
    tg = tu + len(lifts) * 0.07
    spans[("g", 0)] = [(t0 + tg, t1)]
    lock_svg = "".join(f'<g class="{A.vis(spans[key], True)}">{art(ax, ay, *frames[key])}</g>' for key in frames if key in spans)

    rr = 150
    circ = 2 * math.pi * rr
    prog = A.add([(0, f"stroke-dashoffset:{circ:.1f}"), (t0 + 0.3, f"stroke-dashoffset:{circ:.1f}"), (t0 + tu, "stroke-dashoffset:0"), (T, "stroke-dashoffset:0")], "ease-in-out")
    pulse = A.add([(0, "transform:scale(1);opacity:0"), (t0 + tg, "transform:scale(1);opacity:1"), (t0 + tg + 0.7, "transform:scale(1.45);opacity:0"), (T, "transform:scale(1.45);opacity:0")],
                  "cubic-bezier(.2,.7,.3,1)", origin=(lx, ly))
    tk = "".join(f"M{lx + (rr + 12) * math.cos(math.radians(d)):.1f} {ly + (rr + 12) * math.sin(math.radians(d)):.1f}"
                 f"L{lx + (rr + (19 if d % 45 == 0 else 15)) * math.cos(math.radians(d)):.1f} {ly + (rr + (19 if d % 45 == 0 else 15)) * math.sin(math.radians(d)):.1f}"
                 for d in range(0, 360, 5))
    ring = [f'<circle cx="{lx}" cy="{ly}" r="{rr}" fill="none" stroke="{GR}" stroke-opacity=".22" stroke-width="3"/>',
            f'<path d="{tk}" stroke="{GR}" stroke-opacity=".35"/>',
            f'<g class="{A.vis([(t0 + 0.3, t0 + tg)])}"><circle class="{prog}" cx="{lx}" cy="{ly}" r="{rr}" fill="none" stroke="{WH}" stroke-width="3" '
            f'stroke-dasharray="{circ:.1f} {circ:.1f}" transform="rotate(-90 {lx} {ly})"/></g>',
            f'<g class="{A.vis([(t0 + tg, t1)])}"><circle cx="{lx}" cy="{ly}" r="{rr}" fill="none" stroke="{YE}" stroke-width="3"/>'
            f'<circle class="{pulse}" cx="{lx}" cy="{ly}" r="{rr}" fill="none" stroke="{YE}" stroke-width="2"/></g>']
    rnd = random.Random(9)
    for k in range(28):
        a = math.radians(k * 360 / 28 - 90)
        hx, hy = lx + 186 * math.cos(a), ly + 186 * math.sin(a) + 3
        hv = f"{rnd.randint(0, 255):02X}"
        ring.append(txt(hx - 5.4, hy, hv, 9, DG, cw=5.4))
        ring.append(f'<g class="{A.vis([(t0 + 0.3 + (tu - 0.3) * k / 28, t1)])}">{txt(hx - 5.4, hy, hv, 9, YE, cw=5.4)}</g>')
    py_ = ly + rr + 62
    ring.append(f'<g class="{A.vis([(t0 + 0.3, t0 + tg)])}">{txt(lx - 74, py_, "DECRYPTING", 10, WH, cw=7.2)}'
                f'{A.strip(lx + 4, py_, 9, span=(t0 + 0.3, t0 + tu), color=YE)}{A.strip(lx + 10.2, py_, 10, period=0.31, color=YE)}'
                f'{txt(lx + 17, py_, "%", 10, YE, cw=6.2)}</g>')
    snap = A.add([(0, "transform:scale(1)"), (t0 + tg, "transform:scale(1.5)"), (t0 + tg + 0.2, "transform:scale(1)"), (T, "transform:scale(1)")],
                 "cubic-bezier(.2,.7,.3,1)", origin=(lx, py_ - 5))
    ring.append(f'<g class="{A.vis([(t0 + tg, t1)])}"><g class="{snap}">{tag(lx - 96, py_ + 4, "ROOT ACCESS GRANTED", YE, size=12)}</g></g>')
    reveal = A.add([(0, "transform:scaleY(1)"), (t0 + 0.1, "transform:scaleY(1)"), (t0 + 0.6, "transform:scaleY(0)"), (T, "transform:scaleY(0)")],
                   origin=(lx, ay + rows * RH))
    scan = A.add([(0, f"transform:translateY(0px)"), (t0 + 0.1, "transform:translateY(0px)"), (t0 + 0.6, f"transform:translateY({rows * RH:.0f}px)"), (T, f"transform:translateY({rows * RH:.0f}px)")])
    cover = (f'<rect class="{reveal}" x="{ax - 4:.1f}" y="{ay:.1f}" width="{cols * CW + 8:.1f}" height="{rows * RH:.1f}" fill="{BGC}"/>'
             f'<g class="{A.vis([(t0 + 0.1, t0 + 0.6)])}"><rect class="{scan}" x="{ax - 20:.1f}" y="{ay:.1f}" width="{cols * CW + 40:.1f}" height="1.5" fill="{YE}"/></g>')
    s0, s1, lx1, ly0 = 1.25, 0.82, 215.0, 330.0
    m0 = f"transform:translate({CX - lx * s0:.1f}px,{ly0 - ly * s0:.1f}px) scale({s0})"
    m1 = f"transform:translate({lx1 - lx * s1:.1f}px,{ly0 - ly * s1:.1f}px) scale({s1})"
    move = A.add([(0, m0), (t0 + 3.95, m0), (t0 + 4.6, m1), (T, m1)], "cubic-bezier(.6,0,.2,1)")

    px0, py0 = 590, 128
    panel = []
    br = A.add([(0, "transform:scale(1.08);opacity:0"), (t0 + 4.45, "transform:scale(1.08);opacity:0"), (t0 + 4.7, "transform:scale(1);opacity:1"), (T, "transform:scale(1);opacity:1")],
               "cubic-bezier(.2,.7,.3,1)", origin=(px0 + 270, py0 + 130))
    panel.append(f'<g class="{br}"><path d="{corners(px0 - 22, py0 - 30, px0 + 572, py0 + 272, 16)}" stroke="{YE}" stroke-width="2" fill="none"/></g>')
    panel.append(f'<g class="{A.vis([(t0 + 4.6, t1)])}">{tag(px0, py0, "PRIMARY // 42DESTIN", YE, size=11)}'
                 f'{tag(px0 + 436, py0, "CLEARANCE: ROOT", RD, size=9)}</g>')
    title = "SECURITY RESEARCHER · ROOT-ME · CTF PLAYER"
    panel.append(f'<g class="{A.vis([(t0 + 4.75, t1)])}">{txt(px0, py0 + 36, title, 15, WH, extra=" font-weight=\"700\"", cw=10.4)}'
                 f'{A.typer(px0, py0 + 36, len(title), 10.4, t0 + 4.75, 0.5, h=20)}</g>')
    dv = A.add([(0, "stroke-dashoffset:550"), (t0 + 5.2, "stroke-dashoffset:550"), (t0 + 5.5, "stroke-dashoffset:0"), (T, "stroke-dashoffset:0")])
    panel.append(f'<path class="{dv}" d="M{px0} {py0 + 54}H{px0 + 550}" stroke="{GR}" stroke-opacity=".5" stroke-dasharray="550 550"/>')
    rowsx = [("SPECIALTY", "BINARY EXPLOITATION · REVERSE ENGINEERING", WH), ("FOCUS", "MALWARE ANALYSIS · NETWORK FORENSICS", WH),
             ("STACK", "RUST · C · PYTHON · x86-64 ASM", WH), ("TOOLING", "GHIDRA · PWNTOOLS · WIRESHARK · YARA", WH),
             ("STATUS", "ACTIVE · 8/8 SIGNATURES MATCHED", YE)]
    for i, (k, v, col) in enumerate(rowsx):
        y = py0 + 88 + i * 34
        a = t0 + 5.35 + i * 0.3
        panel.append(f'<g class="{A.vis([(a, t1)])}">{txt(px0, y, k, 9.5, GR, cw=6.6)}'
                     f'{txt(px0 + 104, y, v, 11.5, col, extra=" font-weight=\"700\"" if col == YE else "", cw=7.6)}'
                     f'{A.typer(px0, y, int(14 + len(v)), 7.6, a, 0.3, h=17)}'
                     f'<path d="M{px0} {y + 12}H{px0 + 550}" stroke="#1c1c1c"/></g>')

    top.append(f'<g class="{A.vis([(t0, t1)])}">{txt(104, 22, "AUTHORIZATION // CLEARANCE CHECK", 10, GR, cw=7.2)}</g>')
    top.append(f'<g class="{A.vis([(t0 + 0.2, t0 + tg)])}"><g class="blink">{txt(CX - 61, 22, "DECRYPTING TOKEN", 10, WH, cw=7.6)}</g></g>')
    top.append(f'<g class="{A.vis([(t0 + tg, t1)])}"><g class="blink">{txt(CX - 72, 22, "ROOT ACCESS GRANTED", 10, YE, extra=" font-weight=\"700\"", cw=7.6)}</g></g>')
    top.append(f'<g class="{A.vis([(t0, t1)])}">{txt(W - 90, 22, "CAM 13", 10, GR, cw=7.2)}</g>')
    logs = [(t0 + 0.3, "> decrypting clearance token"), (t0 + tg, "> shackle released :: root access granted"), (t0 + 4.8, "> welcome back, 42destin")]
    for k, (a, s) in enumerate(logs):
        b = logs[k + 1][0] if k + 1 < len(logs) else t1
        lw = len(s) * 6.0
        bottom.append(f'<g class="{A.vis([(a, b)])}">{txt(CX - lw / 2, H - 13, s, 10, YE if k else GR, cw=6.0)}'
                      f'{A.typer(CX - lw / 2, H - 13, len(s), 6.0, a, 0.4, BAR, 16)}</g>')
    return f'<g class="{move}">{"".join(ring)}{lock_svg}{cover}</g>' + place("".join(panel), 568, 249, 395, 335, 0.94)





def build():
    A = Anim()
    top, bottom = [], []
    s1 = scene_globe(A, top, bottom)
    s2 = scene_eye(A, top, bottom)
    s3 = scene_lock(A, top, bottom)
    v1, v2, v3 = A.vis([S1]), A.vis([S2]), A.vis([S3])
    rnd = random.Random(5)

    jit = [(0, "transform:none")]
    for gt in GLITCH:
        jit += [(gt, "transform:translate(-8px,1px)"), (gt + 0.05, "transform:translate(7px,-1px)"), (gt + 0.1, "transform:translate(-3px,0)"), (gt + 0.15, "transform:none")]
    jit.append((T, "transform:none"))
    jc = A.add(jit, "step-end")

    fx = []
    pool = "#$%&@*+=?/\\|<>~^01"
    for gt in GLITCH:
        for j in range(3):
            rowsn = []
            for _ in range(6):
                n = rnd.randint(60, 220)
                rowsn.append(txt(rnd.uniform(0, W - n * CW), rnd.uniform(60, H - 50), "".join(rnd.choice(pool) for _ in range(n)),
                                 fill=rnd.choice([WH, GR, "#5f5f5f", YE])))
            fx.append(f'<g class="{A.vis([(gt + j * 0.06, gt + (j + 1) * 0.06)])}">{"".join(rowsn)}</g>')
        tears = "".join(f'<rect x="0" y="{rnd.uniform(50, H - 50):.0f}" width="{W}" height="{rnd.randint(2, 7)}" fill="#fff" fill-opacity=".45"/>' for _ in range(5))
        fx.append(f'<g class="{A.vis([(gt, gt + 0.04), (gt + 0.09, gt + 0.14)])}">{tears}</g>')
        fx.append(f'<g class="{A.vis([(gt + 0.14, gt + 0.19)])}"><rect width="{W}" height="{H}" fill="#fff" fill-opacity=".2"/></g>')

    cascade = []
    for i, x in enumerate([10, 22, W - 34, W - 22]):
        lines = [f"{rnd.randint(0, 255):02X}" for _ in range(72)]
        tsp = "".join(f'<tspan x="{x}" dy="9">{v}</tspan>' for v in lines + lines)
        dur = rnd.uniform(9, 16)
        name = A.uid()
        A.css.append(f".{name}{{animation:{name} {dur:.1f}s linear infinite;animation-delay:-{rnd.uniform(0, dur):.1f}s}}"
                     f"@keyframes {name}{{to{{transform:translateY(-648px)}}}}")
        cascade.append(f'<g class="{name}"><text y="40" font-size="7" fill="#262626">{tsp}</text></g>')
    ec = A.uid()
    A.defs.append(f'<clipPath id="{ec}"><rect x="0" y="40" width="40" height="{H - 76}"/><rect x="{W - 40}" y="40" width="40" height="{H - 76}"/></clipPath>')

    prog = A.add([(0, "transform:scaleX(0)"), (T, "transform:scaleX(1)")], origin=(0, 36))
    clock = A.strip(W - 112.8, 22, 6, period=60) + A.strip(W - 106.6, 22, 10, period=10)
    frm = A.strip(W - 103.4, H - 13, 10, period=4, color=GR) + A.strip(W - 97.2, H - 13, 10, period=0.4, color=GR)
    redact = "".join(f'<rect x="{x}" y="{H - 22}" width="{w}" height="9" fill="#d0d0d0"/>' for x, w in [(52, 40), (96, 26), (126, 54)])
    pal = "".join(f".{k}{{fill:{v}}}" for k, v in PAL.items())
    frame_c = "".join(f'<path d="{d}" stroke="{GR}" stroke-opacity=".5" fill="none"/>' for d in [
        f"M14 54V44H24", f"M{W - 24} 44H{W - 14}V54", f"M14 {H - 54}V{H - 44}H24", f"M{W - 24} {H - 44}H{W - 14}V{H - 54}"])

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{MONO}" font-size="{FS}">
<defs>{"".join(A.defs)}<clipPath id="frame"><rect width="{W}" height="{H}" rx="14"/></clipPath></defs>
<style>{pal}.blink{{animation:blink 1s steps(1,end) infinite}}@keyframes blink{{50%{{opacity:0}}}}{"".join(A.css)}</style>
<g clip-path="url(#frame)">
<rect width="{W}" height="{H}" fill="{BGC}"/>
<g clip-path="url(#{ec})">{"".join(cascade)}</g>
<g class="{jc}"><g class="{v1}">{s1}</g><g class="{v2}">{s2}</g><g class="{v3}">{s3}</g></g>
{frame_c}
{"".join(fx)}
<rect width="{W}" height="36" fill="{BAR}"/>
<line x1="0" x2="{W}" y1="36" y2="36" stroke="#2a2a2a"/>
<rect class="{prog}" x="0" y="35" width="{W}" height="1.5" fill="{YE}" fill-opacity=".75"/>
<rect x="18" y="10" width="74" height="16" fill="{WH}"/>
{txt(25, 22, "FEED 42-D", 10, "#000", extra=' font-weight="700"', cw=6.6)}
{"".join(top)}
<circle class="blink" cx="{W - 196}" cy="18" r="4" fill="{RD}"/>
{txt(W - 186, 22, "REC", 10, WH, cw=7.2)}
{txt(W - 150, 22, "23:59:", 10, WH, cw=6.2)}
{clock}
<rect y="{H - 34}" width="{W}" height="34" fill="{BAR}"/>
<line x1="0" x2="{W}" y1="{H - 34}" y2="{H - 34}" stroke="#2a2a2a"/>
{txt(18, H - 13, "LOC", 10, GR, cw=7.2)}
{redact}
{"".join(bottom)}
{txt(W - 150, H - 13, "FRM 04", 10, GR, cw=7.2)}
{frm}
{txt(W - 84, H - 13, "· 25FPS", 10, GR, cw=7.2)}
</g>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="13" fill="none" stroke="#2e2e2e" stroke-width="2"/>
</svg>
"""
