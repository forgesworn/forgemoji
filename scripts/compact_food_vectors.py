"""Reference-measured stars, watermelon wedges and porcelain coffee cups.

Small component contours and material gradients replace sampled colour ramps.
"""
from pathlib import Path
import hashlib
import html
ROOT=Path(__file__).resolve().parent.parent
SLUGS={'star','watermelon','coffee'}

def edge_filter(key,colour,opacity='.45',radius='2'):
 return f'<filter id="{key}" x="0" y="0" width="192" height="192" filterUnits="userSpaceOnUse" color-interpolation-filters="sRGB"><feGaussianBlur in="SourceAlpha" stdDeviation="{radius}" result="soft"/><feComposite in="SourceAlpha" in2="soft" operator="out" result="edge"/><feFlood flood-color="{colour}" flood-opacity="{opacity}"/><feComposite in2="edge" operator="in"/><feComposite in2="SourceGraphic" operator="over"/></filter>'

def star():
 outline='M88 22Q96 10 104 22L127 63L172 68C182 69 184 76 177 84L145 119L153 165C155 177 149 181 138 175L96 155L54 175C43 181 37 177 39 165L47 119L15 84C8 76 10 69 20 68L65 63Z'
 defs=edge_filter('gold-edge','#d07800','.78','4')+'''<radialGradient id="gold" gradientUnits="userSpaceOnUse" cx="77" cy="65" r="117"><stop stop-color="#fff68a"/><stop offset=".4" stop-color="#ffe75c"/><stop offset=".66" stop-color="#ffc62a"/><stop offset="1" stop-color="#e99a09"/></radialGradient>
<radialGradient id="eye" cx=".36" cy=".22" r=".8"><stop stop-color="#402500"/><stop offset=".5" stop-color="#201000"/><stop offset="1" stop-color="#090400"/></radialGradient>
<radialGradient id="shine"><stop stop-color="#fffdd8" stop-opacity=".8"/><stop offset="1" stop-color="#fff4a0" stop-opacity="0"/></radialGradient>'''
 parts=f'<path d="{outline}" fill="url(#gold)" filter="url(#gold-edge)"/>'
 for x in [73,119]:
  parts+=f'<ellipse cx="{x}" cy="94" rx="7.1" ry="10.8" fill="url(#eye)"/><ellipse cx="{x-1.5}" cy="89.5" rx="2.1" ry="2.8" fill="#fff0b0" opacity=".77"/>'
 parts+='<path d="M80 112C90 119 101 119 110 112Q114 110 114 114C112 123 105 129 96 129C87 129 80 123 78 115Q77 111 80 112Z" fill="#291200"/><path d="M83 121Q96 129 109 121Q105 128 96 128Q87 128 83 121Z" fill="#a45b12" opacity=".55"/>'
 parts+='<ellipse cx="90" cy="43" rx="8" ry="17" fill="url(#shine)" opacity=".5"/>'
 return defs,parts

def watermelon():
 rind='M38 31C18 54 10 83 11 111C12 133 21 151 37 162C66 183 112 184 145 165C166 152 179 132 181 107Z'
 white='M38 31C21 58 17 84 20 109C23 132 35 147 56 157C89 173 129 166 151 147C162 137 172 121 175 104Z'
 flesh='M46 39C32 59 26 85 29 105C32 126 45 141 65 148C92 158 122 152 141 138C154 129 163 116 167 101Z'
 defs=edge_filter('rind-edge','#0f4909','.65','2.4')+edge_filter('melon-edge','#b71627','.33','2')+'''<linearGradient id="rind" x1="34" y1="72" x2="148" y2="163" gradientUnits="userSpaceOnUse"><stop stop-color="#71b623"/><stop offset=".5" stop-color="#439016"/><stop offset="1" stop-color="#175c10"/></linearGradient>
<linearGradient id="pith" x1="40" y1="62" x2="131" y2="152" gradientUnits="userSpaceOnUse"><stop stop-color="#f5ffc1"/><stop offset=".55" stop-color="#e9f6a8"/><stop offset="1" stop-color="#e2e79a"/></linearGradient>
<radialGradient id="pith-shine" gradientUnits="userSpaceOnUse" cx="98" cy="135" r="68"><stop stop-color="#ffffd9"/><stop offset=".65" stop-color="#f5f8b1"/><stop offset="1" stop-color="#d6e99a"/></radialGradient><radialGradient id="melon" gradientUnits="userSpaceOnUse" cx="69" cy="65" r="99"><stop stop-color="#ff6563"/><stop offset=".5" stop-color="#fa4148"/><stop offset="1" stop-color="#e71e36"/></radialGradient>
<radialGradient id="seed" cx=".33" cy=".25" r=".8"><stop stop-color="#936a51"/><stop offset=".3" stop-color="#56382c"/><stop offset=".7" stop-color="#291b18"/><stop offset="1" stop-color="#100d0d"/></radialGradient>'''
 defs+=f'<clipPath id="rind-clip"><path d="{rind}"/></clipPath>'
 parts=f'<path d="{rind}" fill="url(#rind)" filter="url(#rind-edge)"/>'
 parts+='<g clip-path="url(#rind-clip)"><path d="M17 90Q11 123 36 145L32 158Q15 144 11 124ZM42 153Q65 170 80 171L82 182Q54 180 40 168ZM94 170Q114 169 130 162L138 171Q119 181 97 182ZM151 147Q164 134 173 116L179 116Q174 142 162 154Z" fill="#1b6411" opacity=".65"/></g>'
 parts+=f'<path d="{white}" fill="url(#pith-shine)"/><path d="{flesh}" fill="url(#melon)" filter="url(#melon-edge)"/>'
 parts+='<path d="M40 34L177 104" fill="none" stroke="#ff8d83" stroke-width="2.1" stroke-linecap="round"/>'
 for x,y,angle in [(61,73,56),(66,101,40),(95,87,30),(96,118,10),(126,107,-10)]:
  parts+=f'<g transform="translate({x} {y}) rotate({angle})"><path d="M0-9C-2-7-6-2-6 2C-6 9 6 9 6 2C6-2 2-7 0-9Z" fill="#ff9984" opacity=".6" transform="translate(0 1) scale(1.13)"/><path d="M0-9C-2-7-6-2-6 2C-6 9 6 9 6 2C6-2 2-7 0-9Z" fill="url(#seed)"/><path d="M-1-5Q-4-1-3 2" fill="none" stroke="#c4a087" stroke-width=".85" opacity=".65" stroke-linecap="round"/></g>'
 return defs,parts

def coffee():
 cup='M31 84C31 111 38 141 55 159C69 173 106 174 122 160C138 147 146 113 148 84Z'
 handle='M144 96C157 84 177 88 179 102C183 121 164 133 142 136L145 123C158 122 169 115 169 105C168 98 157 99 146 108Z'
 defs=edge_filter('ceramic-edge','#5f4b3e','.5','2.1')+'''<linearGradient id="cup" x1="32" y1="108" x2="149" y2="128" gradientUnits="userSpaceOnUse"><stop stop-color="#bdb3a7"/><stop offset=".15" stop-color="#f4f0e9"/><stop offset=".39" stop-color="#fffefa"/><stop offset=".7" stop-color="#d6cec3"/><stop offset="1" stop-color="#a79b8c"/></linearGradient>
<radialGradient id="saucer" cx=".43" cy=".38" r=".65"><stop stop-color="#fcfbf4"/><stop offset=".65" stop-color="#e8e3da"/><stop offset=".88" stop-color="#c2b7aa"/><stop offset="1" stop-color="#eeeae3"/></radialGradient>
<linearGradient id="handle" x1="152" y1="96" x2="169" y2="128" gradientUnits="userSpaceOnUse"><stop stop-color="#fffdf7"/><stop offset=".55" stop-color="#ddd5ca"/><stop offset="1" stop-color="#a59988"/></linearGradient>
<radialGradient id="drink" cx=".4" cy=".3" r=".8"><stop stop-color="#68401d"/><stop offset=".45" stop-color="#47280f"/><stop offset="1" stop-color="#241005"/></radialGradient>
<linearGradient id="cup-base" x2="0" y2="1"><stop offset=".5" stop-color="#806d56" stop-opacity="0"/><stop offset="1" stop-color="#806d56" stop-opacity=".3"/></linearGradient><linearGradient id="steam" x2="0" y2="1"><stop stop-color="#fffaf0" stop-opacity="0"/><stop offset=".24" stop-color="#fffaf0" stop-opacity=".88"/><stop offset=".65" stop-color="#fffaf0" stop-opacity=".65"/><stop offset="1" stop-color="#fffaf0" stop-opacity="0"/></linearGradient>
<filter id="soft" x="-40%" y="-20%" width="180%" height="140%" color-interpolation-filters="sRGB"><feGaussianBlur stdDeviation="1.1"/></filter>'''
 parts='<ellipse cx="96" cy="150" rx="83" ry="31" fill="url(#saucer)" stroke="#b6a999" stroke-width="1.5"/><ellipse cx="96" cy="151" rx="66" ry="21" fill="none" stroke="#b9afa3" stroke-width="1.1"/><ellipse cx="91" cy="151" rx="49" ry="17" fill="#8c7863" opacity=".24"/>'
 parts+=f'<path d="{handle}" fill="url(#handle)" stroke="#a89c8e" stroke-width="1.1" filter="url(#ceramic-edge)"/><path d="{cup}" fill="url(#cup)" filter="url(#ceramic-edge)" stroke="#b5a89a" stroke-width="1.1"/>'
 parts+=f'<path d="{cup}" fill="url(#cup-base)"/>'
 parts+='<ellipse cx="89.5" cy="84" rx="58.5" ry="18.2" fill="#fffdf7" stroke="#b2a595" stroke-width="1.1"/><ellipse cx="90" cy="86" rx="50" ry="11.9" fill="url(#drink)" stroke="#d9cec0" stroke-width="1.3"/><path d="M45 85C65 76 100 77 128 83" fill="none" stroke="#8b5d32" stroke-width="1.6" opacity=".5"/><path d="M55 89Q76 92 99 89M96 81Q110 81 120 85" fill="none" stroke="#98704a" stroke-width=".8" opacity=".35"/>'
 parts+='<g fill="none" stroke="url(#steam)" stroke-linecap="round" filter="url(#soft)"><path d="M78 86C99 64 72 54 75 40C78 28 93 26 94 12" stroke-width="6"/><path d="M96 81C111 62 93 54 96 42C98 35 104 31 103 26" stroke-width="5"/></g>'
 return defs,parts

def rebuild(slug,title):
 defs,parts={'star':star,'watermelon':watermelon,'coffee':coffee}[slug]()
 svg='<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192" role="img" aria-label="'+html.escape(title,quote=True)+'"><defs>'+defs+'</defs>'+parts+'</svg>\n'
 source=ROOT/'png'/f'{slug}.png'
 return svg,{'source':f'png/{slug}.png','sourceSha256':hashlib.sha256(source.read_bytes()).hexdigest(),'strategy':f'component-authored-reference-fitted-{slug}-with-compact-material-gradients'}
