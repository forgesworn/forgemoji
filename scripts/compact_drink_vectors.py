"""Fitted glass silhouettes, continuous metal reflections and golden liquids."""
from pathlib import Path
import hashlib,html,random
from compact_layered_food_vectors import radial,linear,path
from compact_food_vectors import edge_filter
ROOT=Path(__file__).resolve().parent.parent

def glass_defs():
 return linear('glass',[('0','#7d7c7b'),('.12','#e3e3e2'),('.25','#fff'),('.46','#c8c9cb'),('.72','#ececee'),('.9','#aaa9ab'),('1','#6e6d70')],'0','0','1','0')+radial('foam','#fffdf0','#f4e8cf','#c4a57e',r='.76')+linear('amber',[('0','#db8800'),('.16','#ffd85b'),('.3','#ffe871'),('.46','#ffcc26'),('.75','#ffb80a'),('1','#d57b00')],'0','0','1','0')+radial('bubble','#ffeda1','#ffd748','#e9a000')+edge_filter('glass-edge','#565150','.55','1.4')+edge_filter('foam-edge','#b6966e','.4','1.5')
def bubbles(count,bounds,seed):
 rng=random.Random(seed);out=''
 for _ in range(count):
  x,y=rng.uniform(bounds[0],bounds[2]),rng.uniform(bounds[1],bounds[3]);r=rng.uniform(.5,1.5)
  out+=f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r:.1f}" ry="{r*1.25:.1f}" fill="url(#bubble)" opacity=".7"/>'
 return out

def beer():
 handle='M130 59C162 55 174 67 173 90L173 123C173 143 158 154 131 155L130 137C149 137 154 131 154 120L154 90C154 79 148 77 131 80Z'
 body='M27 57L132 57L134 164C134 174 116 181 82 181C51 181 27 177 26 166Z'
 liquid='M32 66L128 66L128 153C126 163 104 164 82 164C57 164 32 159 32 150Z'
 foam='M33 21C40 19 44 20 52 18C65 7 75 9 85 12C96 9 108 15 114 21C130 22 140 33 140 45C140 56 135 61 131 68C128 77 118 79 111 72L104 69C90 72 80 68 66 70C61 71 58 79 53 82C42 88 34 82 33 69C22 65 20 57 21 47C21 33 25 27 33 21Z'
 defs=glass_defs()+f'<clipPath id="drink"><path d="{liquid}"/></clipPath>'
 parts=path(handle,'glass','glass-edge')+path(body,'glass','glass-edge')+path(liquid,'amber')
 parts+='<g clip-path="url(#drink)">'+bubbles(58,(68,71,122,148),24)+'<path d="M47 70L62 70L61 158L45 155Z" fill="#fff8bc" opacity=".45"/></g>'
 parts+='<path d="M29 163C54 177 111 177 132 162" fill="none" stroke="#fffdfa" stroke-width="2" opacity=".7"/><path d="M33 152Q82 170 128 153" fill="none" stroke="#ad6806" stroke-width="1.5" opacity=".4"/>'
 parts+=path(foam,'foam','foam-edge')
 defs+=radial('puff','#fffef5','#f8eedb','#dac4a3',r='.76')+'<filter id="foam-soft" x="-30%" y="-30%" width="160%" height="160%" color-interpolation-filters="sRGB"><feGaussianBlur stdDeviation="1.2"/></filter>'
 for x,y,rx,ry in [(34,42,11,14),(50,34,13,12),(70,26,12,11),(88,30,13,14),(105,35,14,11),(123,43,12,15),(117,59,10,11),(81,49,17,15),(58,53,15,13),(43,65,10,14)]:
  parts+=f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="url(#puff)" opacity=".28" filter="url(#foam-soft)"/>'
 return defs,parts

def cheers():
 defs=glass_defs()+radial('splash','#fff27b','#ffbb0b','#d88700',r='.7')
 # Each tilted flute has its own light field; mirrored geometry retains left lighting.
 outer='M47 37C52 34 81 34 86 37L88 85C89 109 84 125 73 131C69 134 68 141 68 150L68 167C69 173 80 173 83 176C92 181 68 183 48 181C32 180 37 175 44 173C54 171 57 168 58 162L59 146C60 135 58 132 54 129C43 121 43 103 45 87Z'
 wine='M48 69Q67 61 85 57L85 92C86 111 82 125 71 129C54 135 47 117 47 100Z'
 defs+=f'<clipPath id="wine"><path d="{wine}"/></clipPath>'+linear('glass-r',[('0','#727176'),('.1','#c2c3c6'),('.28','#f3f3f4'),('.54','#c8c9cb'),('.75','#fff'),('.9','#e4e4e3'),('1','#777675')],'0','0','1','0')+linear('amber-r',[('0','#d57b00'),('.25','#ffb80a'),('.54','#ffcc26'),('.7','#ffe871'),('.84','#ffd85b'),('1','#db8800')],'0','0','1','0')
 parts=''
 for right in [False,True]:
  parts+='<g'+(' transform="translate(192 0) scale(-1 1)"' if right else '')+'><g transform="rotate(18 67 110)">'
  parts+=path(outer,'glass-r' if right else 'glass','glass-edge')+path(wine,'amber-r' if right else 'amber')
  parts+='<ellipse cx="66.5" cy="63" rx="18.5" ry="2.9" transform="rotate(-18 66.5 63)" fill="#ffe67d"/><g clip-path="url(#wine)">'+bubbles(30,(50,69,82,123),81 if right else 16)+'</g>'
  parts+='<path d="M48 38Q67 41 86 37" fill="none" stroke="#fff" stroke-width="1.1" opacity=".8"/><path d="M48 46L48 93Q46 115 56 125M62 138L62 166" fill="none" stroke="#fff" stroke-width="1.4" opacity=".65"/></g></g>'
 for d in ['M98 11C103 11 103 15 101 23L98 36L94 21C92 14 94 10 98 11Z','M117 20C123 18 126 22 122 27L107 37L111 27Q115 22 117 20Z','M80 19C75 16 70 20 74 27L88 37L85 26Z']:
  parts+=path(d,'splash')
 return defs,parts

def rebuild(slug,title):
 defs,parts={'beer':beer,'cheers':cheers}[slug]()
 svg='<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192" role="img" aria-label="'+html.escape(title,quote=True)+'"><defs>'+defs+'</defs>'+parts+'</svg>\n'
 source=ROOT/'png'/f'{slug}.png'
 return svg,{'source':f'png/{slug}.png','sourceSha256':hashlib.sha256(source.read_bytes()).hexdigest(),'strategy':f'component-authored-reference-fitted-{slug}-with-glass-liquid-and-foam-gradients'}
