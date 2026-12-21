"""Optional motion only: every element has a complete static pose."""
import config as cfg

RULES = {
    "waves": """
    .wave{animation:glint 6s ease-in-out infinite alternate}
    @keyframes glint{from{transform:translateX(-3px);opacity:.15}to{transform:translateX(4px);opacity:.62}}""",
    "ships": """
    .bob{animation:bob 6s ease-in-out infinite alternate}
    @keyframes bob{from{transform:translateY(-2px) rotate(-1.5deg)}to{transform:translateY(2px) rotate(1.5deg)}}
    .sail{animation:sail 76s linear -30s infinite}
    @keyframes sail{from{transform:translate(-230px,-115px)}to{transform:translate(400px,200px)}}""",
    "lighthouse": """
    .beam{animation:sweep 17s linear infinite}
    @keyframes sweep{
      0%,100%{transform:skewY(0deg) scaleX(1);opacity:.17}
      24%{transform:skewY(-28deg) scaleX(.14);opacity:.05}
      50%{transform:skewY(0deg) scaleX(-1);opacity:.2}
      76%{transform:skewY(28deg) scaleX(.14);opacity:.05}}
    .lamp{animation:gleam 8s ease-in-out infinite alternate}
    @keyframes gleam{to{opacity:.55}}""",
    "windows": "@keyframes dim{to{opacity:.55}}" + "".join(
        f".lit{i}{{animation:dim {9+i*2}s ease-in-out -{i*5}s infinite alternate}}" for i in range(8)),
    "smoke": """
    .smoke{animation:steam 8s ease-out infinite}
    @keyframes steam{0%{opacity:0;transform:scale(.6)}20%{opacity:.3}
      100%{opacity:0;transform:translate(9px,-24px) scale(1.3)}}""",
    "crane": """
    .arm{animation:swing 24s ease-in-out infinite}
    .cable{animation:spool 24s ease-in-out infinite}
    .hoist{animation:lift 24s ease-in-out infinite}
    @keyframes swing{35%,65%{transform:rotate(-3deg)}}
    @keyframes spool{25%,72%{transform:scaleY(.8)}}
    @keyframes lift{25%,72%{transform:translateY(-8.8px)}}""",
    "seagulls": """
    .gull{animation:glide 34s ease-in-out infinite alternate}
    .wing{animation:flap 3s ease-in-out infinite alternate}
    @keyframes glide{40%{transform:translate(235px,13px)}to{transform:translate(503px,-9px)}}
    @keyframes flap{to{transform:scaleY(.4)}}""",
    "shiba": """
    .ears{animation:twitch 14s ease-in-out infinite}
    .tail{animation:wag 11s ease-in-out infinite}
    @keyframes twitch{0%,76%,80%,100%{transform:rotate(0)}78%{transform:rotate(9deg)}}
    @keyframes wag{0%,64%,78%,100%{transform:rotate(0)}68%,75%{transform:rotate(-18deg)}72%{transform:rotate(11deg)}}""",
    "chartEntrance": """
    .ring{animation:fillRing 1.5s ease-out backwards}
    @keyframes fillRing{from{stroke-dashoffset:100}}
    .radar{stroke-dasharray:1 1;animation:trace 1.4s ease-out,ink 1.2s ease-out}
    @keyframes trace{from{stroke-dashoffset:1}}
    @keyframes ink{from{fill-opacity:0}}
    .needle{animation:orient 1.6s ease-out}
    @keyframes orient{from{transform:rotate(-80deg)}}""",
}


def styles(night):
    if not cfg.ANIMATED:
        return ""
    rules = "".join(css for key, css in RULES.items()
                    if key in cfg.MOTION and (night or key not in ("windows", "lighthouse"))
                    and not (night and key == "seagulls"))
    return "<style>@media (prefers-reduced-motion:no-preference){" + rules + "}</style>"
