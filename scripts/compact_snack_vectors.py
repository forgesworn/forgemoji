"""Popcorn kernels and a vegetarian pizza, built from editable components."""
from pathlib import Path
import hashlib,html,math
from compact_layered_food_vectors import radial,linear,path
from compact_food_vectors import edge_filter
from owner_details import vegetarian_overlay
ROOT=Path(__file__).resolve().parent.parent

def popcorn():
 tub='M25 71L165 71L146 165C144 177 130 184 96 184C64 184 46 180 44 169Z'
 defs=radial('cream','#fffef3','#f4e8d5','#c7af91',r='.75')+radial('kernel','#fffef1','#f9e9bc','#cfaa69',r='.75')+linear('tub',[('0','#ba0610'),('.23','#f71922'),('.48','#ff2530'),('.76','#ef101a'),('1','#97060d')],'0','0','1','0')+edge_filter('kernel-edge','#bf9657','.35','1.15')+edge_filter('tub-edge','#aa916f','.35','1.4')
 defs=defs.replace('<filter id="kernel-edge" x="0" y="0" width="192" height="192"', '<filter id="kernel-edge" x="-24" y="-24" width="48" height="48"')
 defs+=f'<clipPath id="tub-clip"><path d="{tub}"/></clipPath>'+linear('rim',[('0','#fffef2'),('.45','#fff6e4'),('1','#c7ad8c')])
 parts=path(tub,'cream','tub-edge')+'<g clip-path="url(#tub-clip)">'
 for d in ['M26 73L39 74L56 181L44 177Z','M58 74L79 75L83 184L66 183Z','M101 75L123 74L119 184L101 184Z','M146 73L165 71L146 172Q140 179 132 181Z']:
  parts+=path(d,'tub')
 parts+='</g>'
 # A connected pile supports deliberately irregular kernel lobes.
 parts+=path('M29 62C28 46 43 43 49 33C57 24 65 20 76 17C92 11 112 17 120 21C133 15 146 33 148 43C162 47 167 56 165 67L165 73L27 74Z','kernel')
 positions=[(80,31,1.03,0),(100,30,.94,15),(122,31,1.05,10),(61,35,1.02,-15),(142,39,.9,20),(37,48,.88,0),(96,44,1.13,-10),(124,47,1.03,15),(157,58,.84,0),(58,57,1.15,5),(108,64,1.01,-15),(140,65,.93,-12),(31,64,.8,20),(81,69,.83,0)]
 kernel='M-10-5C-12-11-7-15-1-14C2-21 12-17 12-10C20-9 20 0 14 5C14 13 6 16 0 12C-8 16-16 10-13 3C-20 0-17-7-10-5Z'
 for x,y,k,a in positions:
  parts+=f'<g transform="translate({x} {y}) rotate({a}) scale({k})">'+path(kernel,'kernel','kernel-edge')+'<ellipse cx="-2" cy="-9" rx="4.5" ry="5" fill="#fffdf0" opacity=".3"/></g>'
 parts+=path('M25 63C27 72 58 74 96 74C133 75 161 70 166 64C171 67 169 74 164 78C151 84 123 85 94 84C59 84 30 79 25 73C23 70 22 67 25 63Z','rim','tub-edge')
 parts+='<path d="M28 72C63 84 133 83 163 74" fill="none" stroke="#fff9e8" stroke-width="1.2" opacity=".75"/>'
 return defs,parts

def pizza():
 crust='M78 33C115 45 151 81 170 109C157 120 139 129 119 137L45 169L17 182Q10 183 12 173C15 147 33 113 47 89Z'
 cheese='M77 38C110 50 138 79 153 107L93 137Q89 140 89 150C88 160 80 162 75 153L73 150L17 178C12 177 15 163 19 153Z'
 roll='M77 12C104 14 139 36 158 58C178 82 184 104 173 111C162 119 151 108 146 100C125 69 103 46 70 39C64 39 65 29 67 23Q70 15 77 12Z'
 defs=radial('crust','#ffc875','#d47a1b','#873600',r='.65')+radial('cheese','#fff293','#ffdc38','#f0a013',r='.73')+radial('tomato','#ff7655','#f52a16','#a71004',r='.72')+radial('crust-end','#d27a20','#b96512','#904000',r='.75')+edge_filter('cheese-edge','#d08309','.5','1.3')+edge_filter('crust-edge','#91430b','.5','1.7')+edge_filter('tomato-edge','#aa1806','.5','1.0')
 defs=defs.replace('<filter id="tomato-edge" x="0" y="0" width="192" height="192"', '<filter id="tomato-edge" x="-30" y="-30" width="60" height="60"')
 defs+=f'<clipPath id="cheese-clip"><path d="{cheese}"/></clipPath>'+radial('baked','#f2b822','#ffcb2d','#ffdf40')
 parts=path(crust,'crust','crust-edge')+path(cheese,'cheese','cheese-edge')+'<g clip-path="url(#cheese-clip)">'
 for x,y,rx,ry,a in [(52,91,5,3,-35),(92,92,7,4,-30),(115,74,5,3,20),(58,145,4,2,-30),(39,113,6,4,20),(79,131,4,7,25),(127,104,5,4,30),(28,155,3,5,25),(100,117,5,2,-30)]:
  parts+=f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" transform="rotate({a} {x} {y})" fill="url(#baked)" opacity=".65"/>'
 parts+='</g>'
 for x,y,rx,ry in [(83,75,22,18),(112,111,17,14),(53,125,21,18),(20,158,4,7)]:
  parts+=f'<g transform="translate({x} {y}) rotate(-24)"><ellipse rx="{rx}" ry="{ry}" fill="url(#tomato)" filter="url(#tomato-edge)"/><ellipse rx="{rx-2.5}" ry="{ry-2.5}" fill="none" stroke="#ff9c67" stroke-width=".7" opacity=".65"/></g>'
 d,v=vegetarian_overlay();defs+=d;parts+=v
 parts+=path(roll,'crust','crust-edge')+'<ellipse cx="165" cy="99" rx="11.5" ry="10" transform="rotate(-25 165 99)" fill="url(#crust-end)"/>'
 defs+='<radialGradient id="crust-shine"><stop stop-color="#ffe2a1" stop-opacity=".4"/><stop offset="1" stop-color="#e8a552" stop-opacity="0"/></radialGradient><clipPath id="roll-clip"><path d="'+roll+'"/></clipPath>'
 parts+='<g clip-path="url(#roll-clip)"><ellipse cx="110" cy="43" rx="37" ry="10" transform="rotate(36 110 43)" fill="url(#crust-shine)"/></g>'
 return defs,parts

def rebuild(slug,title):
 defs,parts={'popcorn':popcorn,'pizza':pizza}[slug]()
 svg='<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192" role="img" aria-label="'+html.escape(title,quote=True)+'"><defs>'+defs+'</defs>'+parts+'</svg>\n'
 source=ROOT/'png'/f'{slug}.png'
 return svg,{'source':f'png/{slug}.png','sourceSha256':hashlib.sha256(source.read_bytes()).hexdigest(),'strategy':f'component-authored-reference-fitted-{slug}'+('-preserving-requested-vegetarian-toppings' if slug=='pizza' else '-with-shaded-kernels-and-striped-carton')}
