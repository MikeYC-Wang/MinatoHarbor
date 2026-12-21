"""Isometric districts: each original calendar cell has exactly one address."""
from datetime import date
from random import Random

import config as cfg


def building(t, night, kind, height, variant):
    b, h = t["building"], t["harbor"]
    if kind == "StonePlatform":
        return (f'<path fill="{h["concrete"]}" stroke="{h["dockSide"]}" d="M-17 0L0-8.5 17 0 0 8.5Z"/>'
                f'<path stroke="{h["dockTop"]}" d="M-9-4L8 4M-8 4L8-4"/>')
    if kind == "WoodenPier":
        return f"""<path fill="{h['dockSide']}" d="M-16 0L0 8 16 0v-5H-16Z"/>
          <path fill="{h['dockTop']}" d="M-16-5L0-13 16-5 0 3Z"/>
          <path stroke="{h['dockShadow']}" d="M-12-7l16 8m-12-10 16 8m-12-10 16 8M-11 0v-6M0 6V0M11 0v-6"/>"""

    brick = kind in ("BrickWarehouse", "IndustrialWarehouse")
    shop = kind in ("HarborShop", "FishingMarket", "TraditionalMachiya")
    tower = kind in ("HarborOffice", "LandmarkBuilding")
    front = b["brickLight" if brick else ("wallLight" if variant else "wallFront")]
    side = b["brickDark" if brick else "wallSide"]
    tile = b["roofFront" if not variant or brick else "wood"]
    glass = b["windowLight" if night else "window"]
    parts = [f"""<g stroke="{b['outline']}" stroke-width=".8" stroke-linejoin="round">
    <path fill="{front}" d="M-14 0L0 7v-{height}l-14-7Z"/>
    <path fill="{side}" d="M14 0L0 7v-{height}l14-7Z"/>
    <path fill="{b['woodDark']}" d="M-10-4l5 2.5v6L-10 2Z"/>
    <path stroke="{b['wood']}" d="M-12 1v-{height}M-2 6v-{height}"/>"""]
    for j, y in enumerate(range(2, height-3, 8)):
        flicker = f' class="lit{(j+variant*4)%8}"' if night and j == 1 else ""
        panes = "M2 0l3-1.5m1-.5 3-1.5m1-.5 2-1" if variant else "M2 0l4-2m2-1 4-2"
        if j:
            panes += "M-11-4.5l3 1.5m1 .5 4 2"
        parts.append(f'<path{flicker} transform="translate(0 {3-y})" stroke="{glass}" stroke-width="3" d="{panes}"/>')
        if j and (shop or tower):
            parts.append(f'<path stroke="{b["woodDark"]}" fill="none" d="M-15 {-y-1}l15 7.5 15-7.5"/>')
    parts.append(f'<g transform="translate(0 -{height})">')
    if tower:
        parts.append(f"""<path fill="{b['roofLight']}" d="M-16 0L0-8 16 0 0 8Z"/>
          <path fill="{b['roofSide']}" d="M-6 0v-6l6-3 6 3v6L0 3Z"/>
          <path fill="{h['concrete']}" d="M-6-6l6-3 6 3-6 3Z"/>""")
        if kind == "LandmarkBuilding":
            parts.append(f'<path fill="{h["shipRed"]}" d="M0-6V-20l10 3-10 4"/><circle cy="3" r="3" fill="{glass}"/>')
    else:
        rise = 10 if shop else 7
        parts.append(f"""<path fill="{front}" d="M-15 0L-8 -{rise} 0 8Z"/>
          <path fill="{b['roofSide']}" d="M-16 1L-8 -{rise} 7 -{rise+7} -1-7Z"/>
          <path fill="{tile}" d="M-8 -{rise}l15-7 10 {rise+7}L0 9Z"/>
          <path stroke="{b['roofLight']}" stroke-width="1.2" d="M-8 -{rise}l15-7M-5 -{rise-5}l15-7M-2 3l16-8"/>""")
        if height >= 18:
            parts.append(f'<path fill="{b["brick"]}" d="M3-8v-9h4v10M2-17h6"/>')
        if brick:
            parts.append(f'<circle cx="-8" cy="-1" r="2.3" fill="{glass}"/>')
        if kind == "IndustrialWarehouse":
            parts.append(f'<path fill="{h["craneShadow"]}" d="M-6-9v-10h7v10M-7-19l5-4 5 4Z"/>')
    if shop:
        awning = t["accent"]["vermilion" if kind == "HarborShop" else "indigo"]
        parts.append(f"""<path fill="{awning}" d="M-14 7l14 7-4 3-14-7Z"/>
          <path stroke="{h['shipCabin']}" d="M-12 8l-4 3m8-1-4 3m8-1-4 3"/>
          <rect x="10" y="1" width="5" height="11" fill="{h['shipRed']}"/>
          <path stroke="{h['shipCabin']}" d="M11 4h3m-3 3h3"/>""")
    return "".join(parts) + "</g></g>"


def project(x, y):
    return 340 + (x-y)*17, 97 + (x+y)*8.5


def districts(t, night, days):
    templates = {}
    tiles = []
    smoke = 0
    for day in days:
        # Keep the last partial week(s) in the fourth district.
        block = min(day.week // 13, 3)
        x = day.week - 13*block + 15*(block % 2)
        y = day.weekday + 9*(block // 2)
        sx, sy = project(x, y)
        seed = Random(date.fromisoformat(day.date).toordinal())
        tier, (_, height, choices) = max(
            (i, spec) for i, spec in enumerate(cfg.BUILDINGS) if spec[0] <= day.count)
        kind = seed.choice(choices)
        variant = seed.randrange(2)
        if height >= 12:
            height += 4*variant
        name = f"{kind}{tier}-{variant}"
        if name not in templates:
            templates[name] = f'<g id="{name}">{building(t, night, kind, height, variant)}</g>'
        tile = (f'<g transform="translate({sx} {sy:g})" data-date="{day.date}" '
                f'data-count="{day.count}" data-level="{day.level}" data-week="{day.week}" '
                f'data-weekday="{day.weekday}"><title>{day.date} · {day.count} · {kind}</title>'
                f'<use href="#{name}"/>')
        if not height and seed.randrange(6) == 0:
            tile += '<use href="#pine" transform="scale(.61)"/>'
        if kind == "IndustrialWarehouse" and smoke < 4:
            tile += (f'<g transform="translate(5 -{height+18})"><path class="smoke" '
                     f'style="animation-delay:-{smoke*2}s" fill="{t["nature"]["seagull"]}" '
                     'opacity=".3" d="M0 0q-9-7-2-10t5 7Z"/></g>')
            smoke += 1
        tiles.append((x+y, tile + "</g>"))

    # Quays, roads and bridges are scenery, never counted as calendar days.
    harbor = t["harbor"]
    base = []
    last_width = max(13, len({d.week for d in days})-39)
    for x, y, width in ((0, 0, 13), (15, 0, 13), (0, 9, 13), (15, 9, last_width)):
        sx, sy = project(x, y)
        a = width*17
        base.append(f"""<g transform="translate({sx} {sy-8.5:g})">
          <path fill="{harbor['dockShadow']}" d="M-119 59.5v7l{a} {a/2} 119-59.5v-7Z"/>
          <path fill="{harbor['concrete']}" stroke="{harbor['dockTop']}" stroke-width="3"
            d="M0 0l{a} {a/2}-119 59.5 -{a} -{a/2}Z"/></g>""")
    for x, y, flip in ((13.5, 3, 1), (13.5, 12, 1), (6, 7.5, -1), (22, 7.5, -1)):
        sx, sy = project(x, y)
        tiles.append((x+y+1, f"""<g transform="translate({sx:g} {sy:g}) scale({flip} 1)">
          <path fill="{harbor['dockTop']}" stroke="{harbor['dockShadow']}" d="M-26-8l12-6 40 20-12 6Z"/>
          <path fill="none" stroke="{harbor['shipRed']}" stroke-width="2.5" d="M-25-8v-6Q-6-12 15 6v6M-14-14v-6Q6-18 26 0v6"/>
        </g>"""))
    return ("<defs>" + "".join(templates.values()) + "</defs>" + "".join(base)
            + "".join(tile for _, tile in sorted(tiles, key=lambda pair: pair[0])))
