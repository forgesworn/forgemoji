"""Measured avocado half: rind, flesh and a rounded recessed stone."""
import hashlib
import html
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
RIND='M133 12C146 9 160 18 166 32C175 53 171 80 170 104C169 132 162 154 144 169C125 182 99 182 78 183C53 183 31 174 22 153C10 129 19 100 36 82C53 65 75 55 91 39C107 23 120 10 133 12Z'
FLESH='M130 16C138 13 146 15 151 20C164 26 160 46 157 63L150 104C145 131 135 153 115 168C100 178 80 183 61 176C41 169 25 156 23 136C20 117 28 101 41 88C57 72 79 61 95 45C108 31 119 17 130 16Z'
PIT='M98 78C114 78 121 88 120 102C119 119 110 135 96 145C85 153 71 151 62 143C51 133 49 120 53 107C59 90 80 77 98 78Z'
def rebuild(title):
 defs='''<filter id="flesh-edge" x="0" y="0" width="192" height="192" filterUnits="userSpaceOnUse" color-interpolation-filters="sRGB"><feGaussianBlur in="SourceAlpha" stdDeviation="4" result="soft-alpha"/><feComposite in="SourceAlpha" in2="soft-alpha" operator="out" result="edge"/><feFlood flood-color="#4b9019" flood-opacity=".85"/><feComposite in2="edge" operator="in"/><feComposite in2="SourceGraphic" operator="over"/></filter><radialGradient id="rind" cx=".3" cy=".25" r=".95"><stop stop-color="#4c8020"/><stop offset=".45" stop-color="#326718"/><stop offset="1" stop-color="#173c11"/></radialGradient>
<radialGradient id="flesh" gradientUnits="userSpaceOnUse" cx="100" cy="81" r="111" gradientTransform="translate(0 -20.25) scale(1 1.25)"><stop stop-color="#fffba6"/><stop offset=".56" stop-color="#fff78e"/><stop offset=".76" stop-color="#e0ec65"/><stop offset=".9" stop-color="#b4d743"/><stop offset="1" stop-color="#78aa22"/></radialGradient>
<radialGradient id="pit" gradientUnits="userSpaceOnUse" cx="78" cy="101" r="38" gradientTransform="translate(0 -15.15) scale(1 1.15)"><stop stop-color="#d98a48"/><stop offset=".25" stop-color="#be6b31"/><stop offset=".6" stop-color="#98501c"/><stop offset=".85" stop-color="#733005"/><stop offset="1" stop-color="#542302"/></radialGradient>
<radialGradient id="pit-shine" gradientUnits="userSpaceOnUse" cx="78" cy="100" r="21" gradientTransform="translate(78 100) rotate(38) scale(.55 1) translate(-78 -100)"><stop stop-color="#ffe4b5" stop-opacity=".75"/><stop offset=".4" stop-color="#eebc8e" stop-opacity=".45"/><stop offset="1" stop-color="#d39565" stop-opacity="0"/></radialGradient>
<filter id="contact" x="-20%" y="-20%" width="140%" height="140%" color-interpolation-filters="sRGB"><feGaussianBlur stdDeviation="1.8"/></filter>
<clipPath id="rind-clip"><path d="'''+RIND+'''"/></clipPath>'''
 parts=f'<path d="{RIND}" fill="url(#rind)" stroke="#274813" stroke-width="1.2"/>'
 # Selected rind dimples follow the exposed strip, rather than a sampled surface.
 parts+='<g clip-path="url(#rind-clip)" fill="none" stroke="#102e0d" stroke-width="1" opacity=".38">'
 for x,y in [(165,39),(164,50),(167,62),(161,73),(166,82),(160,92),(164,105),(158,116),(158,129),(150,139),(144,150),(133,161),(120,171),(102,179),(154,54),(155,85),(151,119),(145,136),(131,157)]:
  parts+=f'<path d="M{x} {y}q-2 3 0 6q3-1 2-4"/>'
 parts+='</g>'+f'<path d="{FLESH}" fill="url(#flesh)" filter="url(#flesh-edge)" stroke="#5c9225" stroke-width="1.3"/>'
 parts+=f'<path d="{PIT}" transform="translate(0 2)" fill="#7d5a11" opacity=".6" filter="url(#contact)"/><path d="{PIT}" fill="url(#pit)" stroke="#733d10" stroke-width=".8"/><path d="{PIT}" fill="url(#pit-shine)"/>'
 parts+='<path d="M65 121Q69 109 81 96M74 119Q81 106 92 99M87 125Q99 114 108 98" fill="none" stroke="#e1a26a" stroke-width=".8" opacity=".17" stroke-linecap="round"/>'
 svg='<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192" role="img" aria-label="'+html.escape(title,quote=True)+'"><defs>'+defs+'</defs>'+parts+'</svg>\n'
 source=ROOT/'png/avocado.png'
 return svg,{'source':'png/avocado.png','sourceSha256':hashlib.sha256(source.read_bytes()).hexdigest(),'strategy':'component-authored-reference-fitted-avocado-with-compact-material-gradients'}
