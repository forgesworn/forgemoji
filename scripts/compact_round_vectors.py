"""Doughnut, cookie and football authored as material surfaces and features."""
from pathlib import Path
import hashlib,html
from compact_food_vectors import edge_filter
ROOT=Path(__file__).resolve().parent.parent

def doughnut():
 body='M96 11C141 10 175 39 181 83C188 128 159 169 119 178C77 188 37 168 20 134C4 103 10 67 31 41C47 21 72 11 96 11Z'
 icing='M96 11C136 10 169 34 177 66C180 77 184 83 180 93C176 101 175 110 173 120C172 128 167 139 158 141C149 144 143 138 135 143C129 145 124 154 115 156C105 159 102 152 92 153C83 153 79 147 72 148C59 154 53 149 48 142C44 135 32 140 27 132C21 125 24 115 20 106C14 99 15 90 17 81C17 50 51 12 96 11Z'
 hole='M96 67C105 66 105 72 112 74C121 78 122 92 117 102C112 112 99 116 88 110C77 107 73 98 75 87C77 78 80 71 88 71Q92 68 96 67Z'
 defs=edge_filter('pastry-edge','#ab5706','.65','3')+edge_filter('icing-edge','#210900','.9','4')+'''<radialGradient id="pastry" gradientUnits="userSpaceOnUse" cx="64" cy="109" r="114"><stop stop-color="#ffdb78"/><stop offset=".45" stop-color="#ffbd44"/><stop offset=".8" stop-color="#e59a26"/><stop offset="1" stop-color="#b7660d"/></radialGradient>
<radialGradient id="chocolate" gradientUnits="userSpaceOnUse" cx="66" cy="47" r="118"><stop stop-color="#b46735"/><stop offset=".32" stop-color="#985026"/><stop offset=".7" stop-color="#68300f"/><stop offset="1" stop-color="#401b08"/></radialGradient>
<linearGradient id="inner-pastry" x2="0" y2="1"><stop stop-color="#9b5209"/><stop offset=".5" stop-color="#c7851c"/><stop offset="1" stop-color="#e6ad3c"/></linearGradient><radialGradient id="icing-shine" gradientUnits="userSpaceOnUse" cx="46" cy="55" r="37"><stop stop-color="#e6a27c" stop-opacity=".38"/><stop offset="1" stop-color="#c88755" stop-opacity="0"/></radialGradient>'''
 opening='M96 79C106 78 115 84 115 93C115 102 106 108 96 107C86 108 78 102 78 93C78 85 86 80 96 79Z'
 defs+=f'<mask id="hole" maskUnits="userSpaceOnUse" x="0" y="0" width="192" height="192"><path d="M0 0H192V192H0Z" fill="#fff"/><path d="{opening}" fill="#000"/></mask>'
 parts=f'<g mask="url(#hole)"><path d="{body}" fill="url(#pastry)" filter="url(#pastry-edge)"/><path d="{icing}" fill="url(#chocolate)" stroke="#52220c" stroke-width="1" filter="url(#icing-edge)"/><path d="{icing}" fill="url(#icing-shine)"/><path d="{hole}" fill="url(#inner-pastry)" stroke="#542504" stroke-width="3" filter="url(#pastry-edge)"/></g>'
 sprinkles=[(37,51,-47,'pink'),(58,57,42,'purple'),(70,35,-45,'purple'),(104,28,4,'blue'),(96,46,-58,'yellow'),(116,53,-48,'yellow'),(137,34,25,'pink'),(147,56,9,'purple'),(162,81,43,'yellow'),(138,76,0,'purple'),(43,80,43,'blue'),(33,104,-40,'purple'),(61,105,12,'pink'),(76,125,-42,'yellow'),(101,135,64,'purple'),(123,118,-50,'pink'),(147,110,58,'blue')]
 for name,light,mid,dark in [('pink','#ffb9a6','#ff765f','#c44030'),('purple','#f6b7ff','#c975de','#8440a0'),('blue','#d0ffff','#55d8e8','#20909d'),('yellow','#fff8af','#ffe349','#d99406')]:
  defs+=f'<linearGradient id="{name}" x2="0" y2="1"><stop stop-color="{light}"/><stop offset=".5" stop-color="{mid}"/><stop offset="1" stop-color="{dark}"/></linearGradient>'
 for x,y,a,c in sprinkles:
  parts+=f'<g transform="translate({x} {y}) rotate({a})"><rect x="-7.5" y="-3" width="15" height="7" rx="3.5" fill="#321500" opacity=".3"/><rect x="-7.5" y="-4" width="15" height="7" rx="3.5" fill="url(#{c})"/><path d="M-4-2H3" stroke="#fff" stroke-opacity=".32" stroke-width="1.1" stroke-linecap="round"/></g>'
 return defs,parts

def cookie():
 body='M96 11C140 10 176 43 181 86C187 131 158 170 117 179C74 189 34 169 19 134C1 96 18 52 49 27C62 17 80 11 96 11Z'
 defs=edge_filter('baked-edge','#a9580c','.6','4')+edge_filter('chip-edge','#281003','.7','1.5')+'''<radialGradient id="biscuit" gradientUnits="userSpaceOnUse" cx="74" cy="66" r="122"><stop stop-color="#ffdc88"/><stop offset=".45" stop-color="#f5c16a"/><stop offset=".75" stop-color="#e2a34b"/><stop offset="1" stop-color="#b87325"/></radialGradient>
<radialGradient id="chip" cx=".32" cy=".22" r=".9"><stop stop-color="#af6c43"/><stop offset=".4" stop-color="#703b20"/><stop offset=".8" stop-color="#46200e"/><stop offset="1" stop-color="#2e1206"/></radialGradient>
<radialGradient id="pore"><stop stop-color="#a96524" stop-opacity=".7"/><stop offset=".55" stop-color="#bd823c" stop-opacity=".5"/><stop offset="1" stop-color="#d69d53" stop-opacity="0"/></radialGradient>
<clipPath id="cookie-clip"><path d="'''+body+'''"/></clipPath>'''
 parts=f'<path d="{body}" fill="url(#biscuit)" filter="url(#baked-edge)"/>'
 # The reference has broad baked pores, with finer crumb kept below chip scale.
 pores=[(37,73,7),(53,84,6),(80,94,9),(102,60,8),(122,69,6),(108,114,6),(48,145,7),(123,148,8),(97,161,5),(152,103,5),(158,142,4),(83,24,6),(47,41,4),(27,125,4),(147,56,4)]
 for x,y,r in pores:parts+=f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.9}" fill="url(#pore)"/>'
 parts+='<g clip-path="url(#cookie-clip)">'
 import random
 rng=random.Random(17)
 for _ in range(100):
  x,y=rng.uniform(15,179),rng.uniform(15,179);r=rng.uniform(.45,1.2)
  parts+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{rng.choice(["#af762d","#ffe8a4"])}" opacity=".19"/>'
 parts+='</g>'
 chips=['M58 39C66 32 75 32 76 38C77 47 74 58 67 65C58 73 46 66 44 58C43 50 48 43 58 39Z','M128 31C133 27 139 30 143 37C147 45 144 51 136 52C128 53 120 49 120 43C120 38 123 33 128 31Z','M157 68C162 65 166 71 166 76C167 81 161 85 156 82C151 80 153 72 157 68Z','M37 92C43 87 49 90 51 98C54 107 52 117 46 121C39 125 28 119 26 112C24 105 30 98 37 92Z','M124 80C133 76 139 90 142 98C145 107 136 115 126 113C115 111 109 103 111 95C113 88 118 83 124 80Z','M81 122C85 120 89 122 92 128C95 134 104 142 100 148C95 157 76 157 68 149C62 141 72 130 81 122Z','M150 119C156 117 162 122 160 129C158 138 149 141 144 134C141 128 144 122 150 119Z']
 for d in chips:parts+=f'<path d="{d}" fill="url(#chip)" filter="url(#chip-edge)" stroke="#612d12" stroke-width=".8"/>'
 for x,y,rx,ry in [(59,44,7,9),(131,35,5,5),(158,71,3,4),(37,99,6,7),(123,90,7,8),(80,131,7,6),(150,124,4,4)]:
  defs+=f'<radialGradient id="chip-light-{x}"><stop stop-color="#e5aa7b" stop-opacity=".45"/><stop offset="1" stop-color="#c18b5d" stop-opacity="0"/></radialGradient>'
  parts+=f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="url(#chip-light-{x})"/>'
 return defs,parts

def football():
 defs=edge_filter('ball-edge','#3b3b39','.58','3')+edge_filter('panel-edge','#040a0c','.62','1.5')+'''<radialGradient id="leather" gradientUnits="userSpaceOnUse" cx="66" cy="54" r="129"><stop stop-color="#fffffc"/><stop offset=".5" stop-color="#f2f0eb"/><stop offset=".8" stop-color="#d0cec7"/><stop offset="1" stop-color="#8e8e87"/></radialGradient>
<radialGradient id="black" gradientUnits="userSpaceOnUse" cx="64" cy="41" r="125"><stop stop-color="#646665"/><stop offset=".45" stop-color="#3c3f3f"/><stop offset=".8" stop-color="#222626"/><stop offset="1" stop-color="#111617"/></radialGradient>
<clipPath id="ball-clip"><circle cx="96" cy="96" r="86.5"/></clipPath>'''
 parts='<circle cx="96" cy="96" r="86.5" fill="url(#leather)" stroke="#797b76" stroke-width="1.1" filter="url(#ball-edge)"/>'
 patches=['M65 15Q87 7 108 12L115 28L86 38L61 28Z','M85 69L117 89L109 122L75 125L59 93Z','M146 43L164 43Q181 63 180 84L169 95L148 74Z','M16 63L29 53L32 83L20 108L8 94Z','M33 143L57 149L66 176L52 183L30 165Z','M131 139L157 128L166 150L150 173L121 169Z']
 parts+='<g clip-path="url(#ball-clip)">'
 for i,(d,cx,cy,r) in enumerate(zip(patches,[76,78,154,22,42,137],[14,82,54,65,150,145],[40,49,41,34,40,43])):
  defs+=f'<radialGradient id="panel-{i}" gradientUnits="userSpaceOnUse" cx="{cx}" cy="{cy}" r="{r}"><stop stop-color="#626767"/><stop offset=".4" stop-color="#373d3e"/><stop offset=".8" stop-color="#222728"/><stop offset="1" stop-color="#111718"/></radialGradient>'
  parts+=f'<path d="{d}" fill="url(#panel-{i})" filter="url(#panel-edge)" stroke="#252827" stroke-width="1.8" stroke-linejoin="round"/>'

 seams=['M61 28L35 45L29 53','M86 38L85 69','M115 28L140 33L146 43','M148 74L117 89','M169 95L171 119L157 128','M109 122L131 139','M75 125L57 149','M59 93L32 83','M20 108L24 131L33 143','M66 176L95 183L121 169']
 for d in seams:parts+=f'<path d="{d}" fill="none" stroke="#898b84" stroke-width="1.5" stroke-linejoin="round"/>'
 parts+='</g>'
 return defs,parts

def rebuild(slug,title):
 defs,parts={'doughnut':doughnut,'cookie':cookie,'football':football}[slug]()
 svg='<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192" role="img" aria-label="'+html.escape(title,quote=True)+'"><defs>'+defs+'</defs>'+parts+'</svg>\n'
 source=ROOT/'png'/f'{slug}.png'
 return svg,{'source':f'png/{slug}.png','sourceSha256':hashlib.sha256(source.read_bytes()).hexdigest(),'strategy':f'component-authored-reference-fitted-{slug}-with-compact-material-gradients'}
