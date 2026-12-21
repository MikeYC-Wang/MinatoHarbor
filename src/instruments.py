"""Nautical gauges. Geometry is normalized; labels always show raw values."""
from math import cos, log1p, pi, sin

import config as cfg
from printwork import text


def point(index, radius):
    angle = index * 2*pi/5
    return f"{sin(angle)*radius:.1f},{-cos(angle)*radius:.1f}"


def compass(t, night, values):
    c, brass = t["chart"], t["border"]["primary"]
    parts = [text(210, 17, "ACTIVITY  /  LAST YEAR", 18, bold=True, spacing=2),
             f"""<g transform="translate(210 146)">
             <g fill="none" stroke="{brass}"><circle r="87" stroke-width="2"/>
             <circle r="83"/><circle r="75"/></g>"""]
    for i in range(60):
        parts.append(f'<path stroke="{brass}" transform="rotate({i*6})" d="M0-83v{8 if i%5==0 else 4}"/>')
    for radius in (18, 36, 54, 72):
        points = " ".join(point(i, radius) for i in range(5))
        parts.append(f'<polygon points="{points}" fill="none" stroke="{c["grid"]}"/>')
    vertices = []
    labels = [(0, -108, "middle"), (92, -35, "start"), (67, 73, "start"),
              (-67, 73, "end"), (-92, -35, "end")]
    for i, (name, (_, reference)) in enumerate(cfg.AXES.items()):
        value = values[name]
        radius = min(1, log1p(value)/log1p(reference))*72
        vertices.append(point(i, radius))
        parts.append(f'<path stroke="{c["axis"]}" d="M0 0L{point(i,75)}"/>')
        x, y, anchor = labels[i]
        parts.append(text(x, y, name, 15, anchor, color=c["label"], width=115))
        parts.append(text(x, y+18, f"{value:,}", 17, anchor, bold=True, mono=True,
                          color=t["text"]["number"]))
    parts.append(f"""<polygon class="radar" points="{' '.join(vertices)}" pathLength="1"
        stroke="{c['primary']}" stroke-width="2.5" fill="{c['fill']}" fill-opacity="{.18 if night else .2}"/>""")
    for vertex in vertices:
        parts.append(f'<circle transform="translate({vertex})" r="3.4" fill="{c["point"]}"/>')
    parts.append(f"""<path class="needle" fill="{brass}" d="M-11 15L-3-2 13-18 3 2Z"/>
        <circle r="5" fill="{brass}" stroke="{c['axis']}"/></g>""")
    parts.append(text(210, 257, "NORMALIZED SCALE", 14, spacing=2, color=t["text"]["secondary"]))
    return "".join(parts)


def rings(t, languages):
    parts = [text(210, 295, "使用言語   /   LANGUAGE DISTRIBUTION", 18, bold=True, width=409),
             f'<g transform="translate(87 393)" fill="none" stroke="{t["border"]["primary"]}">'
             '<circle r="84"/><circle r="80" stroke-width="4" stroke-dasharray="1 6"/>']
    for i, (name, pct) in enumerate(languages):
        color = t["languages"].get(name, t["languages"]["Other"])
        r, y = 71-13*i, (i-(len(languages)-1)/2)*32
        parts.append(f"""<g transform="rotate(-90)" stroke-width="8">
          <circle r="{r}" stroke="{t['chart']['track']}"/>
          <circle r="{r}" class="ring" stroke="{color}" stroke-linecap="round"
            pathLength="100" stroke-dasharray="100 100" stroke-dashoffset="{100-pct:.5f}"
            style="animation-delay:{i*100}ms"/></g>
          <circle cx="111" cy="{y}" r="6" stroke="none" fill="{color}"/>""")
    parts.append("</g>")
    parts.append(text(87, 398, f"TOP {len(languages)}" if languages else "N/A", 12, bold=True))
    for i, (name, pct) in enumerate(languages):
        y = 399+(i-(len(languages)-1)/2)*32
        parts.append(text(212, y, name, 18, "start", width=131))
        parts.append(text(417, y, f"{pct:.1f}%", 17, "end", mono=True, bold=True))
    if not languages:
        parts.append(text(294, 398, "No language data"))
    return "".join(parts)


def instruments(t, night, stats):
    parts = []
    if "radarChart" in cfg.FEATURES:
        parts.append(compass(t, night, stats.axes))
    if "languageChart" in cfg.FEATURES:
        parts.append(rings(t, stats.languages))
    if len(parts) == 2:
        parts.append(f'<path stroke="{t["border"]["secondary"]}" d="M0 270H420"/>')
    return "".join(parts)
