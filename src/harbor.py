"""Keelung skyline, outer shipping lane and waterfront illustrations."""
from random import Random

import config as cfg
from city import districts
from printwork import text


def horizon(t, night):
    m, a = t["mountain"], t["accent"]
    sky = t["background"]["secondary"]
    sun = a["cream"] if night else a["vermilion"]
    parts = [f"""<rect width="900" height="139" fill="{sky}"/>
      <circle cx="639" cy="57" r="39" fill="{sun}"/>
      <path stroke="{t['background']['paperHighlight']}" stroke-width="4" opacity=".7"
        d="M487 37h99m-38 8h73M704 26h80m-58 9h100M43 22h126m-63 7h96"/>"""]
    rng = Random(21)
    if night:
        for _ in range(32):
            parts.append(f'<circle cx="{rng.randrange(900)}" cy="{rng.randrange(60)}" r="1" fill="{sun}"/>')
    if "mountains" in cfg.FEATURES:
        for color, ridge in (
            ("far", "M0 52L65 32 101 47 144 37 214 58 270 45 364 85 471 52 521 62 557 51 632 88 739 52 805 66 889 27 900 36"),
            ("middle", "M0 66L54 55 93 61 156 44 221 74 251 71 325 95 378 89 450 68 532 82 590 74 655 102 762 72 814 76 900 48"),
            ("near", "M0 91L69 68 117 78 154 75 228 99 305 108 416 93 515 106 568 97 644 117 706 90 753 79 821 78 900 64"),
        ):
            parts.append(f'<path fill="{m[color]}" d="{ridge}V140H0Z"/>')
        for x in range(0, 900, 13):
            y = rng.randrange(100, 127) if x < 200 or x > 680 else rng.randrange(117, 131)
            parts.append(f'<use href="#villa" x="{x}" y="{y}"/>')
    if "landmark" in cfg.FEATURES:
        parts.append(f'<g stroke="{m["shadow"]}" stroke-width="3" paint-order="stroke">'
                     + text(777, 96, cfg.LANDMARK, 22, bold=True, spacing=4,
                            color=a["cream"], width=180) + '</g>')
    if not night:
        for i in range(3):
            parts.append(f"""<g transform="translate({105+i*37} {40-i%2*17})">
              <g class="gull" style="animation-delay:-{i*1.7}s"><path class="wing" fill="none"
                stroke="{m['shadow']}" stroke-width="2" d="M-11-3Q-6-6 0 0Q6-6 11-3"/></g></g>""")
    return "".join(parts)


def sea(t, night):
    o, h = t["ocean"], t["harbor"]
    parts = [f"""<defs>
      <linearGradient id="tide" x2="0" y2="1">
        <stop stop-color="{o['shallow']}"/><stop offset=".46" stop-color="{o['primary']}"/>
        <stop offset="1" stop-color="{o['deep']}"/>
      </linearGradient>
      <clipPath id="water"><rect y="133" width="900" height="347"/></clipPath>
      <g id="trawler">
        <ellipse cy="10" rx="29" ry="6" fill="{o['shadow']}" opacity=".6"/>
        <path fill="{h['ship']}" stroke="{h['shipCabin']}" d="M-28-6L6 6 29-4 21 8 6 14-21 5Z"/>
        <path fill="{h['shipRed']}" d="M-23 0L6 10 24 2 21 8 6 14-21 5Z"/>
        <path fill="{h['shipCabin']}" d="M-13-12L0-17 11-12V3L1 6-13 0Z"/>
        <path fill="{h['ship']}" d="M-16-12L-2-19 14-13 1-7ZM-10-8l8 3v5l-8-3ZM3-5l6-3v5L3 0Z"/>
        <path fill="none" stroke="{h['ship']}" stroke-width="1.5" d="M-22-5L-3-33V-15M-8-26H6L19-2"/>
        <circle cx="-3" cy="-33" r="2" fill="{h['lighthouseLight']}"/>
      </g></defs>
      <g clip-path="url(#water)"><rect width="900" height="480" fill="url(#tide)"/>"""]
    rng = Random(81)
    for i in range(9):
        lines = []
        for _ in range(24):
            x, y = rng.randrange(900), rng.randrange(135, 480)
            lines.append(f'M{x} {y}h{rng.randrange(4,32)}')
        color = o["foam" if i % 3 == 0 else "highlight"]
        parts.append(f'<path class="wave" style="animation-delay:-{i*.79:.2f}s;animation-duration:{5+i*.4:.1f}s" '
                     f'stroke="{color}" opacity=".35" stroke-width="1.6" d="{"".join(lines)}"/>')
    for x, y in ([(842, 384), (651, 403), (404, 400), (280, 353), (75, 155), (846, 134)]
                 if night else [(639, 135), (639, 194)]):
        lines = "".join(f'M{rng.randrange(-23,11)} {j*5}h{rng.randrange(4,29)}' for j in range(15))
        parts.append(f'<g transform="translate({x} {y})"><path class="wave" stroke="{o["reflection"]}" '
                     f'stroke-width="2.5" opacity=".5" d="{lines}"/></g>')
    parts.append("""<use href="#trawler" transform="translate(590 149) scale(.46)"/>
      <g transform="translate(113 284)"><g class="bob"><use href="#trawler"/></g></g>
      <g transform="translate(704 437)"><g class="bob" style="animation-delay:-3s"><use href="#trawler"/></g></g>
      <g transform="translate(849 199) scale(-.8 .8)"><g class="bob" style="animation-duration:5s"><use href="#trawler"/></g></g>""")
    parts.append(f"""<g transform="translate(119 396)"><g class="sail">
      <path stroke="{o['foam']}" opacity=".6" fill="none" d="M-58-20l-95-27m107 36-116-45M69 25l-86-53"/>
      <path fill="{o['shadow']}" opacity=".6" d="M-89-16L20 53 91 38 41 65-88 4Z"/>
      <path fill="{h['shipRed']}" d="M-88-45L87 22 65 54 38 61-76 4Z"/>
      <path fill="{h['ship']}" stroke="{h['shipCabin']}" stroke-width="2" d="M-88-45L87 22 70 45 38 53-81-5Z"/>
      <path fill="{h['dockTop']}" stroke="{h['shipCabin']}" stroke-width="2" d="M-88-45L-47-61 87 6 87 22 39 29-88-34Z"/>
      <path fill="{h['shipCabin']}" d="M-71-69L-42-81-14-67V-33L-42-22-71-36Z"/>
      <path fill="{h['ship']}" d="M-76-69L-42-85-10-68-42-53ZM-67-60l22 11v7l-22-11ZM-39-49l22-11v7l-22 11Z"/>
      <path fill="{h['shipRed']}" stroke="{h['ship']}" stroke-width="2" d="M-52-73v-30l17 7v29Z"/>
      <path stroke="{h['ship']}" stroke-width="3" d="M-52-96l17 7M46 9v-70M29-47h32"/>
      <path stroke="{h['rope']}" fill="none" d="M-43-95L46-60 80 9M-23-23L46-60"/>
      <path fill="{h['shipRed']}" d="M46-61l23 5-23 5Z"/>
      <path stroke="{h['lighthouseLight']}" stroke-width="4" stroke-dasharray="3 8" d="M-69-15L35 37"/>""")
    for i, color in enumerate(("shipRed", "ship", "crane")):
        parts.append(f'<path transform="translate({i*19} {i*9})" fill="{h[color]}" stroke="{h["shipCabin"]}" '
                     'd="M-20-38l24-12 18 9v22L-2-7-20-16ZM-20-38l18 9 24-12M-2-29v22"/>')
    return "".join(parts) + "</g></g></g>"


def crane(t):
    h = t["harbor"]
    return f"""<g transform="translate(60 163)">
      <path fill="{h['dockSide']}" d="M-64-13L-14-38 84 11 34 36-64-4Z"/>
      <path fill="{h['dockTop']}" d="M-64-13L-14-38 84 11 34 36Z"/>
      <g fill="none" stroke="{h['craneShadow']}" stroke-width="5">
        <path d="M-20 0L-6-84H6L20 0M-15-20L10-50-6-78M14-20L-10-50 6-78"/>
        <path stroke="{h['crane']}" d="M-21-2L-7-86H5L19-2"/>
      </g>
      <g transform="translate(0 -85)"><g class="arm">
        <path fill="none" stroke="{h['ship']}" stroke-width="2" d="M-40 2L0-35 94-7M0 0V-35"/>
        <path stroke="{h['crane']}" stroke-width="4" fill="none" d="M-43 2H98V-8H-43ZM-33 1l10-9 10 9 10-9 10 9 10-9 10 9 10-9 10 9 10-9 10 9 10-9 10 9"/>
        <path class="cable" stroke="{h['ship']}" d="M68 0v44M81 0v44"/>
        <g class="hoist">
          <path stroke="{h['ship']}" stroke-width="3" fill="none" d="M67 43H82M74 43v7q6 6 7-1"/>
          <path fill="{h['shipRed']}" stroke="{h['craneShadow']}" d="M58 53h35v18H58Z"/>
          <path stroke="{h['crane']}" stroke-width="11" stroke-dasharray="2 4" d="M61 62h30"/>
        </g>
      </g></g>
      <path fill="{h['crane']}" d="M-14-89H14V-65H-14Z"/>
      <path fill="{h['ship']}" d="M-10-85H10V-76H-10Z"/>
    </g>"""


def lighthouse(t):
    h = t["harbor"]
    red, white, light = h["lighthouseRed"], h["lighthouseWhite"], h["lighthouseLight"]
    return f"""<g transform="translate(842 245) scale(.81 .94)">
      <path fill="{h['dockShadow']}" d="M-68 128L0 96 68 128v10L0 172-68 138Z"/>
      <path fill="{h['concrete']}" d="M-68 128L0 96 68 128 0 162Z"/>
      <path fill="{white}" stroke="{h['ship']}" stroke-width="2" d="M-15 18L-27 131Q0 144 27 131L15 18Z"/>
      <path fill="{red}" d="M-17 37Q0 44 17 37L20 60Q0 68-20 60ZM-22 83Q0 91 22 83L25 106Q0 115-25 106Z"/>
      <path opacity=".25" fill="{h['ship']}" d="M4 19H15L27 131 8 136Z"/>
      <path fill="{h['ship']}" d="M-6 136v-15a6 6 0 0 1 12 0v15ZM-3 78v-9h6v9ZM-3 34v-9h6v9ZM-24 12h48l-6 9h-36Z"/>
      <path stroke="{h['ship']}" stroke-width="2" fill="none" d="M-23 12V4H23V12M-16 4v9M16 4v9M0-20V-34"/>
      <rect x="-13" y="-10" width="26" height="22" fill="{light}" stroke="{h['ship']}" stroke-width="3"/>
      <path fill="{red}" d="M-19-11Q0-35 19-11Z"/>
      <path stroke="{h['ship']}" d="M-6-10v22M6-10v22"/>
      <circle class="lamp" r="5" fill="{light}"/>
    </g>"""


def pier(t):
    h, a = t["harbor"], t["accent"]
    dock = f"""<g transform="translate(840 445)">
      <path fill="{h['dockShadow']}" d="M-64-20L0 12 73-24v12L0 24-64-8Z"/>
      <path fill="{h['dockTop']}" d="M-64-20L9-56 73-24 0 12Z"/>
      <path stroke="{h['dockSide']}" stroke-width="2" d="M-55-24l64 32m-52-38 64 32m-52-38 64 32m-52-38 64 32m-52-38 64 32"/>
      <path stroke="{h['rope']}" stroke-width="3" fill="none" d="M0-8Q12 6 30-23Q44-11 58-37"/>
      <path stroke="{h['dockShadow']}" stroke-width="8" d="M0-11v21M30-26v21M58-40v21M-58-34v16"/>
    </g>"""
    if "shiba" not in cfg.FEATURES:
        return dock
    return dock + f"""<g transform="translate(818 420)" stroke="{t['building']['woodDark']}" stroke-width="1"
        fill="{a['amber']}" stroke-linejoin="round">
      <g transform="translate(11 -4)"><g class="tail"><path fill="none" stroke="{a['amber']}" stroke-width="5"
        d="M0 0C17 0 9-17 4-10Q2-5 7-6"/></g></g>
      <path d="M-8-16Q4-20 10-6Q15 5 0 3L-10 2Z"/>
      <path fill="{a['cream']}" d="M-9-14Q1-13-1 2H-10Z"/>
      <path d="M-10-6v8h-5q-2-3 2-4M-5-7v10h-5q-1-3 2-4M2-5q10 4 3 8h-6M7-4q9 4 4 6H7"/>
      <g transform="translate(-7 -24)"><g class="ears"><path d="M-9 2l1-10 7 7 8-8 1 11Z"/></g></g>
      <path d="M-17-21Q-14-30-2-25Q7-14-7-11Q-17-9-20-18Z"/>
      <path fill="{a['cream']}" d="M-20-18Q-11-16-6-19Q-5-11-14-12Z"/>
      <circle cx="-13" cy="-21" r="1.4" fill="{h['ship']}"/><circle cx="-20" cy="-18" r="1.6" fill="{h['ship']}"/>
      <path fill="{h['shipRed']}" d="M-13-13Q-3-12 0-17L9-13 4-11 8-7-1-12Q-6-7-13-10Z"/>
    </g>"""


def city(t, night, days):
    b, n = t["building"], t["nature"]
    parts = [f"""<defs>
      <clipPath id="map"><rect width="900" height="480"/></clipPath>
      <g id="villa"><path fill="{b['wallFront']}" d="M-5 0v-8H5V0Z"/>
        <path fill="{b['roofSide']}" d="M-8-7l7-6 9 6Z"/>
        <path stroke="{b['windowLight'] if night else b['window']}" stroke-width="3" d="M-3-4h2m2 0h2"/>
      </g>
      <g id="pine"><path stroke="{b['woodDark']}" stroke-width="3" d="M0 0l-3-17 5-9"/>
        <path fill="{n['pine']}" d="M-16-9l10-8h-6L1-34 12-18H6l10 9Z"/>
        <path fill="{n['treeLight']}" d="M-16-10l12-8 8 4ZM-10-19L1-34 0-23Z"/>
      </g>
      <g id="street"><path stroke="{b['outline']}" stroke-width="2" d="M0 0v-25"/>
        <path fill="{b['windowLight']}" stroke="{b['outline']}" d="M-3-21l-2-8 5-4 5 4-2 8Z"/>
      </g></defs><g clip-path="url(#map)">""", horizon(t, night), sea(t, night)]
    if "harborCrane" in cfg.FEATURES:
        parts.append(crane(t))
    if "lighthouse" in cfg.FEATURES and night:
        parts.append(f'<g transform="translate(842 245)"><path class="beam" fill="{t["harbor"]["lighthouseLight"]}" '
                     'opacity=".15" d="M0 0L-270-43V43Z"/></g>')
    for i in range(3):
        parts.append(f'<use href="#warehouse" x="{666+i*36}" y="{155+i*18}"/>')
    parts.append(f"""<defs><g id="warehouse">
      <path fill="{t['harbor']['concrete']}" d="M-42 1L0-20 42 1 0 22Z"/>
      <path fill="{b['brick']}" d="M-36 0v-21l16-18 20 13v44Z"/>
      <path fill="{b['brickDark']}" d="M0 18v-25l36-18V0Z"/>
      <path fill="{b['roofFront']}" d="M-38-20l18-21 36-18 23 33-39 21-20-31Z"/>
      <path fill="{b['woodDark']}" d="M-29 3v-16l17 8v17Z"/>
      <path stroke="{b['brickLight']}" stroke-width="1.5" d="M-25 5v-15m5 18V-7m5 17V-4"/>
      <path stroke="{b['roofLight']}" d="M-18-40l19 31m-12-35 19 31m-12-35 19 31m-12-35 19 31m-12-35 19 31"/>
      <circle cx="-20" cy="-21" r="4" fill="{b['windowLight']}" stroke="{b['woodDark']}"/>
      <path stroke="{b['windowLight']}" stroke-width="6" stroke-dasharray="5 4" d="M4 2l30-15"/>
    </g></defs>""")
    parts.append(districts(t, night, days))
    if "lighthouse" in cfg.FEATURES:
        parts.append(lighthouse(t))
    for x, y in ((106, 232), (140, 249), (174, 266), (199, 277), (273, 315),
                 (315, 335), (368, 360), (451, 403), (509, 430)):
        parts.append(f'<use href="#{"pine" if x%3 else "street"}" x="{x}" y="{y-5}"/>')
    parts.append(pier(t))
    parts.append(f'</g><rect width="900" height="480" fill="none" stroke="{t["border"]["primary"]}" stroke-width="2"/>')
    return "".join(parts)
