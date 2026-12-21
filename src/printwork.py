"""Shared SVG typography and letterpress layout."""
from html import escape

import config as cfg


def text(x, y, value, size=16, anchor="middle", *, color=None, spacing=0,
         bold=False, mono=False, width=None):
    value = str(value)
    attrs = f'fill="{color}"' if color else ""
    if mono:
        attrs += ' font-family="IBM Plex Mono, JetBrains Mono, Courier New, monospace"'
    if bold:
        attrs += ' font-weight="700"'
    if spacing:
        attrs += f' letter-spacing="{spacing}"'
    if width and sum(1 if ord(c) > 255 else .65 for c in value) * size > width:
        attrs += f' textLength="{width}" lengthAdjust="spacingAndGlyphs"'
    return (f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" '
            f'{attrs}>{escape(value)}</text>')


def frame(t, night, w, h):
    ink = t["border"]["primary"]
    fiber = t["text"]["secondary"] if night else ink
    result = f"""
    <defs>
      <pattern id="paper" width="47" height="31" patternUnits="userSpaceOnUse">
        <path stroke="{fiber}" d="M2 4l8 -1m20 6l13 1M8 14l3 2m9 9l16 -2M1 29h6M26 3h2"/>
      </pattern>
      <pattern id="scales" width="44" height="22" patternUnits="userSpaceOnUse">
        <path fill="none" stroke="{t['accent']['teal']}" stroke-width="2"
          d="M0 22a22 22 0 0 1 44 0M5 22a17 17 0 0 1 34 0M10 22a12 12 0 0 1 24 0M15 22a7 7 0 0 1 14 0"/>
      </pattern>
    </defs>
    <rect width="100%" height="100%" fill="{t['background']['primary']}"/>"""
    if "paperTexture" in cfg.FEATURES:
        result += f'<rect width="100%" height="100%" fill="url(#paper)" opacity="{.03 if night else .05}"/>'
    if "wavePattern" in cfg.FEATURES:
        result += f'<path d="M25 {h-70}h180v44H25zM{w-230} 25h205v66h-205z" fill="url(#scales)" opacity="{.1 if night else .08}"/>'
    result += f"""<g fill="none" stroke="{ink}">
    <rect x="14" y="14" width="{w-28}" height="{h-28}" stroke-width="1.4"/>
    <rect x="19" y="19" width="{w-38}" height="{h-38}" stroke-width=".7"/>"""
    for x in (22, w-22):
        for y in (22, h-22):
            result += f'<path d="M{x} {y-8}l8 8-8 8-8-8z" fill="{ink}"/>'
    return result + '</g>'


def header(t, total, mobile):
    ink = t["border"]["primary"]
    accent = t["text"]["accent"]
    x, y = (589, 1324) if mobile else (1260, 72)
    w = 560 if mobile else 1320
    return f"""
    <g transform="translate({55 if mobile else 80} 69) scale({.72 if mobile else 1})"
       fill="none" stroke="{ink}" stroke-width="2">
      <circle r="33"/><circle r="29" stroke-dasharray="1 4"/>
      <path stroke-width="3" d="M0 -14v35M-13 -8h26M-21 4Q0 36 21 4M-21 13V4l9 3M21 13V4l-9 3"/>
      <circle cy="-19" r="5"/>
    </g>
    {text(93 if mobile else 138, 68, cfg.TITLE, 27 if mobile else 34, "start", bold=True, spacing=3)}
    {text(93 if mobile else 139, 94, cfg.SUBTITLE, 15, "start", spacing=1 if mobile else 3, color=accent)}
    {text(495 if mobile else 1100, 64, f'{total:,}', 35 if mobile else 42, bold=True, mono=True, color=t['text']['number'])}
    {text(495 if mobile else 1100, 96, 'CONTRIBUTIONS / LAST YEAR', 14 if mobile else 16, width=202 if mobile else 300)}
    <g transform="translate({x} {y}) rotate(-5)" fill="{t['accent']['seal']}">
      <g fill="none" stroke="{t['accent']['seal']}">
        <rect x="-23" y="-23" width="46" height="46" stroke-width="1.8"/>
        <rect x="-20" y="-20" width="40" height="40" stroke-width=".7"/>
      </g>{text(0, 6, cfg.SEAL, 17, bold=True, width=38)}
    </g>
    <path stroke="{ink}" d="M40 115h{w}m0 4H40"/>"""


def map_label(t, mobile, animated):
    if animated or not cfg.ANIMATED:
        if mobile:
            return text(320, 473, cfg.PROJECT.upper()+"   ·   "+cfg.LOCATION, 17, spacing=2)
        return (text(692, 65, cfg.PROJECT.upper(), 21, bold=True, spacing=4)
                + text(692, 91, cfg.LOCATION, 15, spacing=3))

    if mobile:
        brand = (text(177, 465, cfg.PROJECT.upper(), 18, bold=True, spacing=2)
                 + text(177, 484, cfg.LOCATION, 14, spacing=2))
        x, y = 468, 469
    else:
        brand = text(692, 54, cfg.PROJECT.upper(), 21, bold=True, spacing=4)
        x, y = 692, 85
    brass = t["border"]["primary"]
    face, ink = t["text"]["accent"], t["text"]["inverse"]
    return brand + f"""<g id="play" transform="translate({x} {y})">
      <path fill="none" stroke="{brass}" stroke-width="1.5" d="M-144 0h26m236 0h26"/>
      <path fill="{brass}" d="M-149 0l5-5 5 5-5 5ZM139 0l5-5 5 5-5 5Z"/>
      <rect x="-119" y="-20" width="238" height="40" rx="4" fill="{face}" stroke="{brass}"/>
      <rect x="-115" y="-16" width="230" height="32" rx="2" fill="none" stroke="{ink}" opacity=".75"/>
      <circle cx="-91" r="11" fill="none" stroke="{ink}" stroke-width="1.4"/>
      <path fill="{ink}" d="M-94-6l9 6-9 6Z"/>
      {text(15, 6, 'PLAY ANIMATION', 17, bold=True, spacing=1, color=ink)}
    </g>"""


ICONS = (
    "M0 16Q-21 9-6-8L-5 1Q2-6 0-18Q25 7 0 16ZM0 16Q-6 12 2 5Q8 11 0 16",
    "M-11 17v-34Q0-23 14-12L6-7 14-1Q0-8-11-2M-16 17H0",
    "M0-18L5-5 17 0 5 5 0 18-5 5-17 0-5-5ZM0-9V9M-9 0H9",
    "M-16-10H16V14H-16ZM-16-10l5-6H11l5 6M-16-5H16M-6 0H6V5H-6Z",
)


def footer(t, stats, mobile, stamp):
    ink = t["border"]["primary"]
    w = 560 if mobile else 1320
    line = 163 if mobile else 81
    result = f'<path stroke="{ink}" d="M0 0h{w}M0 {line}h{w}"/>'
    items = (("streakStats", "CURRENT STREAK", stats.current),
             ("streakStats", "LONGEST · LAST YEAR", stats.longest),
             ("totalStars", "STARS EARNED", stats.stars),
             ("repositories", "PUBLIC REPOSITORIES", stats.repos))
    for i, (key, name, value) in enumerate(items):
        if key not in cfg.FEATURES:
            continue
        x, y = (i % 2 * 280, i // 2 * 80) if mobile else (i * 330, 0)
        result += f'<g transform="translate({x} {y})">'
        if x:
            result += f'<path stroke="{ink}" d="M0 13v54"/>'
        result += f'<path transform="translate(38 40)" d="{ICONS[i]}" fill="none" stroke="{t["text"]["accent"]}" stroke-width="2"/>'
        result += text(73, 30, name, 16, "start", bold=True)
        result += text(73, 62, f"{value:,}" + (" DAYS" if i < 2 else ""),
                       28, "start", mono=True, bold=True, color=t["text"]["number"]) + '</g>'
    if "lastUpdated" in cfg.FEATURES:
        result += text(w//2, line+(20 if mobile else 26), "LAST UPDATED   " + stamp, 16, mono=True)
    if not mobile:
        result += text(10, line+26, cfg.AUTHOR.upper(), 16, "start", spacing=3)
        result += text(w-10, line+26, cfg.LOCATION, 15, "end", spacing=2)
    return result
