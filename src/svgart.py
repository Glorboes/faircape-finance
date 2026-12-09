"""Hand-built SVG sailing illustrations for Fair Cape Finance.
Palette is taken from the logo: navy, gold and silver."""
import math, random

NAVY = "#0f2c4a"
NAVY_DEEP = "#0a1d33"
NAVY_INK = "#0d253f"
NAVY_LIGHT = "#1a3f66"
STEEL = "#34597f"
GOLD = "#f2cb70"
GOLD_DARK = "#c99a3c"
SILVER = "#a3a7ab"
SILVER_MID = "#c4c8cc"
SILVER_LIGHT = "#e4e7ea"
WHITE = "#f7f8f9"


def f(n):
    return f"{n:.1f}".rstrip("0").rstrip(".")


# ------------------------------------------------------------------ sprite
def sprite():
    """Shared <symbol> definitions, included once per page."""
    return f'''<svg class="sprite" width="0" height="0" aria-hidden="true" focusable="false">
  <defs>
    <linearGradient id="yacht-main" x1="0" y1="0" x2="1" y2="0.2"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#d4d7da"/></linearGradient>
    <linearGradient id="yacht-jib" x1="1" y1="0" x2="0" y2="0.3"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#c2c6ca"/></linearGradient>
    <linearGradient id="yacht-hull" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{NAVY_LIGHT}"/><stop offset="1" stop-color="{NAVY_DEEP}"/></linearGradient>
    <symbol id="yacht" viewBox="0 0 400 420">
      <path d="M201 22 L48 332" stroke="{SILVER}" stroke-width="1.6"/>
      <path d="M204 22 L352 334" stroke="{SILVER}" stroke-width="1.6"/>
      <path d="M195 58 C170 140 128 236 80 320 L193 316 Z" style="fill:var(--jib,url(#yacht-jib))"/>
      <path d="M195 58 C190 150 192 240 193 316" stroke="{SILVER_MID}" stroke-width="1.2" fill="none"/>
      <path d="M207 26 C263 118 313 220 335 320 L207 320 Z" style="fill:var(--main,url(#yacht-main))"/>
      <g stroke="{SILVER_MID}" stroke-width="1.6" fill="none">
        <path d="M207 96 L259 103"/><path d="M207 160 L291 169"/><path d="M207 224 L312 235"/><path d="M207 280 L326 291"/>
      </g>
      <path d="M207 298 L330 304 L333 315 L207 311 Z" fill="{GOLD}"/>
      <rect x="201" y="18" width="6" height="316" rx="2" fill="{SILVER_MID}"/>
      <rect x="205" y="319" width="136" height="6" rx="3" fill="{NAVY_INK}"/>
      <path class="pennant" d="M204 4 L236 12 L204 20 Z" fill="{GOLD}"/>
      <path d="M148 336 L162 320 L262 320 L274 336 Z" fill="{SILVER_LIGHT}"/>
      <g fill="{NAVY_LIGHT}"><rect x="176" y="325" width="16" height="6" rx="2"/><rect x="200" y="325" width="16" height="6" rx="2"/><rect x="224" y="325" width="16" height="6" rx="2"/></g>
      <path d="M38 328 L364 334 C357 355 340 373 310 380 L108 382 C78 372 54 352 38 328 Z" style="fill:var(--hull,url(#yacht-hull))"/>
      <path d="M38 328 L364 334" stroke="{SILVER_MID}" stroke-width="2.5"/>
      <path d="M62 358 L348 358" stroke="{GOLD}" stroke-width="4.5"/>
      <g stroke="#ffffff" fill="none" stroke-linecap="round" opacity=".85">
        <path d="M24 386 C40 376 58 377 78 388" stroke-width="3"/>
        <path d="M8 396 C26 388 44 390 60 398" stroke-width="2"/>
      </g>
      <g stroke="{SILVER_MID}" stroke-width="2.5" stroke-linecap="round" opacity=".45">
        <path d="M108 398 H300"/><path d="M140 408 H270"/><path d="M176 416 H236"/>
      </g>
    </symbol>
  </defs>
</svg>'''


def yacht(x, y, w, flip=False, cls="", style=""):
    """Place a yacht whose waterline centre sits at (x, y)."""
    h = w * 420 / 400
    inner = f'<use href="#yacht" width="{f(w)}" height="{f(h)}"/>'
    if flip:
        inner = f'<g transform="scale(-1 1)">{inner_offset(w, h, inner)}</g>'
    else:
        inner = inner_offset(w, h, inner)
    s = f' style="{style}"' if style else ""
    g = f'<g{s} transform="translate({f(x)} {f(y)})">{inner}</g>'
    return f'<g class="{cls}">{g}</g>' if cls else g


def inner_offset(w, h, inner):
    return f'<g transform="translate({f(-w / 2)} {f(-h * 0.905)})">{inner}</g>'


# ------------------------------------------------------------------ compass rose
def pol(r, deg):
    a = math.radians(deg - 90)
    return r * math.cos(a), r * math.sin(a)


def compass_rose(cls="rose", light=WHITE, dark=SILVER, line=SILVER_MID, letters=NAVY_INK, label="none"):
    parts = []
    parts.append(f'<circle r="252" fill="none" stroke="{line}" stroke-width="2"/>')
    parts.append(f'<circle r="236" fill="none" stroke="{line}" stroke-width="1"/>')
    parts.append(f'<circle r="150" fill="none" stroke="{line}" stroke-width="1" stroke-dasharray="3 7"/>')
    parts.append(f'<circle r="70" fill="none" stroke="{line}" stroke-width="1"/>')
    ticks = []
    for d in range(0, 360, 5):
        r1 = 236 if d % 90 == 0 else 240 if d % 15 == 0 else 245
        x1, y1 = pol(r1, d)
        x2, y2 = pol(252, d)
        ticks.append(f"M{f(x1)} {f(y1)}L{f(x2)} {f(y2)}")
    parts.append(f'<path d="{"".join(ticks)}" stroke="{line}" stroke-width="1.5"/>')

    def point(angle, length, side_r, lf, df):
        tx, ty = pol(length, angle)
        lx, ly = pol(side_r, angle - 22.5)
        rx, ry = pol(side_r, angle + 22.5)
        return (f'<path d="M0 0L{f(tx)} {f(ty)}L{f(lx)} {f(ly)}Z" fill="{lf}"/>'
                f'<path d="M0 0L{f(tx)} {f(ty)}L{f(rx)} {f(ry)}Z" fill="{df}"/>')

    for k in range(8):
        parts.append(point(22.5 + 45 * k, 112, 22, light, dark))
    for k in range(4):
        parts.append(point(45 + 90 * k, 165, 30, light, dark))
    for k in range(4):
        a = 90 * k
        if k == 0:
            parts.append(point(a, 228, 40, GOLD, GOLD_DARK))
        else:
            parts.append(point(a, 228, 40, light, dark))
    parts.append(f'<circle r="13" fill="{GOLD}"/><circle r="5" fill="{NAVY_INK}"/>')
    for letter, d in (("N", 0), ("E", 90), ("S", 180), ("W", 270)):
        x, y = pol(276, d)
        parts.append(f'<text x="{f(x)}" y="{f(y + 11)}" text-anchor="middle" font-family="Fraunces, Georgia, serif" font-size="32" fill="{letters}">{letter}</text>')
    return (f'<svg class="{cls}" viewBox="-300 -300 600 600" aria-hidden="true" focusable="false">'
            f'<g class="rose-spin">{"".join(parts)}</g></svg>')


# ------------------------------------------------------------------ lighthouse
def lighthouse(uid, x, y, s=1.0, beam=True):
    """Lighthouse whose base centre sits at (x, y); local box 100 wide x 200 tall."""
    def lx(yy):  # tower left edge at height yy
        return 32 + (200 - yy) / 150 * 8
    stripes = ""
    for (a, b) in ((70, 96), (124, 150), (176, 200)):
        stripes += (f'<path d="M{f(lx(a))} {a}L{f(100 - lx(a))} {a}L{f(100 - lx(b))} {b}L{f(lx(b))} {b}Z" fill="{NAVY_INK}"/>')
    beams = ""
    if beam:
        beams = (f'<g class="lh-beam" style="transform-origin:50px 35px">'
                 f'<path d="M50 35 L-420 -30 L-420 100 Z" fill="url(#{uid}-beam)"/>'
                 f'<path d="M50 35 L520 -30 L520 100 Z" fill="url(#{uid}-beam2)"/></g>')
    return f'''<g transform="translate({f(x - 50 * s)} {f(y - 200 * s)}) scale({s})">
  <defs>
    <linearGradient id="{uid}-beam" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="{GOLD}" stop-opacity=".55"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></linearGradient>
    <linearGradient id="{uid}-beam2" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{GOLD}" stop-opacity=".35"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></linearGradient>
    <radialGradient id="{uid}-glow"><stop offset="0" stop-color="{GOLD}" stop-opacity=".9"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient>
  </defs>
  {beams}
  <circle cx="50" cy="35" r="34" fill="url(#{uid}-glow)"/>
  <path d="M32 200 L40 50 L60 50 L68 200 Z" fill="{WHITE}"/>
  <path d="M50 50 L60 50 L68 200 L50 200 Z" fill="{SILVER_MID}" opacity=".55"/>
  {stripes}
  <rect x="47" y="182" width="7" height="18" rx="3" fill="{GOLD}"/>
  <rect x="33" y="46" width="34" height="6" rx="1" fill="{NAVY_INK}"/>
  <path d="M35 46 V40 M42 46 V40 M50 46 V40 M58 46 V40 M65 46 V40 M34 40 H66" stroke="{NAVY_INK}" stroke-width="1.5"/>
  <rect x="41" y="24" width="18" height="16" fill="{GOLD}"/>
  <path d="M41 24 H59 M47 24 V40 M53 24 V40" stroke="{NAVY_INK}" stroke-width="1.2"/>
  <path d="M37 25 L50 11 L63 25 Z" fill="{NAVY_INK}"/>
  <path d="M50 11 V4" stroke="{NAVY_INK}" stroke-width="2"/><circle cx="50" cy="3" r="2.5" fill="{GOLD}"/>
  <path d="M-30 200 C-18 184 4 182 20 190 C34 178 66 178 82 190 C98 180 122 184 134 200 Z" fill="{NAVY_DEEP}"/>
  <path d="M-10 200 C0 192 14 190 24 196 C40 188 60 190 70 198 Z" fill="{NAVY_LIGHT}"/>
</g>'''


# ------------------------------------------------------------------ waves
def wave_path(width, y, amp, period, phase=0.0, bottom=None):
    pts = [f"M0 {f(y)}"]
    n = int(width / (period / 2)) + 2
    x = -phase
    pts = [f"M{f(x)} {f(y)}"]
    up = True
    for _ in range(n):
        cx = x + period / 4
        nx = x + period / 2
        cy = y - amp if up else y + amp
        pts.append(f"Q{f(cx)} {f(cy)} {f(nx)} {f(y)}")
        x = nx
        up = not up
    if bottom is not None:
        pts.append(f"L{f(x)} {f(bottom)}L{f(-phase)} {f(bottom)}Z")
    return "".join(pts)


# ------------------------------------------------------------------ intro scene
def intro_scene():
    seas = ""
    for i, (y, amp, col, dur) in enumerate(((0, 10, NAVY_LIGHT, 14), (26, 12, NAVY, 18), (60, 16, "#0c2440", 24), (110, 18, NAVY_DEEP, 30), (170, 20, "#081829", 36))):
        seas += (f'<svg class="intro-sea intro-sea-{i}" viewBox="0 0 2880 300" preserveAspectRatio="none" style="top:{y}px;animation-duration:{dur}s" focusable="false">'
                 f'<path d="{wave_path(2880, 20, amp, 360, 0, 300)}" fill="{col}"/></svg>')
    glints = "".join(
        f'<span style="top:{12 + i * 16}px;width:{140 - i * 26}px;animation-delay:{i * .4}s"></span>' for i in range(5))
    return f'''<div class="intro-art" aria-hidden="true">
      <div class="intro-sun"></div>
      <div class="intro-horizon"></div>
      <div class="intro-seas">{seas}<div class="intro-glint">{glints}</div></div>
      <svg class="intro-boat" viewBox="0 0 400 420" focusable="false"><use href="#yacht" width="400" height="420"/></svg>
    </div>'''


# ------------------------------------------------------------------ nautical chart (voyage)
COURSE = "M150 288 C240 270 300 150 420 168 S640 318 760 292 S960 120 1080 150"
WAYPOINTS = [(150, 288, "Cast off", 236, 330), (420, 168, "Read the chart", 420, 122),
             (760, 292, "Set the sails", 760, 352), (1080, 150, "Hold the course", 1080, 210)]


def chart():
    rnd = random.Random(7)
    border = []
    W, H = 1200, 440
    for i, x in enumerate(range(0, W, 40)):
        c = NAVY_INK if i % 2 == 0 else "#ffffff"
        border.append(f'<rect x="{x}" y="0" width="40" height="8" fill="{c}"/><rect x="{x}" y="{H - 8}" width="40" height="8" fill="{c}"/>')
    for i, y in enumerate(range(0, H, 40)):
        c = NAVY_INK if i % 2 == 0 else "#ffffff"
        border.append(f'<rect x="0" y="{y}" width="8" height="40" fill="{c}"/><rect x="{W - 8}" y="{y}" width="8" height="40" fill="{c}"/>')
    grid = "".join(f'<path d="M{x} 8V{H - 8}"/>' for x in range(200, W, 200)) + \
        "".join(f'<path d="M8 {y}H{W - 8}"/>' for y in range(110, H, 110))
    soundings = []
    spots = [(260, 80), (300, 60), (520, 70), (560, 230), (640, 120), (870, 380), (930, 230), (980, 330),
             (1140, 260), (300, 380), (470, 300), (690, 390), (860, 90), (1150, 60), (220, 160), (600, 360)]
    for (x, y) in spots:
        soundings.append(f'<text x="{x}" y="{y}">{rnd.choice([8, 11, 14, 17, 19, 22, 26, 31, 35, 42])}</text>')
    land = ("M8 432 L8 318 C40 310 70 330 104 348 C140 366 170 402 236 410 C300 418 336 426 364 432 Z")
    land2 = "M8 432 L8 340 C44 334 74 352 104 370 C140 390 180 418 236 424 C270 428 300 430 316 432 Z"
    island = "M620 70 C640 40 700 30 748 46 C790 60 800 90 770 106 C730 124 660 116 632 100 C616 92 612 82 620 70 Z"
    contours = ("M8 296 C60 286 96 312 128 330 C170 352 200 388 260 394 C330 400 380 412 420 432",
                "M8 270 C70 260 118 292 152 312 C200 338 236 372 290 378 C360 386 420 400 470 432",
                "M600 64 C620 26 700 14 756 32 C808 50 822 96 780 118 C730 140 650 134 616 112 C596 100 592 80 600 64",
                "M580 60 C600 8 708 -4 768 20 C830 44 848 104 790 132 C732 158 640 152 600 126 C574 108 570 80 580 60")
    rose = compass_rose(cls="chart-rose", light="#ffffff", dark=SILVER, line=SILVER, letters=NAVY_INK)
    wp = ""
    for i, (x, y, label, lx_, ly_) in enumerate(WAYPOINTS, 1):
        wp += (f'<g class="waypoint"><circle cx="{x}" cy="{y}" r="24" fill="{NAVY_INK}" stroke="{GOLD}" stroke-width="3"/>'
               f'<text x="{x}" y="{y + 8}" text-anchor="middle" class="wp-num">{i}</text>'
               f'<text x="{lx_}" y="{ly_}" text-anchor="middle" class="wp-label">{label}</text></g>')
    return f'''<div class="chart-wrap reveal" aria-hidden="true">
  <svg class="chart" viewBox="0 0 1200 440" focusable="false">
    <rect width="1200" height="440" fill="#f3f5f7"/>
    <g stroke="#dde1e6" stroke-width="1" fill="none">{grid}</g>
    <g fill="none" stroke="{SILVER_MID}" stroke-width="1.4" stroke-dasharray="6 6">{"".join(f'<path d="{c}"/>' for c in contours)}</g>
    <g class="soundings">{"".join(soundings)}</g>
    <path d="{land}" fill="{SILVER_LIGHT}" stroke="{SILVER}" stroke-width="2"/>
    <path d="{land2}" fill="#d6dade"/>
    <path d="{island}" fill="{SILVER_LIGHT}" stroke="{SILVER}" stroke-width="2"/>
    <g transform="translate(118 404)">{lighthouse("chartlh", 0, 0, 0.32, beam=False)}</g>
    <g class="cartouche"><rect x="840" y="300" width="230" height="96" fill="#ffffff" stroke="{NAVY_INK}" stroke-width="2"/>
      <rect x="846" y="306" width="218" height="84" fill="none" stroke="{NAVY_INK}" stroke-width="1"/>
      <text x="955" y="336" text-anchor="middle" class="cart-small">FAIR CAPE FINANCE</text>
      <text x="955" y="368" text-anchor="middle" class="cart-title">The Voyage</text>
      <text x="955" y="386" text-anchor="middle" class="cart-small">A CHART FOR THE YEARS AHEAD</text></g>
    <g transform="translate(1124 352) scale(.16)">{rose.replace('<svg class="chart-rose" viewBox="-300 -300 600 600" aria-hidden="true" focusable="false">', '<g>').replace('</svg>', '</g>')}</g>
    <path d="{COURSE}" fill="none" stroke="{SILVER}" stroke-width="3" stroke-dasharray="10 10"/>
    <path id="course-progress" d="{COURSE}" fill="none" stroke="{NAVY_INK}" stroke-width="4" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="0"/>
    {wp}
    <g id="chart-boat" transform="translate(1080 150)"><g transform="scale(-1 1)"><g transform="translate(-40 -76)"><use href="#yacht" width="80" height="84"/></g></g></g>
    {"".join(border)}
  </svg>
</div>'''


# ------------------------------------------------------------------ Table Mountain panorama
def panorama():
    back = ("M0 430 L0 336 C70 320 150 280 214 226 L262 172 L292 214 C324 184 352 160 382 152 "
            "L600 148 L822 154 C842 204 862 262 902 300 C958 292 998 252 1028 216 C1044 198 1060 198 1076 220 "
            "C1100 262 1122 300 1162 318 C1232 330 1322 360 1440 378 L1440 430 Z")
    mid = ("M0 430 L0 384 C140 360 260 330 380 334 C470 338 520 360 620 352 C760 340 860 318 940 336 "
           "C1040 356 1160 360 1260 372 C1340 380 1400 388 1440 392 L1440 430 Z")
    cloud = ("M370 158 C378 132 430 124 470 132 C520 116 600 122 650 128 C722 120 792 134 830 152 "
             "C840 174 830 198 815 208 C803 190 788 186 774 198 C762 180 742 176 730 192 C714 176 692 178 682 194 "
             "C664 172 640 176 628 190 C606 170 580 174 570 188 C550 168 520 170 508 186 C490 166 460 170 450 184 "
             "C430 166 402 168 392 182 C380 178 368 170 370 158 Z")
    lights = ""
    rnd = random.Random(3)
    for _ in range(70):
        x = rnd.uniform(120, 1300)
        yy = rnd.uniform(392, 424)
        lights += f'<circle cx="{f(x)}" cy="{f(yy)}" r="{f(rnd.uniform(1, 2.2))}"/>'
    shimmer = "".join(
        f'<rect class="shimmer" x="{f(1180 - w / 2)}" y="{f(446 + i * 13)}" width="{f(w)}" height="3" rx="1.5" style="animation-delay:{f(i * .35)}s"/>'
        for i, w in enumerate((170, 140, 110, 90, 66, 44)))
    sea_lines = "".join(
        f'<path d="{wave_path(1440, 452 + i * 18, 2 + i * .6, 180 + i * 40, i * 30)}"/>' for i in range(5))
    return f'''<div class="panorama" aria-hidden="true">
  <svg viewBox="0 0 1440 560" preserveAspectRatio="xMidYMax slice" focusable="false">
    <defs>
      <radialGradient id="pano-sun-glow"><stop offset="0" stop-color="{GOLD}" stop-opacity=".55"/><stop offset=".5" stop-color="{GOLD}" stop-opacity=".12"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient>
      <linearGradient id="pano-sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{NAVY_LIGHT}"/><stop offset="1" stop-color="{NAVY_DEEP}"/></linearGradient>
      <linearGradient id="pano-back" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{STEEL}"/><stop offset="1" stop-color="{NAVY_LIGHT}"/></linearGradient>
      <filter id="pano-soft" x="-10%" y="-40%" width="120%" height="180%"><feGaussianBlur stdDeviation="3"/></filter>
    </defs>
    <circle cx="1180" cy="300" r="240" fill="url(#pano-sun-glow)"/>
    <circle cx="1180" cy="300" r="78" fill="{GOLD}"/>
    <circle cx="1180" cy="300" r="96" fill="none" stroke="{GOLD}" stroke-width="3" opacity=".5"/>
    <g fill="{SILVER_LIGHT}" opacity=".18"><rect x="560" y="70" width="260" height="6" rx="3"/><rect x="620" y="86" width="180" height="4" rx="2"/><rect x="960" y="150" width="300" height="5" rx="2.5"/><rect x="1030" y="166" width="190" height="4" rx="2"/></g>
    <path d="{back}" fill="url(#pano-back)"/>
    <path d="{back}" fill="none" stroke="#5f84ab" stroke-width="2.5" opacity=".7"/>
    <g transform="matrix(1 0 0 .62 0 52)"><path class="tablecloth" d="{cloud}" fill="#e4e7ea" opacity=".78" filter="url(#pano-soft)"/></g>
    <path d="{mid}" fill="{NAVY}"/>
    <g fill="{GOLD}" opacity=".7">{lights}</g>
    <rect x="0" y="430" width="1440" height="130" fill="url(#pano-sea)"/>
    <path d="M0 430 H1440" stroke="{SILVER_MID}" stroke-width="1.5" opacity=".5"/>
    <g fill="{GOLD}">{shimmer}</g>
    <g fill="none" stroke="{SILVER_MID}" stroke-width="1.2" opacity=".25">{sea_lines}</g>
    {yacht(330, 470, 70, style="--hull:#f7f8f9")}
    {yacht(760, 512, 120, flip=True, cls="pano-drift", style="--hull:#f7f8f9")}
    {yacht(1020, 458, 46, style="--hull:#f7f8f9")}
  </svg>
</div>'''


# ------------------------------------------------------------------ card vignettes
def vignette(kind, key=""):
    uid = f"vg-{kind}{key}"
    defs = (f'<linearGradient id="{uid}-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{NAVY_DEEP}"/>'
            f'<stop offset="1" stop-color="{STEEL if kind == "horizon" else NAVY_LIGHT}"/></linearGradient>'
            f'<linearGradient id="{uid}-sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{NAVY}"/><stop offset="1" stop-color="{NAVY_DEEP}"/></linearGradient>')
    sky = f'<rect width="480" height="220" fill="url(#{uid}-sky)"/>'
    sea = f'<rect y="150" width="480" height="70" fill="url(#{uid}-sea)"/>'
    lines = "".join(f'<path d="{wave_path(480, 166 + i * 16, 2, 120 + i * 30, i * 20)}"/>' for i in range(3))
    sealines = f'<g fill="none" stroke="{SILVER_MID}" stroke-width="1.2" opacity=".3">{lines}</g>'
    stars = "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in
                    ((40, 30, 1.4), (90, 60, 1), (150, 24, 1.2), (210, 48, .9), (300, 30, 1.3), (250, 80, 1), (60, 96, .9), (180, 100, 1.1)))
    if kind == "harbour":
        body = (f'<g fill="#ffffff" opacity=".5">{stars}</g>'
                f'{lighthouse(uid, 400, 160, 0.62)}'
                f'{sea}{sealines}'
                f'<path d="M0 150 H140 V160 H0 Z" fill="{NAVY_INK}"/><g fill="{NAVY_INK}"><rect x="20" y="146" width="6" height="18"/><rect x="70" y="146" width="6" height="18"/><rect x="120" y="146" width="6" height="18"/></g>'
                f'{yacht(210, 162, 92, style="--hull:#f7f8f9")}'
                f'<path d="M232 162 C238 180 230 196 244 206" stroke="{SILVER}" stroke-width="1.2" fill="none" stroke-dasharray="3 3"/>')
    elif kind == "horizon":
        shimmer = "".join(f'<rect x="{f(330 - w / 2)}" y="{f(158 + i * 10)}" width="{w}" height="2.5" rx="1.2" fill="{GOLD}" opacity="{f(.8 - i * .14)}"/>'
                          for i, w in enumerate((120, 96, 70, 50, 30)))
        body = (f'<circle cx="330" cy="150" r="110" fill="{GOLD}" opacity=".12"/>'
                f'<circle cx="330" cy="150" r="58" fill="{GOLD}"/>'
                f'<circle cx="330" cy="150" r="72" fill="none" stroke="{GOLD}" stroke-width="2" opacity=".5"/>'
                f'{sea}<path d="M0 150 H480" stroke="{GOLD}" stroke-width="1.5" opacity=".7"/>{shimmer}{sealines}'
                f'{yacht(130, 172, 96, flip=True, cls="vg-bob", style="--hull:#f7f8f9")}')
    elif kind == "tide":
        bands = ""
        for i, (y, op) in enumerate(((150, .35), (124, .45), (98, .6))):
            bands += f'<path class="tide-band tide-{i}" d="{wave_path(560, y, 5, 140, i * 30, 220)}" fill="{STEEL}" opacity="{op}"/>'
        marks = "".join(f'<path d="M60 {y} H78" stroke="{GOLD}" stroke-width="2"/><text x="84" y="{y + 5}" class="vg-mark">{n}</text>'
                        for n, y in zip((1, 2, 3, 4, 5), (186, 156, 126, 96, 66)))
        body = (f'<g fill="#ffffff" opacity=".45">{stars}</g>'
                f'<rect x="44" y="40" width="16" height="180" fill="{SILVER}"/><rect x="44" y="40" width="5" height="180" fill="{SILVER_LIGHT}"/>'
                f'{marks}{bands}'
                f'<g class="tide-boat">{yacht(300, 100, 100, flip=True, style="--hull:#f7f8f9")}</g>'
                f'<path d="M0 220 H480" stroke="{NAVY_DEEP}" stroke-width="2"/>')
    elif kind == "invest":
        bars = "".join(f'<rect x="{x}" y="{y}" width="34" height="{150 - y}" rx="3" fill="{SILVER_MID}" opacity="{op}"/>'
                       for x, y, op in ((40, 128, .18), (96, 112, .22), (152, 100, .26), (208, 84, .3), (264, 70, .34), (320, 52, .38), (376, 38, .42)))
        line_pts = [(57, 118), (113, 104), (169, 96), (225, 74), (281, 64), (337, 44), (393, 30)]
        poly = " ".join(f"{x},{y}" for x, y in line_pts)
        dots = "".join(f'<circle cx="{x}" cy="{y}" r="4.5" fill="{GOLD}"/>' for x, y in line_pts)
        body = (f'<g stroke="{SILVER_MID}" stroke-width="1" opacity=".18">' + "".join(f'<path d="M0 {y} H480"/>' for y in (40, 70, 100, 130)) + '</g>'
                f'{bars}'
                f'<polyline points="{poly}" fill="none" stroke="{GOLD}" stroke-width="3.5" stroke-linejoin="round" class="vg-draw"/>{dots}'
                f'{sea}{sealines}'
                f'{yacht(150, 168, 92, flip=True, cls="vg-bob", style="--hull:#f7f8f9")}'
                f'{yacht(400, 160, 44, flip=True, style="--hull:#f7f8f9")}')
    elif kind == "tax":
        wind = "".join(
            f'<path class="wind wind-{i}" d="M{-20 + i * 6} {y} C 60 {y - 14}, 120 {y + 14}, 200 {y} S 300 {y - 10}, {330 - i * 20} {y - 4}" fill="none" stroke="#ffffff" stroke-width="2" stroke-linecap="round" stroke-dasharray="60 400" opacity=".55"/>'
            for i, y in enumerate((52, 78, 104, 130)))
        body = (f'<circle cx="390" cy="74" r="96" fill="{GOLD}" opacity=".10"/>'
                f'<circle cx="390" cy="74" r="48" fill="{GOLD}"/>'
                f'<circle cx="390" cy="74" r="39" fill="none" stroke="{GOLD_DARK}" stroke-width="3"/>'
                f'<text x="390" y="92" text-anchor="middle" font-family="Fraunces, Georgia, serif" font-size="48" font-weight="600" fill="{NAVY_INK}">R</text>'
                f'{sea}{sealines}{wind}'
                f'{yacht(240, 170, 120, flip=True, cls="vg-bob", style="--hull:#f7f8f9")}')
    elif kind == "squall":
        rain = "".join(f'<path d="M{x} {y} l-10 26" />' for x, y in
                       ((40, 96), (66, 110), (92, 92), (118, 116), (144, 98), (170, 112), (196, 94), (222, 108), (54, 132), (106, 138), (158, 130), (210, 136)))
        rays = "".join(f'<path d="M392 40 L{f(392 + 260 * math.cos(math.radians(a)))} {f(40 + 260 * math.sin(math.radians(a)))}" />' for a in (100, 118, 136, 154))
        body = (f'<g stroke="{GOLD}" stroke-width="18" opacity=".10">{rays}</g>'
                f'<circle cx="392" cy="40" r="34" fill="{GOLD}" opacity=".9"/>'
                f'<g fill="{SILVER}" opacity=".95"><ellipse cx="80" cy="70" rx="70" ry="30"/><ellipse cx="150" cy="58" rx="62" ry="34"/><ellipse cx="220" cy="76" rx="58" ry="26"/><rect x="20" y="70" width="250" height="26" rx="13"/></g>'
                f'<g fill="{SILVER_MID}" opacity=".9"><ellipse cx="120" cy="80" rx="80" ry="22"/></g>'
                f'<g stroke="{SILVER_LIGHT}" stroke-width="2" stroke-linecap="round" opacity=".7">{rain}</g>'
                f'{sea}{sealines}'
                f'<g transform="rotate(-9 300 168)">{yacht(300, 168, 104, flip=True, cls="vg-bob", style="--hull:#f7f8f9")}</g>'
                f'<path d="M250 176 C 270 170 290 182 330 172" stroke="{WHITE}" stroke-width="2" fill="none" opacity=".6"/>')
    elif kind == "offshore":
        merid = "".join(f'<ellipse cx="370" cy="96" rx="{rx}" ry="62" />' for rx in (18, 40, 62))
        paral = "".join(f'<path d="M{f(370 - w)} {y} H{f(370 + w)}" />' for y, w in ((60, 46), (96, 62), (132, 46)))
        body = (f'<g fill="#ffffff" opacity=".45">{stars}</g>'
                f'<circle cx="370" cy="96" r="62" fill="{STEEL}"/>'
                f'<g fill="none" stroke="{SILVER_MID}" stroke-width="1.4" opacity=".7">{merid}{paral}</g>'
                f'<circle cx="370" cy="96" r="62" fill="none" stroke="{SILVER_LIGHT}" stroke-width="2"/>'
                f'<circle cx="104" cy="92" r="46" fill="{GOLD}"/>'
                f'<circle cx="104" cy="92" r="37" fill="none" stroke="{GOLD_DARK}" stroke-width="3"/>'
                f'<text x="104" y="110" text-anchor="middle" font-family="Fraunces, Georgia, serif" font-size="46" font-weight="600" fill="{NAVY_INK}">R</text>'
                f'<path d="M156 96 C 210 40, 260 40, 304 86" stroke="{SILVER_LIGHT}" stroke-width="2.5" fill="none" stroke-dasharray="6 7"/>'
                f'{sea}{sealines}'
                f'{yacht(236, 168, 96, cls="vg-bob", style="--hull:#f7f8f9")}')
    elif kind == "rocks":
        body = (f'<g fill="#ffffff" opacity=".45">{stars}</g>'
                f'{lighthouse(uid, 120, 150, 0.7)}'
                f'{sea}{sealines}'
                f'<path d="M40 162 L70 132 L98 150 L126 124 L170 160 L190 150 L214 170 Z" fill="{NAVY_INK}"/>'
                f'<path d="M70 132 L84 146 L98 150 L126 124 L132 140" fill="none" stroke="{STEEL}" stroke-width="2"/>'
                f'<path d="M240 176 L256 160 L272 172 L280 166 L296 180 Z" fill="{NAVY_INK}"/>'
                f'<g stroke="{WHITE}" stroke-width="2" fill="none" opacity=".55"><path d="M34 166 q12 -6 24 0"/><path d="M200 170 q12 -6 24 0"/><path d="M236 180 q10 -5 20 0"/></g>'
                f'{yacht(390, 172, 92, flip=True, cls="vg-bob", style="--hull:#f7f8f9")}')
    elif kind == "pots":
        def jar(cx, base, w, h, coins, label):
            l, r, top = cx - w / 2, cx + w / 2, base - h
            neck = w * .32
            body = (f'M{f(cx - neck)} {f(top)} V{f(top + 12)} C{f(l)} {f(top + 22)} {f(l)} {f(top + 34)} {f(l)} {f(top + 44)} '
                    f'V{f(base - 14)} Q{f(l)} {f(base)} {f(l + 14)} {f(base)} H{f(r - 14)} Q{f(r)} {f(base)} {f(r)} {f(base - 14)} '
                    f'V{f(top + 44)} C{f(r)} {f(top + 34)} {f(r)} {f(top + 22)} {f(cx + neck)} {f(top + 12)} V{f(top)} Z')
            stack = "".join(f'<ellipse cx="{f(cx + (6 if i % 2 else -6) * (w / 120))}" cy="{f(base - 10 - i * 9)}" rx="{f(w * .36)}" ry="6" fill="{GOLD}" stroke="{GOLD_DARK}" stroke-width="1.5"/>'
                            for i in range(coins))
            return (f'<path d="{body}" fill="{STEEL}" opacity=".55"/>{stack}'
                    f'<path d="{body}" fill="none" stroke="{SILVER_LIGHT}" stroke-width="2.5"/>'
                    f'<rect x="{f(cx - neck - 5)}" y="{f(top - 10)}" width="{f(2 * neck + 10)}" height="12" rx="3" fill="{SILVER}"/>'
                    f'<path d="M{f(l + 12)} {f(top + 50)} V{f(base - 24)}" stroke="#ffffff" stroke-width="3" stroke-linecap="round" opacity=".35"/>'
                    f'<text x="{f(cx)}" y="{f(base + 30)}" text-anchor="middle" class="vg-hand vg-light">{label}</text>')
        body = (f'<g fill="#ffffff" opacity=".45">{stars}</g>'
                f'{jar(110, 150, 76, 84, 4, "Savings")}'
                f'{jar(360, 150, 118, 126, 11, "Retirement")}'
                f'{sea}{sealines}'
                f'{yacht(236, 172, 74, flip=True, cls="vg-bob", style="--hull:#f7f8f9")}')
        body = body.replace(f'{sea}{sealines}', '', 1)
        body = f'{sea}{sealines}' + body
    else:  # logbook
        lines_l = "".join(f'<path d="M86 {y} H222" />' for y in range(78, 186, 16))
        body = (f'<rect width="480" height="220" fill="url(#{uid}-sky)"/>'
                f'<g transform="rotate(-4 240 120)">'
                f'<path d="M70 50 C130 40 200 44 236 58 L236 204 C200 190 130 186 70 196 Z" fill="{WHITE}"/>'
                f'<path d="M244 58 C280 44 350 40 410 50 L410 196 C350 186 280 190 244 204 Z" fill="#ffffff"/>'
                f'<path d="M236 58 L244 58 L244 204 L236 204 Z" fill="{SILVER}"/>'
                f'<g stroke="{SILVER_MID}" stroke-width="1.4">{lines_l}</g>'
                f'<path d="M262 160 C300 120 330 150 360 110 S392 84 398 80" fill="none" stroke="{NAVY_INK}" stroke-width="2.5" stroke-dasharray="7 6"/>'
                f'<circle cx="262" cy="160" r="5" fill="{GOLD}"/><circle cx="398" cy="80" r="5" fill="{GOLD}"/>'
                f'<text x="96" y="74" class="vg-hand">Goals</text>'
                f'<path d="M200 42 L214 42 L214 96 L207 88 L200 96 Z" fill="{GOLD}"/>'
                f'</g>'
                f'<g transform="translate(372 160) rotate(30)"><rect x="-4" y="-70" width="8" height="120" rx="3" fill="{GOLD}"/><path d="M-4 50 L0 66 L4 50 Z" fill="{NAVY_INK}"/><rect x="-4" y="-70" width="8" height="14" fill="{SILVER}"/></g>')
    return (f'<svg class="port-art" viewBox="0 0 480 220" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">'
            f'<defs>{defs}</defs>{sky}{body}</svg>')


# ------------------------------------------------------------------ inner page hero art
def hero_art(kind):
    if kind == "rose":
        return f'<div class="hero-art hero-art-rose" aria-hidden="true">{compass_rose(cls="rose-big", light="#ffffff", dark=SILVER, line=SILVER_MID, letters=SILVER_LIGHT)}</div>'
    if kind == "lighthouse":
        return (f'<div class="hero-art" aria-hidden="true"><svg viewBox="0 0 420 440" focusable="false">'
                f'<circle cx="250" cy="150" r="130" fill="{GOLD}" opacity=".08"/>'
                f'{lighthouse("herolh", 250, 392, 1.75)}'
                f'<g fill="none" stroke="{SILVER_MID}" stroke-width="2" opacity=".35"><path d="{wave_path(420, 408, 4, 90)}"/><path d="{wave_path(420, 424, 3, 120, 30)}"/></g>'
                f'</svg></div>')
    return (f'<div class="hero-art" aria-hidden="true"><svg viewBox="0 0 420 440" focusable="false">'
            f'<defs><radialGradient id="hero-sun"><stop offset="0" stop-color="{GOLD}" stop-opacity=".35"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient></defs>'
            f'<circle cx="210" cy="230" r="200" fill="url(#hero-sun)"/>'
            f'<circle cx="210" cy="230" r="150" fill="none" stroke="{GOLD}" stroke-width="7"/>'
            f'<circle cx="210" cy="230" r="134" fill="none" stroke="{GOLD}" stroke-width="1.5" opacity=".5"/>'
            f'<g class="hero-boat">{yacht(210, 372, 300)}</g>'
            f'<g fill="none" stroke="{SILVER_MID}" stroke-width="2" opacity=".35"><path d="{wave_path(420, 404, 4, 90)}"/><path d="{wave_path(420, 420, 3, 120, 30)}"/></g>'
            f'</svg></div>')


def footer_boat():
    return ('<div class="footer-boat" aria-hidden="true"><svg viewBox="0 0 400 420" focusable="false">'
            '<use href="#yacht" width="400" height="420"/></svg></div>')


def statement_art():
    return (f'<div class="statement-art reveal" aria-hidden="true"><svg viewBox="0 0 420 440" focusable="false">'
            f'<defs><radialGradient id="st-sun"><stop offset="0" stop-color="{GOLD}" stop-opacity=".45"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient>'
            f'<clipPath id="st-clip"><circle cx="210" cy="220" r="196"/></clipPath></defs>'
            f'<circle cx="210" cy="220" r="196" fill="{NAVY}"/>'
            f'<g clip-path="url(#st-clip)"><circle cx="210" cy="300" r="150" fill="url(#st-sun)"/>'
            f'<circle cx="210" cy="300" r="92" fill="{GOLD}" opacity=".95"/>'
            f'<rect x="0" y="372" width="420" height="80" fill="{NAVY_DEEP}"/>'
            f'<path d="M0 372 H420" stroke="{GOLD}" stroke-width="2"/>'
            f'<g fill="{GOLD}">' + "".join(f'<rect x="{f(210 - w / 2)}" y="{f(384 + i * 11)}" width="{w}" height="3" rx="1.5" opacity="{f(.9 - i * .2)}"/>' for i, w in enumerate((120, 90, 60, 34))) + '</g>'
            f'<g class="hero-boat">{yacht(196, 378, 250, style="--hull:#f7f8f9")}</g></g>'
            f'<circle cx="210" cy="220" r="196" fill="none" stroke="{GOLD}" stroke-width="9"/>'
            f'<circle cx="210" cy="220" r="210" fill="none" stroke="{SILVER_MID}" stroke-width="1.5"/>'
            f'</svg></div>')


def cta_art():
    return (f'<div class="cta-art" aria-hidden="true"><svg viewBox="0 0 460 440" focusable="false">'
            f'<circle cx="250" cy="170" r="150" fill="{GOLD}" opacity=".07"/>'
            f'{lighthouse("ctalh", 300, 380, 1.6)}'
            f'{yacht(110, 392, 120, flip=True, cls="vg-bob", style="--hull:#f7f8f9")}'
            f'<g fill="none" stroke="{SILVER_MID}" stroke-width="2" opacity=".35"><path d="{wave_path(460, 396, 4, 90)}"/><path d="{wave_path(460, 414, 3, 120, 30)}"/><path d="{wave_path(460, 430, 2, 150, 60)}"/></g>'
            f'</svg></div>')
