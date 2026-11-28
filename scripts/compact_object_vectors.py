"""Key and gamepad contours, editable features and local material shading."""
from pathlib import Path
import hashlib
import html
from compact_food_vectors import edge_filter
ROOT=Path(__file__).resolve().parent.parent

def key():
 outline='M87 76C80 51 85 30 101 18C115 7 136 8 152 14C173 23 183 44 180 66C178 86 166 102 147 108C135 112 121 109 112 103Q106 100 104 107L99 118Q98 122 91 122L84 122Q79 123 79 130L79 136Q79 142 73 142H66Q61 142 61 148V155Q61 160 54 160H48Q43 160 43 167V174Q43 181 36 181H17Q12 181 12 175V156Q12 150 17 145Z'
 defs=edge_filter('gold-edge','#a35b00','.8','4')+'''<radialGradient id="metal" gradientUnits="userSpaceOnUse" cx="116" cy="39" r="116"><stop stop-color="#ffe76c"/><stop offset=".5" stop-color="#ffcf28"/><stop offset=".8" stop-color="#f3af0c"/><stop offset="1" stop-color="#d18b00"/></radialGradient>
<linearGradient id="bevel" x1="24" y1="159" x2="121" y2="35" gradientUnits="userSpaceOnUse"><stop stop-color="#fffba5"/><stop offset=".5" stop-color="#fff29d"/><stop offset="1" stop-color="#fff7a4" stop-opacity=".8"/></linearGradient>
<radialGradient id="head-shine" gradientUnits="userSpaceOnUse" cx="109" cy="30" r="29"><stop stop-color="#fff7a1" stop-opacity=".7"/><stop offset="1" stop-color="#ffeb62" stop-opacity="0"/></radialGradient>
<filter id="soft-gold" x="-25%" y="-25%" width="150%" height="150%" color-interpolation-filters="sRGB"><feGaussianBlur stdDeviation="1.1"/></filter><mask id="hole" maskUnits="userSpaceOnUse" x="0" y="0" width="192" height="192"><path d="M0 0H192V192H0Z" fill="#fff"/><ellipse cx="146" cy="44" rx="11.8" ry="12.1" fill="#000"/></mask>'''
 parts=f'<g mask="url(#hole)"><path d="{outline}" fill="url(#metal)" stroke="#ad6900" stroke-width="1.3" filter="url(#gold-edge)"/><path d="{outline}" fill="url(#head-shine)"/><ellipse cx="145" cy="43" rx="14.4" ry="14.4" fill="none" stroke="#9f5900" stroke-width="3.1" filter="url(#soft-gold)"/><ellipse cx="146" cy="44" rx="14.5" ry="15" fill="none" stroke="#a86a02" stroke-width="2.5"/><path d="M139 31C147 26 158 35 159 44C160 54 149 61 141 57" fill="none" stroke="#ffe678" stroke-width="1.6"/><path d="M18 169V155Q18 152 23 147L94 77C87 52 94 31 111 21C124 14 139 15 152 20" fill="none" stroke="url(#bevel)" stroke-width="2.2" stroke-linecap="round"/><path d="M27 166L87 105" fill="none" stroke="#a86b00" stroke-width="3.8" opacity=".65" filter="url(#soft-gold)" stroke-linecap="round"/><path d="M20 166L85 99" fill="none" stroke="#fff9ad" stroke-width="3.2" stroke-linecap="round"/></g>'
 return defs,parts

def gamepad():
 body='M72 48H120C129 38 143 37 153 43C166 51 173 73 177 96C180 113 184 136 177 146C172 155 161 153 153 147C143 138 137 127 129 121C109 125 85 125 64 121C55 128 50 139 39 147C30 154 17 155 13 145C6 130 12 105 15 87C19 66 24 49 39 43C51 37 63 38 72 48Z'
 defs=edge_filter('case-edge','#030406','.85','4')+edge_filter('cross-edge','#0a0b0c','.8','1.5')+'''<linearGradient id="case" x1="44" y1="49" x2="143" y2="152" gradientUnits="userSpaceOnUse"><stop stop-color="#66696c"/><stop offset=".3" stop-color="#45494c"/><stop offset=".65" stop-color="#2c2f33"/><stop offset="1" stop-color="#181a1d"/></linearGradient>
<radialGradient id="stick" cx=".36" cy=".25" r=".8"><stop stop-color="#74777a"/><stop offset=".6" stop-color="#4c4f52"/><stop offset="1" stop-color="#282a2d"/></radialGradient>
<radialGradient id="case-shine" gradientUnits="userSpaceOnUse" cx="67" cy="59" r="83" gradientTransform="translate(0 30.68) scale(1 .48)"><stop stop-color="#b7bec3" stop-opacity=".45"/><stop offset="1" stop-color="#7b848b" stop-opacity="0"/></radialGradient><radialGradient id="cross" cx=".3" cy=".15" r="1"><stop stop-color="#85888a"/><stop offset=".6" stop-color="#66696b"/><stop offset="1" stop-color="#333538"/></radialGradient>'''
 parts=f'<path d="{body}" fill="url(#case)" stroke="#141619" stroke-width="1.5" filter="url(#case-edge)"/><path d="{body}" fill="url(#case-shine)"/><path d="M25 67C29 52 38 46 47 46C56 43 61 46 69 51H122Q135 41 149 48" fill="none" stroke="#a1a5a6" stroke-width="1.6" opacity=".5" stroke-linecap="round"/>'
 cross='M46 60Q43 60 43 64V72H36Q32 72 32 76V81Q32 85 36 85H43V94Q43 98 47 98H53Q57 98 57 94V85H66Q71 85 71 81V76Q71 72 67 72H57V64Q57 60 53 60Z'
 parts+=f'<path d="{cross}" fill="#121416" stroke="#111" stroke-width="4"/><path d="{cross}" fill="url(#cross)" filter="url(#cross-edge)" stroke="#9da0a1" stroke-width=".6"/>'
 for x in [75,116]:
  parts+=f'<circle cx="{x}" cy="107" r="16.5" fill="#202226" stroke="#111315" stroke-width="1.2"/><circle cx="{x}" cy="106" r="12.7" fill="url(#stick)" stroke="#8c8e90" stroke-width="1"/><circle cx="{x}" cy="106" r="10.5" fill="none" stroke="#292c2f" stroke-width="1"/>'
 for name,x,y,light,mid,dark in [('yellow',137,64,'#fff986','#ffd512','#b58200'),('blue',123,79,'#71ecff','#0ab9ed','#006c9d'),('red',152,79,'#ff9b7d','#fb3034','#a60016'),('green',138,94,'#6eff9b','#15c765','#007d3b')]:
  defs+=f'<radialGradient id="{name}" cx=".3" cy=".23" r=".8"><stop stop-color="{light}"/><stop offset=".4" stop-color="{mid}"/><stop offset="1" stop-color="{dark}"/></radialGradient>'
  parts+=f'<ellipse cx="{x}" cy="{y}" rx="9.5" ry="9.3" fill="#131517"/><ellipse cx="{x}" cy="{y-1}" rx="7.7" ry="7.7" fill="url(#{name})"/><ellipse cx="{x-1.8}" cy="{y-4}" rx="2.8" ry="1.5" fill="{light}" opacity=".6"/>'
 return defs,parts

def rebuild(slug,title):
 defs,parts={'key':key,'gamepad':gamepad}[slug]()
 svg='<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192" role="img" aria-label="'+html.escape(title,quote=True)+'"><defs>'+defs+'</defs>'+parts+'</svg>\n'
 source=ROOT/'png'/f'{slug}.png'
 return svg,{'source':f'png/{slug}.png','sourceSha256':hashlib.sha256(source.read_bytes()).hexdigest(),'strategy':f'component-authored-reference-fitted-{slug}-with-compact-material-gradients'}
