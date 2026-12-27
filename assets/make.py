"""Draws the README picture and the icon. Standard library only: python3 assets/make.py"""
from pathlib import Path

INK, PAPER, SHADE, TEAL, RED = "#1D2B2A", "#F3E7CB", "#D9C79E", "#2F6F68", "#C4402F"
STEEL, SHINE = "#8C9A98", "#C3CDC9"
SANS = "font-family=\"'Avenir Next',Futura,'Trebuchet MS',sans-serif\" font-weight=\"800\""
MONO = "font-family=\"ui-monospace,Menlo,Consolas,monospace\""


def t(x, y, s, size, fill, font=SANS, extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" {font} {extra}>{s}</text>'


def hat(x, y, scale=1, tilt=-6):
    """A wide steel hat, original artwork. (x, y) is the middle of the brim."""
    rivets = "".join(f'<circle cx="{cx}" cy="{cy}" r="3" fill="{INK}"/>' for cx, cy in ((-74, -4), (-42, 1), (-14, 3), (14, 3), (42, 1), (74, -4)))
    return (f'<g transform="translate({x} {y}) rotate({tilt}) scale({scale})" stroke="{INK}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">'
            f'<path d="M-104 0Q-60-22-26-40Q0-52 26-40Q60-22 104 0Q60 14 0 14T-104 0Z" fill="{STEEL}"/>'
            f'<path d="M-104 0Q-60-22-26-40Q-14-46-6-46Q-34-20-52 11Q-84 7-104 0Z" fill="{SHINE}" stroke="none"/>'
            f'<path d="M-104 0Q-60-22-26-40Q0-52 26-40Q60-22 104 0Q60 14 0 14T-104 0Z" fill="none"/>'
            f'<path d="M-20-41Q-40-22-50-9M20-41Q40-22 50-9M0-45V-6" fill="none" stroke-width="4"/>'
            f'<path d="M-88-7Q0 10 88-7" fill="none" stroke-width="4"/>'
            f'<path d="M-15-46Q0-60 15-46Q0-40-15-46Z" fill="{RED}"/><g stroke="none">{rivets}</g></g>')


legs = "".join(f'<path d="M{x1} {y}q{dx} {dy} {dx * 1.5:g} {dy * 3:g}" fill="none" stroke="{INK}" '
               f'stroke-width="7" stroke-linecap="round"/>'
               for y, dy in ((104, -8), (126, 2), (148, 10)) for x1, dx in ((62, -20), (138, 20)))
bug = (f'<g class="bug">{legs}'
       f'<ellipse cx="100" cy="128" rx="42" ry="50" fill="{TEAL}" stroke="{INK}" stroke-width="7"/>'
       f'<path d="M100 98v78" stroke="{INK}" stroke-width="6"/><path d="M62 104a42 50 0 0 1 76 0Z" fill="{INK}"/>'
       f'<circle cx="85" cy="96" r="6.5" fill="{PAPER}"/><circle cx="115" cy="96" r="6.5" fill="{PAPER}"/>'
       f'<circle cx="80" cy="134" r="7" fill="{INK}"/><circle cx="120" cy="134" r="7" fill="{INK}"/>{hat(100, 74, 0.8)}</g>')
stamp = (f'<g class="stamp"><rect x="0" y="0" width="190" height="62" rx="8" fill="{PAPER}" stroke="{RED}" stroke-width="7"/>'
         + t(95, 44, "PROVEN", 38, RED, extra='text-anchor="middle"') + "</g>")
poster = (f'<g transform="translate(742 44) rotate(3)"><rect x="10" y="12" width="300" height="392" fill="#122A28"/>'
          f'<rect width="300" height="392" fill="{PAPER}"/><rect x="14" y="14" width="272" height="364" fill="none" stroke="{SHADE}" stroke-width="4"/>'
          + t(150, 72, "WANTED", 52, INK, extra='text-anchor="middle"')
          + f'<rect x="40" y="92" width="220" height="196" fill="{SHADE}"/><g transform="translate(50 82)">{bug}</g>'
          + t(150, 326, "for skipping your", 21, INK, extra='text-anchor="middle"')
          + t(150, 353, "skills in silence", 21, INK, extra='text-anchor="middle"')
          + f'<g transform="translate(118 236) rotate(-14)">{stamp}</g></g>')
css = ("@keyframes w{0%,100%{transform:rotate(-3deg)}50%{transform:rotate(3deg)}}"
       "@keyframes s{0%,35%{opacity:0;transform:scale(1.7)}42%,100%{opacity:1;transform:none}}"
       ".bug{transform-origin:100px 128px;animation:w 3s ease-in-out infinite}"
       ".stamp{transform-box:fill-box;transform-origin:center;animation:s 9s ease-out 1 both}"
       "@media (prefers-reduced-motion:reduce){.bug,.stamp{animation:none}}")
label = "Embo. Hunt bugs. Bring proof. A wanted poster of a beetle in a wide steel hat, stamped proven."
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 480" role="img" aria-label="{label}"><style>{css}</style>'
       f'<rect width="1100" height="480" rx="24" fill="{TEAL}"/><path d="M0 400q275-70 550-20t550-30v106a24 24 0 0 1-24 24H24a24 24 0 0 1-24-24Z" fill="#275E58"/>'
       + hat(124, 112, 0.58) + t(200, 118, "embo", 48, SHADE) + t(60, 218, "Hunt bugs.", 92, PAPER) + t(60, 316, "Bring proof.", 92, PAPER)
       + t(64, 384, "Learn the repo. Run the bug. Draft the fix.", 27, PAPER, SANS.replace("800", "600")) + poster + "</svg>\n")
Path(__file__).with_name("hero.svg").write_text(svg)
icon = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" role="img" aria-label="Embo: a beetle in a wide steel hat">'
        f'<rect width="256" height="256" rx="56" fill="{SHADE}"/><g transform="translate(-2 -18) scale(1.3)">{bug}</g></svg>\n')
Path(__file__).with_name("icon.svg").write_text(icon)
