"""Four expressive faces: fitted outlines, warm volume and translucent tears."""
from pathlib import Path
import hashlib,html
from compact_layered_food_vectors import radial,linear,path
from compact_food_vectors import edge_filter
ROOT=Path(__file__).resolve().parent.parent
SLUGS={'love','pleading','rolling-laughter','tears-of-joy'}

def materials():
 defs=radial('face','#fff998','#ffdc43','#ce7b00',cx='.43',cy='.3',r='.72')+edge_filter('face-edge','#c46c00','.72','5')+radial('brown','#6e3700','#3a1900','#1d0e00',cx='.45',cy='.35',r='.8')+edge_filter('feature-edge','#894900','.55','1.0')+radial('heart','#ff7c84','#fa2039','#ac0520',r='.72')+edge_filter('heart-edge','#990018','.72','3.0')+radial('eye','#091b26','#020609','#000204',cx='.4',cy='.35',r='.8')+radial('tear','#a9f9ff','#1bcdf8','#0276b7',cx='.4',cy='.25',r='.7')+edge_filter('tear-edge','#006394','.6','1.5')
 defs+='<radialGradient id="face-rim" cx=".5" cy=".5" r=".5"><stop offset=".7" stop-color="#bf6d00" stop-opacity="0"/><stop offset=".88" stop-color="#bf6d00" stop-opacity=".04"/><stop offset=".97" stop-color="#bf6d00" stop-opacity=".2"/><stop offset="1" stop-color="#bf6d00" stop-opacity=".6"/></radialGradient>'
 defs+='<radialGradient id="head-shine"><stop stop-color="#ffffc3" stop-opacity=".45"/><stop offset="1" stop-color="#fff6a1" stop-opacity="0"/></radialGradient><radialGradient id="blush"><stop stop-color="#fa8c17" stop-opacity=".55"/><stop offset="1" stop-color="#ffb31e" stop-opacity="0"/></radialGradient><radialGradient id="heart-shine"><stop stop-color="#ffd5d5" stop-opacity=".8"/><stop offset="1" stop-color="#ff91a0" stop-opacity="0"/></radialGradient><radialGradient id="eye-blue" cx=".5" cy=".92" r=".58"><stop stop-color="#547e9c" stop-opacity=".9"/><stop offset=".6" stop-color="#25445a" stop-opacity=".5"/><stop offset="1" stop-color="#122533" stop-opacity="0"/></radialGradient>'
 defs+=linear('mouth',[('0','#3c1703'),('.5','#441b05'),('.8','#8b2b13'),('1','#b04827')])+linear('teeth',[('0','#fff'),('.55','#fafafb'),('1','#bec0c4')])+ '<filter id="shine-soft" x="-30%" y="-30%" width="160%" height="160%" color-interpolation-filters="sRGB"><feGaussianBlur stdDeviation=".6"/></filter>'
 return defs

def face(slug):
 if slug=='love':cx,cy,rx,ry=100,96,80,79
 elif slug=='pleading':cx,cy,rx,ry=96,96,85,84
 elif slug=='rolling-laughter':cx,cy,rx,ry=91,96,81,80
 else:cx,cy,rx,ry=96,96,78,77
 return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="url(#face)" filter="url(#face-edge)"/><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="url(#face-rim)"/><ellipse cx="{cx-9}" cy="{cy-48}" rx="42" ry="25" fill="url(#head-shine)"/>'

def heart(x,y,k,a):
 d='M0-11C-8-29-31-22-29-5C-28 11-12 22 0 29C12 22 28 11 29-5C31-23 8-29 0-11Z'
 # Bounds are in this component's own coordinates, including negative lobes.
 return f'<g transform="translate({x} {y}) rotate({a}) scale({k})">'+path(d,'heart','heart-edge')+'<ellipse cx="-12" cy="-12" rx="10" ry="6" transform="rotate(-20 -12 -12)" fill="url(#heart-shine)"/></g>'

def love():
 parts=face('love')
 for x,y in [(57,104),(143,103)]:parts+=f'<ellipse cx="{x}" cy="{y}" rx="17" ry="16" fill="url(#blush)"/>'
 for d in ['M49 72C57 62 69 59 73 63C77 68 71 68 65 68C58 69 53 72 50 74Q46 76 49 72Z','M125 63C130 59 143 61 149 70Q152 75 149 74C141 68 133 68 127 68Q121 67 125 63Z','M56 96C56 89 63 82 72 83C81 83 86 90 87 96Q88 101 83 98C75 93 68 94 61 98Q55 102 56 96Z','M111 95C114 79 137 79 143 93Q147 102 141 98C131 93 122 94 115 98Q109 102 111 95Z','M77 125Q100 138 120 126Q125 123 121 130C116 141 109 144 100 143C88 143 81 137 77 130Q73 123 77 125Z']:
  parts+=path(d,'brown','feature-edge')
 parts+=heart(157,38,.88,10)+heart(37,137,.9,-12)+heart(154,146,.83,12)
 return parts

def pleading():
 parts=face('pleading')
 for d in ['M42 66C52 63 59 60 65 53Q70 49 70 54C68 67 56 71 45 72Q39 72 42 66Z','M122 54Q120 48 126 53C133 60 139 63 148 65Q155 67 151 71C141 74 126 67 122 54Z']:
  parts+=path(d,'brown','feature-edge')
 for x in [64,128]:
  parts+=f'<ellipse cx="{x}" cy="97" rx="24" ry="25" fill="url(#eye)"/><ellipse cx="{x}" cy="97" rx="22" ry="23" fill="url(#eye-blue)"/><path d="M{x-20} 109Q{x} 128 {x+20} 109" fill="none" stroke="#cad9df" stroke-width="1.2" opacity=".8"/><ellipse cx="{x-5}" cy="87" rx="10.4" ry="9.3" transform="rotate(-30 {x-5} 87)" fill="#fff"/><circle cx="{x+7}" cy="105" r="5.2" fill="#fff"/>'
 parts+=path('M78 142C80 129 96 126 103 131C111 134 116 143 113 145C110 147 105 141 96 141C85 141 83 146 80 146Q77 146 78 142Z','brown','feature-edge')
 return parts

def tear(d,highlight):
 return path(d,'tear','tear-edge')+f'<path d="{highlight}" fill="#d9ffff" opacity=".77" filter="url(#shine-soft)"/>'

def laugh(slug):
 parts=face(slug)
 if slug=='tears-of-joy':
  features=['M40 72C43 63 51 57 60 57Q66 57 63 61C55 66 45 69 41 73Q38 76 40 72Z','M131 60C138 56 150 66 154 73Q157 78 153 76C148 71 141 66 133 64Q127 63 131 60Z','M48 94C53 77 73 79 82 88Q88 96 82 97C71 92 60 92 51 96Q45 99 48 94Z','M110 94C115 78 137 78 145 92Q149 99 143 96C132 91 121 92 113 97Q108 99 110 94Z']
  mouth='M49 109C77 118 115 119 143 109Q149 107 147 116C145 139 125 153 104 153C81 155 58 143 51 124Q46 109 49 109Z'
  teeth='M52 112C83 121 116 121 144 112L142 122C114 133 79 132 54 122Z'
  tears=[('M44 99C31 109 12 116 11 129C9 144 24 153 35 144C43 136 42 114 46 103Q48 97 44 99Z','M41 103Q26 114 23 125C31 116 37 112 41 103Z'),('M150 99C163 108 178 115 182 127C187 141 174 152 161 145C152 140 148 124 148 102Q147 97 150 99Z','M151 103Q157 116 170 121C162 112 156 107 151 103Z')]
 else:
  features=['M40 84C49 81 60 82 69 82Q75 82 74 87C71 95 62 106 56 112Q50 118 53 110L61 92L39 90Q33 88 40 84Z','M101 70C108 62 112 51 118 43Q126 34 121 48L111 66L129 68Q138 71 130 74L110 77Q99 79 101 70Z']
  mouth='M53 125C81 114 112 96 136 78Q141 75 143 82C153 111 136 143 109 151C87 158 66 145 56 135Q48 129 53 125Z'
  teeth='M57 127C87 116 116 99 139 82L141 93C119 112 90 129 66 135Z'
  tears=[('M41 115C28 124 12 134 13 147C13 162 26 168 37 159C46 151 45 128 45 119Q46 111 41 115Z','M41 119Q24 132 23 142C31 131 37 125 41 119Z'),('M140 64C155 62 171 62 178 71C190 86 175 98 162 91C152 85 142 73 137 67Q135 64 140 64Z','M142 66Q153 71 169 70C158 66 149 65 142 66Z')]
 for d in features:parts+=path(d,'brown','feature-edge')
 parts+=path(mouth,'mouth','feature-edge')+path(teeth,'teeth')
 for d,h in tears:parts+=tear(d,h)
 return parts

def rebuild(slug,title):
 defs=materials().replace('<filter id="heart-edge" x="0" y="0" width="192" height="192"','<filter id="heart-edge" x="-36" y="-32" width="72" height="70"')
 parts=love() if slug=='love' else pleading() if slug=='pleading' else laugh(slug)
 svg='<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192" role="img" aria-label="'+html.escape(title,quote=True)+'"><defs>'+defs+'</defs>'+parts+'</svg>\n'
 source=ROOT/'png'/f'{slug}.png'
 return svg,{'source':f'png/{slug}.png','sourceSha256':hashlib.sha256(source.read_bytes()).hexdigest(),'strategy':f'component-authored-reference-fitted-{slug}-expression-with-warm-face-volume'}
