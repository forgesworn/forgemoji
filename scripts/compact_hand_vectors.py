"""Six measured hand gestures with individually fitted skin palettes.

Anatomy is editable cubic geometry. Three broad material colours replace
sampled colour surfaces; no raster data or colour rows enter the SVG.
"""
from pathlib import Path
import hashlib,html,re
import numpy as np
from PIL import Image
from compact_food_vectors import edge_filter
ROOT=Path(__file__).resolve().parent.parent
BASES={'thumbs-up','thumbs-down','wave','clap','peace','thanks'}

def fitted_palette(slug):
 rgba=np.array(Image.open(ROOT/'png'/f'{slug}.png').convert('RGBA'))
 rgb=rgba[:,:,:3].astype(float)
 # All skin shades are warm; cuffs and blue motion strokes are excluded.
 mask=(rgba[:,:,3]>245)&(rgb[:,:,0]>rgb[:,:,1]*1.03)&(rgb[:,:,1]>rgb[:,:,2]*1.06)
 import cv2
 _,labels,stats,_=cv2.connectedComponentsWithStats((rgba[:,:,3]>128).astype('uint8'))
 main=1+int(np.argmax(stats[1:,cv2.CC_STAT_AREA]))
 mask&=labels==main
 pixels=rgb[mask];brightness=pixels@np.array([.2126,.7152,.0722]);order=np.argsort(brightness)
 def sample(q):
  i=int(q*len(order));spread=max(3,int(len(order)*.015))
  patch=pixels[order[max(0,i-spread):min(len(order),i+spread)]]
  return '#'+''.join(f'{int(round(v)):02x}' for v in np.median(patch,axis=0))
 return sample(.992),sample(.6),sample(.035)

def reflect(d,axis='x'):
 index=0
 def replace(m):
  nonlocal index
  value=float(m.group());is_axis=index%2==(0 if axis=='x' else 1);index+=1
  return f'{192-value if is_axis else value:g}'
 return re.sub(r'-?\d+(?:\.\d+)?',replace,d)

class Hand:
 def __init__(self,slug):
  self.slug=slug
  self.light,self.middle,self.dark=fitted_palette(slug)
  inverted=slug.startswith('thumbs-down')
  cy='.76' if inverted else '.3'
  self.defs=edge_filter('skin-edge',self.dark,'.78','4')+edge_filter('cuff-edge','#003883','.65','1.4')
  self.defs+=f'<radialGradient id="skin" cx=".42" cy="{cy}" r=".85"><stop stop-color="{self.light}"/><stop offset=".48" stop-color="{self.middle}"/><stop offset="1" stop-color="{self.dark}"/></radialGradient>'
  stops=[('0',self.middle),('.2',self.light),('.55',self.middle),('1',self.dark)]
  self.defs+='<linearGradient id="finger" x2="0" y2="1">'+''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o,c in stops)+'</linearGradient>'
  self.defs+='<radialGradient id="motion" cx=".25" cy=".25" r=".9"><stop stop-color="#53e6ff"/><stop offset=".45" stop-color="#0bbcff"/><stop offset="1" stop-color="#0874dc"/></radialGradient><radialGradient id="cuff" cx=".3" cy=".2" r=".85"><stop stop-color="#459fff"/><stop offset=".5" stop-color="#0965ed"/><stop offset="1" stop-color="#003caf"/></radialGradient><linearGradient id="flash" x2="0" y2="1"><stop stop-color="#fff179"/><stop offset=".5" stop-color="#ffc125"/><stop offset="1" stop-color="#e57c05"/></linearGradient>'
  self.defs+='<filter id="skin-shine" x="0" y="0" width="192" height="192" filterUnits="userSpaceOnUse" color-interpolation-filters="sRGB"><feGaussianBlur stdDeviation="2.2"/></filter>'
  self.parts=[]
  self.body=None
  self.count=0
 def path(self,d,paint='skin',depth=True):
  if paint=='skin' or paint.endswith('-skin'):self.body=d
  effect=' filter="url(#skin-edge)"' if depth else ''
  self.parts.append(f'<path d="{d}" fill="url(#{paint})"{effect}/>')
 def line(self,d,colour=None,width='.85',opacity='.3'):
  self.parts.append(f'<path d="{d}" fill="none" stroke="{colour or self.dark}" stroke-width="{width}" opacity="{opacity}" stroke-linecap="round"/>')
 def shine(self,d,width='9',opacity='.5'):
  self.count+=1;key=f'shine-clip-{self.count}'
  self.defs+=f'<clipPath id="{key}"><path d="{self.body}"/></clipPath>'
  self.parts.append(f'<g clip-path="url(#{key})"><path d="{d}" fill="none" stroke="{self.light}" stroke-width="{width}" opacity="{opacity}" stroke-linecap="round" filter="url(#skin-shine)"/></g>')
 def glow(self,x,y,rx,ry,opacity='.4'):
  self.count+=1;key=f'palm-glow-{self.count}';clip=key+'-clip'
  self.defs+=f'<radialGradient id="{key}"><stop stop-color="{self.light}" stop-opacity="{opacity}"/><stop offset="1" stop-color="{self.light}" stop-opacity="0"/></radialGradient><clipPath id="{clip}"><path d="{self.body}"/></clipPath>'
  self.parts.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="url(#{key})" clip-path="url(#{clip})"/>')
 def oval(self,x,y,rx,ry,paint='finger',angle=0):
  self.parts.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="url(#{paint})" filter="url(#skin-edge)" transform="rotate({angle} {x} {y})"/>')
 def rounded(self,x,y,w,h):
  r=h/2
  self.path(f'M{x+r} {y}H{x+w-r}C{x+w+r/3} {y} {x+w+r/3} {y+h} {x+w-r} {y+h}H{x+r}C{x-r/3} {y+h} {x-r/3} {y} {x+r} {y}Z','finger')

def thumbs(s,down=False):
 if down:s.parts.append('<g transform="translate(0 192) scale(1 -1)">')
 body='M57 102C67 83 86 66 91 46C95 32 86 20 95 13C102 4 117 11 123 23C135 44 126 57 122 69Q119 79 124 82L148 86L153 145C155 169 138 181 112 181C89 180 73 174 61 160C54 150 51 125 57 102Z'
 s.oval(45,128,26,40,'skin',-5)
 s.path(body)
 s.shine('M103 19C116 27 113 42 108 51C101 65 86 78 82 94',width='11',opacity='.65')
 s.glow(91,130,27,38,'.4')
 s.line('M59 103C52 124 52 144 61 157',width='1.2',opacity='.15')
 if down:s.parts.append('</g>')
 rows=[(107,12,60,30),(111,41,63,28),(111,68,62,29),(110,96,60,28)] if down else [(109,78,62,33),(109,111,62,28),(110,138,58,25),(113,162,43,18)]
 for x,y,w,h in rows:s.rounded(x,y,w,h)
 s.line('M110 110C105 124 105 151 110 172' if not down else 'M111 26C107 45 107 81 110 111',opacity='.25')

def wave_tone5_skin(s):
    body = ('M69 144C56 128 45 116 34 105C27 98 27 89 32 84C37 79 44 81 50 87'
            'L76 112L43 74C36 65 37 55 44 51C50 46 57 51 64 59L99 101'
            'L62 48C56 39 58 29 64 26C71 21 78 26 84 35L118 87'
            'L92 35C87 26 88 17 94 13C102 8 111 14 117 23L143 80'
            'C149 70 148 57 156 50C161 46 171 45 177 49'
            'C185 56 178 68 177 79C175 88 179 96 180 106'
            'C184 139 172 160 153 171C137 182 116 181 103 174C88 167 78 156 69 144Z')
    s.path(body)
    s.glow(105, 121, 45, 43, '.37')
    s.glow(155, 99, 21, 40, '.24')
    for ridge in ('M39 92C47 95 56 109 67 119', 'M51 61C57 67 73 87 83 99',
                  'M71 36C79 42 91 64 103 82', 'M101 24C109 35 118 56 129 73',
                  'M165 55C161 66 161 75 158 86'):
        s.shine(ridge, width='8', opacity='.84')

    # Broad shaded transitions keep the fingers rounded at chat size.
    # The thumb pad catches light on the other side of its crease.
    s.defs += f'<clipPath id="wave-body"><path d="{body}"/></clipPath>'
    valleys = ('M57 94Q66 104 76 112Q79 117 81 120'
               'M81 77Q91 91 99 101Q102 106 106 107'
               'M105 64Q109 75 118 87Q121 92 125 93'
               'M145 81C142 91 135 101 134 111Q133 120 137 127')
    s.parts.append(f'<g clip-path="url(#wave-body)"><path d="{valleys}" fill="none" stroke="{s.dark}" '
                   'stroke-width="4.5" stroke-linecap="round" opacity=".7" filter="url(#skin-shine)"/></g>')
    s.line('M144 86C140 96 135 104 134 113', width='1.2', opacity='.31')
    s.shine('M151 88C146 101 146 117 151 126', width='9', opacity='.44')


def wave(s):
 if s.slug == 'wave-tone5':
  wave_tone5_skin(s)
  motion = ['M32 125C36 135 46 144 55 149','M16 134C22 153 37 167 55 171']
 else:
  body='M69 147L30 109C17 95 31 75 45 87L77 113L42 73C31 57 46 43 60 57L99 102L61 50C49 31 65 19 79 35L117 88L89 37C77 15 97 5 110 19L144 79C144 64 145 49 154 44C163 37 178 41 179 51C180 66 169 77 175 96C184 128 179 148 163 164C148 181 125 185 104 175C91 170 79 159 69 147Z'
  s.path(body)
  for d in ['M101 22L122 63','M68 37L102 84','M48 62L83 103','M33 94L67 124']:s.shine(d,width='7',opacity='.5')
  s.glow(121,128,39,34,'.48')
  for d in ['M77 113L56 94','M99 102L80 81','M117 88L105 69','M144 79C145 93 132 94 132 113']:s.line(d,opacity='.15')
  motion = ['M19 131C25 143 35 151 43 153','M14 145C23 162 40 171 53 174']
 for d in motion:
  s.line(d,'#075fc0','11','.3');s.line(d,'url(#motion)','9','1');s.line(d,'#72eaff','1.1','.45')

def clap(s):
 back='M67 152C43 139 29 119 18 107C7 97 13 89 24 94L18 84C9 69 18 58 31 67L18 55C10 42 20 37 32 45L79 88L63 63C58 50 72 44 82 54L128 111L134 151L117 169C102 173 85 166 67 152Z'
 s.path(back)
 for d in ['M24 94L51 119','M31 67L67 102','M40 54L76 90']:s.line(d,opacity='.18')
 front='M117 159C96 155 83 142 67 126L52 109C41 96 54 83 66 92L91 115L52 75C38 60 51 44 64 53L108 97L68 55C55 40 69 28 82 42L121 80L89 51C76 35 90 26 104 40L143 86L133 69C126 51 143 46 151 61C166 83 173 106 170 122C180 133 185 139 179 150C171 165 151 180 135 181C124 181 120 172 117 159Z'
 s.path(front)
 for d in ['M94 40L129 80','M72 45L105 80','M57 61L94 98']:s.shine(d,width='7',opacity='.55')
 s.glow(139,131,35,33,'.4')
 for d in ['M91 115L75 99','M108 97L88 78','M121 80L105 61','M143 86C151 96 148 105 143 112']:s.line(d,opacity='.16')
 # Isolated alpha components are the reference's actual applause marks.
 # Fit only these small semantic wedges; the hand anatomy remains authored.
 import cv2
 alpha=np.array(Image.open(ROOT/'png'/f'{s.slug}.png').convert('RGBA'))[:,:,3]
 contours,_=cv2.findContours((alpha>128).astype('uint8'),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
 for contour in contours:
  area=cv2.contourArea(contour);x,y,w,h=cv2.boundingRect(contour)
  if not (30<area<700 and y+h/2<70):continue
  points=cv2.approxPolyDP(contour,1.1,True)[:,0,:].astype(float)+.5
  d=''
  for i,p in enumerate(points):
   previous=points[(i-1)%len(points)];following=points[(i+1)%len(points)]
   before=p*.8+previous*.2;after=p*.8+following*.2
   d+=('M' if i==0 else 'L')+f'{before[0]:.2f} {before[1]:.2f}Q{p[0]:.2f} {p[1]:.2f} {after[0]:.2f} {after[1]:.2f}'
  s.parts.append(f'<path d="{d}Z" fill="url(#flash)" stroke="#e98c0b" stroke-width=".6"/>')


def peace(s):
 body='M57 105C56 91 60 78 68 74L65 33C62 17 69 11 78 12C91 12 94 32 98 48L110 79L124 31C127 17 133 10 143 14C155 18 152 33 148 48L139 90C137 106 145 109 148 128C155 152 142 173 121 180C96 188 70 179 57 165C45 151 43 132 44 120Z'
 s.path(body)
 s.shine('M77 22L98 73',width='11',opacity='.65')
 s.shine('M139 23L124 75',width='11',opacity='.65')
 s.glow(92,144,30,31,'.55')
 s.oval(74,96,14,23,angle=-19);s.oval(55,109,14,21,angle=-23)
 s.path('M84 97C103 94 123 95 134 110C139 118 133 132 123 131C115 130 117 122 109 121L85 122C71 121 69 100 84 97Z','finger')
 s.line('M85 122Q104 119 112 124Q119 131 117 138',opacity='.25')

def thanks(s):
 left='M96 10C88 6 83 12 82 22C76 57 76 105 49 132C61 147 70 157 83 161L96 148Z'
 cuff='M15 147L47 128C57 145 67 154 84 161L78 174Q75 181 70 181L17 181Q13 181 13 174L13 153Q13 149 15 147Z'
 for d in [cuff,reflect(cuff)]:
  s.parts.append(f'<path d="{d}" fill="url(#cuff)" filter="url(#cuff-edge)" stroke="#0643a0" stroke-width="1"/>')
 for key,d,cx in [('left',left,'.82'),('right',reflect(left),'.18')]:
  s.defs+=f'<radialGradient id="{key}-skin" cx="{cx}" cy=".45" r=".95"><stop stop-color="{s.light}"/><stop offset=".55" stop-color="{s.middle}"/><stop offset="1" stop-color="{s.dark}"/></radialGradient>'
  s.path(d,key+'-skin')
  shine='M89 36C88 69 83 106 74 125'
  s.shine(shine if key=='left' else reflect(shine),width='6',opacity='.65')
  s.glow(79 if key=='left' else 113,119,12,27,'.5')
  for crease in ['M83 25Q88 21 94 26','M85 16Q90 13 94 16']:
   s.line(crease if key=='left' else reflect(crease),width='.6',opacity='.25')
 s.line('M96 25L96 145',width='1',opacity='.35')

def rebuild(slug,title):
 base=slug.split('-tone')[0];s=Hand(slug)
 if base.startswith('thumbs-'):thumbs(s,base=='thumbs-down')
 else:{'wave':wave,'clap':clap,'peace':peace,'thanks':thanks}[base](s)
 svg='<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192" role="img" aria-label="'+html.escape(title,quote=True)+'"><defs>'+s.defs+'</defs>'+''.join(s.parts)+'</svg>\n'
 source=ROOT/'png'/f'{slug}.png'
 return svg,{'source':f'png/{slug}.png','sourceSha256':hashlib.sha256(source.read_bytes()).hexdigest(),'strategy':'component-authored-reference-fitted-hand-with-individually-fitted-skin-gradients'}
