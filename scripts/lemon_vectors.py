"""Compact lemon, with separate waxy peel, folded leaf and stalk."""
import hashlib
import html
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
FRUIT='M140 39C158 44 170 64 171 88C173 117 162 141 144 160C126 177 99 185 74 181C63 180 55 181 49 182C42 184 37 180 37 173C38 167 33 162 29 155C25 151 24 147 24 144C16 124 20 100 28 82C40 57 60 42 84 35C105 29 124 30 140 39Z'
LEAF='M21 67C32 47 44 26 67 16C88 6 111 13 131 24C137 27 145 29 148 29C128 35 126 42 114 50C91 66 60 71 21 67Z'
def rebuild(title):
 defs='''<filter id="edge-depth" x="0" y="0" width="192" height="192" filterUnits="userSpaceOnUse" color-interpolation-filters="sRGB"><feGaussianBlur in="SourceAlpha" stdDeviation="3" result="soft-alpha"/><feComposite in="SourceAlpha" in2="soft-alpha" operator="out" result="edge"/><feFlood flood-color="#b47e00" flood-opacity=".38"/><feComposite in2="edge" operator="in"/><feComposite in2="SourceGraphic" operator="over"/></filter><radialGradient id="peel" gradientUnits="userSpaceOnUse" cx="76" cy="80" r="112" gradientTransform="translate(0 -8) scale(1 1.1)"><stop stop-color="#fff393"/><stop offset=".35" stop-color="#ffe751"/><stop offset=".55" stop-color="#ffda16"/><stop offset=".78" stop-color="#eeb900"/><stop offset="1" stop-color="#c69700"/></radialGradient>
<radialGradient id="leaf" gradientUnits="userSpaceOnUse" cx="81" cy="32" r="69" gradientTransform="translate(0 15) scale(1 .55)"><stop stop-color="#77c743"/><stop offset=".45" stop-color="#58a82a"/><stop offset=".8" stop-color="#358514"/><stop offset="1" stop-color="#21680d"/></radialGradient>
<linearGradient id="stem" x1="140" y1="35" x2="151" y2="40" gradientUnits="userSpaceOnUse"><stop stop-color="#1f6b0b"/><stop offset=".45" stop-color="#5caa20"/><stop offset="1" stop-color="#236806"/></linearGradient>
<radialGradient id="glow" gradientUnits="userSpaceOnUse" cx="76" cy="83" r="31" gradientTransform="translate(0 -41.5) scale(1 1.5)"><stop stop-color="#fffedb" stop-opacity=".65"/><stop offset="1" stop-color="#fff8a4" stop-opacity="0"/></radialGradient>
<radialGradient id="leaf-shine" gradientUnits="userSpaceOnUse" cx="77" cy="31" r="43" gradientTransform="translate(0 19) scale(1 .39)"><stop stop-color="#a1d962" stop-opacity=".6"/><stop offset="1" stop-color="#74b73c" stop-opacity="0"/></radialGradient><linearGradient id="crease" x1="26" y1="66" x2="134" y2="27" gradientUnits="userSpaceOnUse"><stop stop-color="#206b0c"/><stop offset=".5" stop-color="#4c9725"/><stop offset="1" stop-color="#43891b"/></linearGradient>'''
 parts=f'''<path d="{FRUIT}" fill="url(#peel)" filter="url(#edge-depth)" stroke="#d9ab0b" stroke-width="1.3"/>
<path d="{FRUIT}" fill="url(#glow)"/>
<path d="M138 46L146 28C149 23 155 23 157 27C158 30 154 36 151 42L147 49Z" fill="url(#stem)" stroke="#35780c" stroke-width=".8"/>
<ellipse cx="152" cy="28" rx="4.5" ry="3.5" fill="#75b42e"/>
<path d="{LEAF}" fill="url(#leaf)" stroke="#347d16" stroke-width="1.3"/>
<path d="{LEAF}" fill="url(#leaf-shine)"/>
<path d="M24 66C53 42 89 29 134 28" fill="none" stroke="url(#crease)" stroke-width="1.3"/>
<path d="M49 48Q44 35 59 23M70 38Q65 24 77 17M91 32Q96 22 108 24M70 39Q81 47 84 57M48 49Q55 59 60 65" fill="none" stroke="#378517" stroke-opacity=".28" stroke-width="1"/>
<path d="M29 105C24 125 29 146 41 159" fill="none" stroke="#fff45a" stroke-opacity=".45" stroke-width="2" stroke-linecap="round"/>'''
 # Sparse, deterministic pores in the bright peel patch; geometry stays semantic.
 pores=[(66,79,1.2),(73,78,1),(82,79,.9),(61,86,1),(70,85,1.3),(78,86,1),(85,88,.8),(62,94,.8),(72,95,1),(79,98,.8),(57,99,.7),(66,104,.8),(74,105,.7),(89,79,.7)]
 parts+=''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.65}" fill="#fff9c4" opacity=".55" transform="rotate(-35 {x} {y})"/>' for x,y,r in pores)
 svg='<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192" role="img" aria-label="'+html.escape(title,quote=True)+'"><defs>'+defs+'</defs>'+parts+'</svg>\n'
 source=ROOT/'png/lemon.png'
 return svg,{'source':'png/lemon.png','sourceSha256':hashlib.sha256(source.read_bytes()).hexdigest(),'strategy':'component-authored-reference-fitted-lemon-with-compact-material-gradients'}
