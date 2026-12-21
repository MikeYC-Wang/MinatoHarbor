#!/usr/bin/env python3
"""Generate all Minato Harbor variants from one GitHub snapshot."""
import os
import re
import sys
from datetime import datetime
from html import escape
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree

import requests

import config as cfg
from activity import Report, report
from github_client import fetch_github_data
from harbor import city
from instruments import instruments
from motion import styles
from printwork import footer, frame, header, map_label, text


def render(stats: Report, stamp: str, theme: str, mobile: bool, *, animated: bool = False) -> str:
    t = cfg.THEMES[theme]
    night = theme == "dark"
    w, h = (640, 1370) if mobile else (1400, 760)
    chart = "translate(43 497) scale(1.32)" if mobile else "translate(940 137)"
    harbor = "translate(30 134) scale(.644)" if mobile else "translate(28 134)"
    byline = text(320, 1341, cfg.AUTHOR.upper(), 16, spacing=3) if mobile else ""
    separator = "" if mobile else f'<path stroke="{t["border"]["divider"]}" d="M934 135v480"/>'
    return f"""<svg width="100%" viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid meet"
      xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="title desc"
      font-family="Georgia, Noto Serif TC, Noto Serif JP, Yu Mincho, serif" fill="{t['text']['primary']}">
      <title id="title">{escape(cfg.PROJECT)} — {escape(t['name'])}</title>
      <desc id="desc">{escape(cfg.USERNAME)} · {stats.days[0].date} – {stats.days[-1].date} · {stats.total:,} contributions</desc>
      {styles(night) if animated else ""}
      {frame(t, night, w, h)}
      {header(t, stats.total, mobile)}
      <g transform="{harbor}">{city(t, night, stats.days)}</g>
      {map_label(t, mobile, animated)}{separator}
      <g transform="{chart}">{instruments(t, night, stats)}</g>
      <g transform="translate(40 {1132 if mobile else 628})">{footer(t, stats, mobile, stamp)}</g>
      {byline}
    </svg>"""


def adaptive_animation(outputs: dict[str, bytes]) -> bytes:
    """Serve one link for all devices without scripts or external resources."""
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="100%">',
             f'<title>{escape(cfg.PROJECT)}</title>',
             """<style>
             .dark,.mobile{display:none}
             @media(prefers-color-scheme:dark){.light{display:none}.dark{display:inline}}
             @media(max-width:640px){.desktop{display:none}.mobile{display:inline}}
             </style>"""]
    for theme in ("light", "dark"):
        parts.append(f'<g class="{theme}">')
        for layout in ("desktop", "mobile"):
            suffix = "-mobile" if layout == "mobile" else ""
            scene = outputs[f"profile-hud-{theme}{suffix}-animated.svg"].decode()
            # Nested SVGs share one document-wide ID space, including paint servers.
            prefix = f"{theme}-{layout}-"
            scene = re.sub(r'(id="|href="#|url\(#)', rf'\g<1>{prefix}', scene)
            scene = scene.replace('aria-labelledby="title desc"', f'aria-labelledby="{prefix}title {prefix}desc"')
            scene = scene.replace('@media (prefers-reduced-motion:no-preference)',
                                  f'@media (prefers-color-scheme:{theme}) and (prefers-reduced-motion:no-preference)')
            parts.append(f'<g class="{layout}">{scene}</g>')
        parts.append('</g>')
    return ("\n".join(parts) + "</svg>").encode()


def validate(svg: bytes):
    if len(svg) > 1_000_000:
        raise ValueError("SVG exceeds 1 MB")
    root = ElementTree.fromstring(svg)
    ids = [node.attrib["id"] for node in root.iter() if "id" in node.attrib]
    refs = set(re.findall(r'(?:href="|url\()#([\w-]+)', svg.decode()))
    if len(ids) != len(set(ids)) or refs.difference(ids):
        raise ValueError("Duplicate or unresolved SVG reference")


def generate(stats: Report, now: datetime, directory=Path(".")):
    offset = now.strftime("%z")
    stamp = now.strftime("%Y-%m-%d %H:%M UTC") + f"{offset[0]}{int(offset[1:3])}"
    if offset[3:] != "00":
        stamp += ":" + offset[3:]
    outputs = {}
    for theme in ("light", "dark"):
        for mobile in (False, True):
            base = f"profile-hud-{theme}{'-mobile' if mobile else ''}"
            for animated in (False, True):
                source = render(stats, stamp, theme, mobile, animated=animated)
                svg = "\n".join(line.strip() for line in source.splitlines() if line.strip()).encode("utf8")
                validate(svg)
                outputs[base + ("-animated.svg" if animated else ".svg")] = svg
    outputs["profile-hud.svg"] = outputs["profile-hud-dark.svg"]
    outputs["profile-hud-auto-animated.svg"] = adaptive_animation(outputs)
    validate(outputs["profile-hud-auto-animated.svg"])
    with TemporaryDirectory(dir=directory) as temp:
        for name, data in outputs.items():
            (Path(temp)/name).write_bytes(data)
        backups = {}
        try:
            for name in outputs:
                target = directory/name
                previous = target.read_bytes() if target.exists() else None
                (Path(temp)/name).replace(target)
                backups[target] = previous
        except OSError:
            for target, previous in backups.items():
                if previous is None:
                    target.unlink(missing_ok=True)
                else:
                    target.write_bytes(previous)
            raise
    for name, data in outputs.items():
        print(f"[generate_hud] Wrote {name} ({len(data):,} bytes)")


def main() -> int:
    try:
        token = os.getenv("GH_PAT") or os.getenv("GITHUB_TOKEN", "")
        user = fetch_github_data(cfg.USERNAME, token)
        now = datetime.now(cfg.ZONE)
        generate(report(user, now.date()), now)
    except requests.RequestException as exc:
        print(f"[generate_hud] GitHub request failed: {type(exc).__name__}", file=sys.stderr)
        return 1
    except (RuntimeError, ValueError, KeyError, TypeError, OSError, ElementTree.ParseError) as exc:
        print(f"[generate_hud] Generation failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
