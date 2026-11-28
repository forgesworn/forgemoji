"""Apple: deliberate fruit, stalk and folded leaf contours on the PNG canvas."""
import hashlib
import html
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
BODY = 'M96 70C83 61 76 51 59 51C31 50 16 70 15 99C12 125 23 152 41 171C51 182 64 183 77 182C88 178 96 179 105 182C118 183 134 182 145 170C165 149 177 119 176 92C175 70 162 53 143 51C124 49 116 65 96 70Z'
LEAF = 'M97 60C97 43 106 27 122 19C134 12 149 12 161 14C158 35 149 49 131 57C119 62 108 62 97 60Z'
def rebuild(title):
    defs = '''<filter id="edge-depth" x="0" y="0" width="192" height="192" filterUnits="userSpaceOnUse" color-interpolation-filters="sRGB"><feGaussianBlur in="SourceAlpha" stdDeviation="3" result="soft-alpha"/><feComposite in="SourceAlpha" in2="soft-alpha" operator="out" result="edge"/><feFlood flood-color="#670207" flood-opacity=".4"/><feComposite in2="edge" operator="in"/><feComposite in2="SourceGraphic" operator="over"/></filter><radialGradient id="fruit" gradientUnits="userSpaceOnUse" cx="64" cy="79" r="105" gradientTransform="translate(0 -12) scale(1 1.15)"><stop stop-color="#ff6564"/><stop offset=".28" stop-color="#ff333b"/><stop offset=".53" stop-color="#ed1122"/><stop offset=".78" stop-color="#c90716"/><stop offset="1" stop-color="#990510"/></radialGradient>
<radialGradient id="shine" gradientUnits="userSpaceOnUse" cx="53" cy="76" r="31" gradientTransform="translate(0 -30.4) scale(1 1.4)"><stop stop-color="#fff4ec" stop-opacity=".93"/><stop offset=".24" stop-color="#ffd7cc" stop-opacity=".6"/><stop offset=".62" stop-color="#ff9b92" stop-opacity=".18"/><stop offset="1" stop-color="#ff7570" stop-opacity="0"/></radialGradient>
<radialGradient id="dimple" gradientUnits="userSpaceOnUse" cx="96" cy="69" r="25" gradientTransform="translate(0 44.16) scale(1 .36)"><stop stop-color="#620b00"/><stop offset=".35" stop-color="#ad0b03" stop-opacity=".8"/><stop offset="1" stop-color="#da1a17" stop-opacity="0"/></radialGradient>
<linearGradient id="stalk" x1="82" y1="44" x2="95" y2="40" gradientUnits="userSpaceOnUse"><stop stop-color="#5c2904"/><stop offset=".35" stop-color="#a65a14"/><stop offset=".55" stop-color="#b67629"/><stop offset="1" stop-color="#5b2503"/></linearGradient>
<radialGradient id="leaf" cx=".42" cy=".35" r=".65"><stop stop-color="#65c63b"/><stop offset=".45" stop-color="#3da623"/><stop offset=".8" stop-color="#167408"/><stop offset="1" stop-color="#0d5908"/></radialGradient>
<linearGradient id="fold" x1="104" y1="52" x2="148" y2="21" gradientUnits="userSpaceOnUse"><stop stop-color="#30760c"/><stop offset=".45" stop-color="#69bc31"/><stop offset="1" stop-color="#80cb49"/></linearGradient>
<radialGradient id="leaf-shine" gradientUnits="userSpaceOnUse" cx="127" cy="30" r="25" gradientTransform="translate(0 15) scale(1 .5)"><stop stop-color="#9adb62" stop-opacity=".65"/><stop offset="1" stop-color="#78bc42" stop-opacity="0"/></radialGradient><linearGradient id="rim" x2="0" y2="1"><stop stop-color="#fa4c49"/><stop offset="1" stop-color="#b90815"/></linearGradient>'''
    parts = f'''<path d="{BODY}" fill="url(#fruit)" filter="url(#edge-depth)" stroke="url(#rim)" stroke-width=".6"/>
<path d="{LEAF}" fill="url(#leaf)" stroke="#28780f" stroke-width="1.1"/>
<path d="{LEAF}" fill="url(#leaf-shine)"/>
<path d="M100 57C109 39 134 24 157 16C138 31 122 47 100 57Z" fill="url(#fold)" opacity=".32"/>
<path d="M101 56C120 40 134 27 155 17" fill="none" stroke="#378c15" stroke-width="1.2"/>
<ellipse cx="96" cy="69" rx="25" ry="9" fill="url(#dimple)"/>
<path d="M89 70C89 55 82 41 76 32C73 29 75 26 79 24C84 21 88 26 90 32C95 44 98 55 98 71Z" fill="url(#stalk)" stroke="#64330b" stroke-width=".7"/>
<ellipse cx="80" cy="28" rx="4.7" ry="2.7" transform="rotate(-32 80 28)" fill="#d69c50"/>
<path d="{BODY}" fill="url(#shine)"/>
<path d="M23 106C21 135 33 160 48 172" fill="none" stroke="#ff5d56" stroke-opacity=".22" stroke-width="2.5" stroke-linecap="round"/>'''
    svg = '<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192" role="img" aria-label="'+html.escape(title,quote=True)+'"><defs>'+defs+'</defs>'+parts+'</svg>\n'
    source=ROOT/'png/apple.png'
    return svg, {'source':'png/apple.png','sourceSha256':hashlib.sha256(source.read_bytes()).hexdigest(),'strategy':'component-authored-reference-fitted-apple-with-compact-material-gradients'}
