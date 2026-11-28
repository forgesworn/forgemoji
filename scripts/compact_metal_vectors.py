"""Camera optics and trophy metal with explicit material contours."""
from pathlib import Path
import hashlib,html
from compact_layered_food_vectors import radial,linear,path
from compact_food_vectors import edge_filter
from owner_details import trophy_engraving
ROOT=Path(__file__).resolve().parent.parent

def camera():
 metal=[('0','#66696f'),('.12','#dbdee3'),('.25','#f1f2f5'),('.45','#bfc2c9'),('.73','#a4a6ad'),('.9','#e4e6e8'),('1','#54565b')]
 defs=linear('metal',metal,'0','0','1','.2')+radial('grip','#515255','#28292b','#17181a',r='.76')+edge_filter('metal-edge','#47494e','.6','1.25')+radial('lens','#33444c','#0d161c','#020709',r='.65')+radial('glass','#54d4ff','#124d9d','#03131e',cx='.3',cy='.2',r='.75')+radial('inner','#50449b','#171e50','#051226',cx='.44',cy='.35',r='.69')+radial('button','#575b62','#2d3035','#0b0c0f',r='.7')+radial('red','#ff7071','#ec1116','#8d0308',r='.7')
 defs+=radial('panel','#e5e6ea','#b9bbc2','#868890',cx='.25',cy='.18',r='1')+linear('hump',[('0','#9b9da3'),('.12','#eeeff1'),('.28','#c9cbd2'),('1','#85878e')])+ '<radialGradient id="ring" cx=".44" cy=".38" r=".64"><stop offset=".55" stop-color="#a5a7b0"/><stop offset=".7" stop-color="#d9dce2"/><stop offset=".82" stop-color="#eeeeef"/><stop offset=".92" stop-color="#92949e"/><stop offset="1" stop-color="#5b5d65"/></radialGradient>'
 defs+='<filter id="optics-soft" x="60" y="65" width="90" height="90" filterUnits="userSpaceOnUse" color-interpolation-filters="sRGB"><feGaussianBlur stdDeviation="1.25"/></filter>'
 defs+='<radialGradient id="blue-shine"><stop stop-color="#d2ffff" stop-opacity=".95"/><stop offset=".5" stop-color="#59c8ff" stop-opacity=".6"/><stop offset="1" stop-color="#287ce2" stop-opacity="0"/></radialGradient><radialGradient id="violet-shine"><stop stop-color="#bb8aff" stop-opacity=".8"/><stop offset="1" stop-color="#462dc3" stop-opacity="0"/></radialGradient><linearGradient id="coating"><stop stop-color="#4058d2" stop-opacity="0"/><stop offset=".4" stop-color="#846de2" stop-opacity=".65"/><stop offset=".7" stop-color="#16478d" stop-opacity=".2"/><stop offset="1" stop-color="#49c6bb" stop-opacity=".8"/></linearGradient>'
 hump='M73 54L84 34Q89 26 99 27L131 27Q140 27 145 37L153 53Z'
 body='M25 50H168Q181 50 181 64V153Q181 165 168 166H24Q11 165 11 153V64Q11 51 25 50Z'
 parts=path(hump,'hump','metal-edge')+'<rect x="28" y="40" width="29" height="12" rx="4" fill="url(#button)"/><path d="M32 43H53" stroke="#93969b" stroke-width="1.4" opacity=".6"/>'+path(body,'panel','metal-edge')
 parts+=path('M12 77L180 77L180 147Q180 151 175 152H18Q12 152 12 146Z','grip')+'<path d="M13 76H180" stroke="#45464b" stroke-width="1.4"/><path d="M16 152H177" stroke="#e6e7e9" stroke-width="1.1" opacity=".75"/>'
 parts+='<ellipse cx="105" cy="113" rx="48" ry="49" fill="url(#ring)" filter="url(#metal-edge)"/><ellipse cx="105" cy="113" rx="39" ry="40" fill="url(#lens)"/><ellipse cx="105" cy="113" rx="29" ry="29" fill="url(#glass)"/><ellipse cx="107" cy="118" rx="23" ry="23" fill="url(#inner)"/><ellipse cx="105" cy="113" rx="26.3" ry="27" fill="url(#coating)" opacity=".65" filter="url(#optics-soft)"/><ellipse cx="93" cy="98" rx="12" ry="17" transform="rotate(38 93 98)" fill="url(#blue-shine)"/><ellipse cx="102" cy="110" rx="14" ry="16" fill="url(#violet-shine)"/><ellipse cx="104" cy="116" rx="11" ry="12" fill="#141d44" opacity=".55" filter="url(#optics-soft)"/><ellipse cx="98" cy="105" rx="2" ry="2.8" transform="rotate(38 98 105)" fill="#c9cfff" opacity=".8"/>'
 parts+='<ellipse cx="159" cy="67" rx="6.4" ry="6.5" fill="#58585e"/><ellipse cx="159" cy="67" rx="5" ry="5.4" fill="url(#red)"/><path d="M61 105C65 81 79 69 100 67" fill="none" stroke="#f4f5f7" stroke-width="1.9" opacity=".65"/>'
 return defs,parts

def trophy():
 defs=linear('gold',[('0','#ba7000'),('.12','#ffdc24'),('.27','#fff07a'),('.43','#ffcf12'),('.65','#eda300'),('.86','#cb8000'),('1','#a45b00')],'0','0','1','0')+radial('handle','#fff19a','#ffd519','#b87000',r='.68')+radial('wood','#986044','#713b21','#3e1a0c',r='.75')+linear('pedestal',[('0','#421c0d'),('.18','#955b39'),('.4','#703c25'),('.85','#602b16'),('1','#351409')],'0','0','1','0')+edge_filter('gold-edge','#a56900','.65','2.8')+edge_filter('wood-edge','#32150b','.7','1.1')
 left='M48 24C18 13 8 30 12 51C16 73 34 93 60 102L57 90C37 80 23 65 23 48C22 35 28 29 41 35L48 43Z'
 right='M145 24C175 12 186 28 183 47C179 70 162 92 133 103L137 91C155 82 169 65 171 48C174 33 165 29 153 35L146 43Z'
 bowl='M44 19C43 9 149 8 149 19L148 43C147 74 134 108 113 113C103 115 91 115 83 112C58 106 45 75 44 43Z'
 parts=path(left,'handle','gold-edge')+path(right,'handle','gold-edge')
 parts+=path('M55 141C55 133 137 133 137 142L141 168L52 168Z','pedestal','wood-edge')+path('M50 165H141Q147 165 146 173L146 176Q145 180 137 180H54Q46 180 46 175L46 171Q46 166 50 165Z','wood','wood-edge')
 parts+=path('M83 109L112 109C107 123 111 133 122 135C128 136 127 140 124 141L71 141Q66 140 69 135C81 132 85 123 83 109Z','gold','gold-edge')+path(bowl,'gold','gold-edge')
 parts+='<ellipse cx="96.5" cy="19" rx="52.5" ry="7.5" fill="#ffc80b"/><ellipse cx="96.5" cy="19" rx="44.5" ry="4.4" fill="#9d5c00"/><path d="M51 20C69 26 127 26 142 20" fill="none" stroke="#fff385" stroke-width="1.6"/><path d="M52 24Q54 83 75 100" fill="none" stroke="#ffe876" stroke-width="1.5" opacity=".55"/><rect x="72" y="149" width="48" height="19" rx="2" fill="url(#gold)" stroke="#b37714" stroke-width="1.2"/><path d="M74 151H118M74 151V165" fill="none" stroke="#fff2a0" stroke-width="1.1"/>'
 parts+=trophy_engraving()
 return defs,parts

def rebuild(slug,title):
 defs,parts={'camera':camera,'trophy':trophy}[slug]()
 svg='<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192" role="img" aria-label="'+html.escape(title,quote=True)+'"><defs>'+defs+'</defs>'+parts+'</svg>\n'
 source=ROOT/'png'/f'{slug}.png'
 return svg,{'source':f'png/{slug}.png','sourceSha256':hashlib.sha256(source.read_bytes()).hexdigest(),'strategy':f'component-authored-reference-fitted-{slug}-with-metal-volume-and-native-features'}
