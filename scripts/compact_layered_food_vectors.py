"""Layered food contours with small material gradients and selective texture."""
from pathlib import Path
import hashlib,html,random
from compact_food_vectors import edge_filter
ROOT=Path(__file__).resolve().parent.parent

def linear(key,stops,x1='0',y1='0',x2='0',y2='1'):
 return f'<linearGradient id="{key}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">'+''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o,c in stops)+'</linearGradient>'
def radial(key,light,mid,dark,cx='.35',cy='.24',r='.85'):
 return f'<radialGradient id="{key}" cx="{cx}" cy="{cy}" r="{r}"><stop stop-color="{light}"/><stop offset=".5" stop-color="{mid}"/><stop offset="1" stop-color="{dark}"/></radialGradient>'
def path(d,fill,filter=None,extra=''):
 return f'<path d="{d}" fill="url(#{fill})"'+(f' filter="url(#{filter})"' if filter else '')+extra+'/>'

def burger():
 top='M19 73C20 39 54 16 94 15C135 12 169 35 173 66C176 77 172 84 163 85L29 85C20 85 18 81 19 73Z'
 bottom='M20 142C43 131 148 131 172 141L172 157C173 170 160 178 141 180L53 180C34 178 21 170 20 158Z'
 meat='M22 126C35 117 64 119 95 120C129 119 159 120 170 126C180 139 165 153 150 156C116 163 63 162 37 154C23 150 17 142 22 133Z'
 lettuce='M22 84C14 82 9 90 13 96C15 100 22 97 24 100C23 108 31 110 39 104C51 96 58 103 67 106C79 111 85 107 95 100C105 93 113 98 123 101C135 110 142 101 151 101C159 108 168 105 168 100C179 102 184 90 175 85C166 80 149 86 133 83C116 80 108 88 93 84C77 80 65 87 53 84C42 83 31 87 22 84Z'
 cheese='M20 128C14 120 26 108 43 107L153 107C168 110 175 119 176 125C173 128 152 122 138 129C125 137 117 155 112 156C105 156 101 145 87 138C69 128 46 124 30 124Z'
 defs=edge_filter('bun-edge','#ac5a0c','.5','2.5')+edge_filter('leaf-edge','#185e08','.55','1.3')+edge_filter('cheese-edge','#c57800','.5','1.2')
 defs+=radial('bun','#ffcf71','#f0a039','#b96612')+linear('bottom-bun',[('0','#ffe394'),('.35','#ffc15b'),('.7','#eca13b'),('1','#ba661d')])
 defs+=radial('meat','#965b36','#61351e','#321608')+radial('tomato','#ff654c','#ef2617','#b41105')+radial('lettuce','#8ac62c','#439c0a','#1f6304')+radial('leaf-fold','#95cd39','#4c9e0c','#245c04')+linear('cheese',[('0','#fff481'),('.45','#ffd731'),('1','#eaa50d')])+radial('sesame','#fff7c5','#fff0a8','#d7ab64')
 defs+=f'<clipPath id="meat-clip"><path d="{meat}"/></clipPath><clipPath id="lettuce-clip"><path d="{lettuce}"/></clipPath>'+edge_filter('meat-edge','#2e1104','.55','1.4')
 parts=path(bottom,'bottom-bun','bun-edge')+path(meat,'meat','meat-edge')
 parts+='<g clip-path="url(#meat-clip)">'
 rng=random.Random(8)
 for _ in range(35):
  x,y=rng.uniform(23,169),rng.uniform(128,155);rx,ry=rng.uniform(1,3.5),rng.uniform(.7,1.6)
  parts+=f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{rng.choice(["#cb9566","#1e0e05"])}" opacity=".3"/>'
 parts+='</g>'
 parts+=path('M20 113C25 98 54 98 96 98C138 98 168 100 174 113C174 126 155 128 96 128C37 128 20 125 20 113Z','tomato')+path(cheese,'cheese','cheese-edge')+'<ellipse cx="96" cy="93" rx="76" ry="10" fill="url(#lettuce)"/>'+path(lettuce,'lettuce','leaf-edge')
 parts+='<g clip-path="url(#lettuce-clip)">'
 for x,y,rx,ry in [(23,93,11,6),(40,95,14,8),(64,93,16,8),(89,96,13,9),(118,94,16,8),(146,93,13,7),(167,92,10,6)]:parts+=f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="url(#leaf-fold)"/>'
 parts+='</g>'+path(top,'bun','bun-edge')
 for x,y,a in [(42,43,-35),(55,29,-20),(69,32,-18),(86,22,0),(104,27,12),(122,25,25),(139,34,34),(154,46,34),(32,62,-40),(63,51,-40),(90,43,-28),(122,46,35),(141,64,35),(97,65,65),(53,69,62)]:
  parts+=f'<ellipse cx="{x}" cy="{y}" rx="4.4" ry="2.3" transform="rotate({a} {x} {y})" fill="#a46a22" opacity=".22"/><ellipse cx="{x}" cy="{y-1}" rx="4.1" ry="2.1" transform="rotate({a} {x} {y-1})" fill="url(#sesame)"/>'
 return defs,parts

def fries():
 packet='M20 67C19 64 25 62 30 67L161 66Q174 60 171 75L153 167Q151 174 140 180C134 184 126 175 96 174C67 174 59 184 52 180C42 176 39 172 38 165Z'
 front='M26 78C48 100 68 114 96 113C125 115 150 96 167 77L151 166Q149 175 138 180C126 176 116 173 96 173C77 173 64 176 54 180Q43 173 42 164Z'
 defs=edge_filter('fry-edge','#c18703','.5','1.5')+edge_filter('packet-edge','#7f0010','.5','2')
 defs+=linear('fry',[('0','#e9a413'),('.18','#ffda37'),('.4','#ffe053'),('.7','#ffc322'),('1','#d99a09')],'0','0','1','0')+linear('fry-cap',[('0','#fff496'),('1','#e6ae1b')])+linear('packet',[('0','#bf0718'),('.25','#ee1024'),('.62','#f92231'),('1','#ab0315')],'0','0','1','0')+radial('front','#ff3b49','#f71b2d','#a20412')
 parts=path(packet,'packet','packet-edge')
 columns=[(40,48,18,64,-22),(61,22,20,81,-13),(76,26,18,76,-3),(98,12,21,94,0),(127,20,21,89,13),(146,36,19,70,19),(57,49,18,71,-13),(79,37,21,81,-4),(100,65,20,56,0),(118,40,20,79,6),(147,65,18,51,15)]
 for x,y,w,h,a in columns:
  d=f'M{x-w/2+4} {y}L{x+w/2-4} {y}Q{x+w/2} {y} {x+w/2} {y+4}L{x+w/2} {y+h}L{x-w/2} {y+h}L{x-w/2} {y+4}Q{x-w/2} {y} {x-w/2+4} {y}Z'
  parts+=f'<g transform="rotate({a} {x} {y+h/2})">'+path(d,'fry','fry-edge')+f'<path d="M{x-w/2+4} {y+2}L{x+w/2-4} {y+2}" fill="none" stroke="#fff29b" stroke-width="2" stroke-linecap="round"/><path d="M{x-w/2+3} {y+6}L{x-w/2+3} {y+h-5}" fill="none" stroke="#fff079" stroke-width="1.1" opacity=".55"/></g>'
 parts+=path(front,'front','packet-edge')+'<path d="M26 78C48 100 68 114 96 113C125 115 150 96 167 77" fill="none" stroke="#ff6960" stroke-width="1.6"/><path d="M43 99L54 178M151 98L137 178" fill="none" stroke="#ac0517" stroke-width="1.4" opacity=".5"/>'
 return defs,parts

def cream_defs():
 return linear('cream',[('0','#fffff7'),('.3','#fff9eb'),('.65','#f3e6cd'),('1','#cfb99a')])+edge_filter('cream-edge','#b89d75','.45','2.3')+radial('cream-volume','#fffff6','#f8edd7','#d1bd9b')+'<filter id="soft-line" x="-10%" y="-20%" width="120%" height="140%" color-interpolation-filters="sRGB"><feGaussianBlur stdDeviation=".65"/></filter>'

def ice_cream():
 cone='M67 122L126 122L111 175C107 181 101 182 96 182C88 182 82 179 81 174Z'
 collar='M60 110C80 106 112 105 130 110L126 130C118 138 73 138 65 130Z'
 whole='M68 52C74 36 99 28 94 14Q92 9 97 11C110 15 116 25 115 37C128 42 129 54 126 60C142 68 142 80 140 86C152 102 143 111 127 112L67 112C49 114 45 110 47 96C44 89 49 83 53 78C49 64 57 55 68 52Z'
 defs=cream_defs()+edge_filter('cone-edge','#b96b17','.45','1.4')+linear('wafer',[('0','#ffda7a'),('.35','#ffbf4e'),('.7','#e89b29'),('1','#c97517')],'0','0','1','0')+radial('collar','#ffe096','#ffbd4e','#c4771b')+f'<clipPath id="cone-clip"><path d="{cone}"/></clipPath>'
 parts=path(cone,'wafer','cone-edge')+'<g clip-path="url(#cone-clip)">'
 for origin in range(39,147,10):
  parts+=f'<path d="M{origin} 124L{origin+64} 184" fill="none" stroke="#b57024" stroke-width="1.1" opacity=".48"/><path d="M{origin+1.7} 124L{origin+65.7} 184" fill="none" stroke="#ffe294" stroke-width="1.2" opacity=".65"/><path d="M{origin+64} 124L{origin} 184" fill="none" stroke="#b57024" stroke-width="1.1" opacity=".48"/><path d="M{origin+65.7} 124L{origin+1.7} 184" fill="none" stroke="#ffe294" stroke-width="1.2" opacity=".65"/>'
 parts+='</g>'+path(collar,'collar','cone-edge')+'<path d="M65 129Q96 140 126 129" fill="none" stroke="#b9731c" stroke-width="1.2"/>'
 parts+=path(whole,'cream')
 courses=['M48 91C65 94 118 84 138 75C145 82 147 91 142 98C136 109 113 113 68 111C51 112 42 105 48 91Z','M52 72C74 75 116 59 127 47C136 53 144 64 139 77C134 93 90 103 56 100C44 99 46 83 52 72Z','M67 52C82 50 104 43 115 32C126 36 132 48 128 60C122 74 88 81 56 80C48 79 52 60 67 52Z','M68 52C74 36 99 28 94 14Q92 9 97 11C110 15 116 25 115 37C109 46 87 53 68 52Z']
 for d in courses:parts+=path(d,'cream-volume','cream-edge')
 parts+='<path d="M53 103C82 112 125 103 140 88M55 81C90 83 127 72 132 59M70 54C91 56 111 43 115 35" fill="none" stroke="#bfa880" stroke-width=".9" opacity=".25" filter="url(#soft-line)"/>'
 parts+='<path d="M53 107Q96 120 141 105L137 112Q94 122 56 113Z" fill="url(#collar)" stroke="#cb8524" stroke-width=".8"/>'
 return defs,parts

def cake():
    # The slice recedes to the right. Its bottom and both cut sponge
    # layers follow that same slope.
    body = ('M18 88C33 74 54 62 76 43C99 37 126 37 148 46'
            'C167 54 178 65 178 79L175 153C175 161 171 165 163 166'
            'L31 183C22 184 18 181 18 173L14.5 99Q14 93 18 88Z')
    face = ('M15 98Q15 91 23 89L155 72C164 71 171 76 171 85L167 154'
            'Q167 164 159 166L30 183Q19 184 18 174Z')
    top = ('M16 92C28 77 56 62 77 43C100 37 127 38 148 46'
           'C164 52 176 65 177 77C171 75 167 76 157 78L24 99'
           'C17 100 13 98 16 92Z')
    upper = ('M21 108Q21 103 27 101L154 84Q163 83 164 90L163 107'
             'Q163 113 157 114L28 130Q22 131 22 125Z')
    lower = ('M22 157Q22 152 28 151L154 134Q162 133 162 140L161 158'
             'Q161 164 154 165L31 182Q23 183 23 176Z')
    berry = ('M95 11C108 9 118 24 123 40C129 58 125 66 115 72'
             'C104 77 84 75 73 71C62 67 62 58 66 44C70 29 82 12 95 11Z')

    defs = cream_defs()
    defs += radial('icing-top', '#fffffc', '#fff5e2', '#d5b589', cx='.27', cy='.49', r='.8')
    defs += linear('icing-front', [('0', '#d7b589'), ('.22', '#fff1dc'),
                                   ('.67', '#f9e6ce'), ('1', '#d1a779')],
                   '0', '0', '.3', '1')
    defs += linear('side', [('0', '#e6c9a3'), ('.48', '#e6c8a2'), ('1', '#b18757')])
    defs += linear('sponge', [('0', '#f7ce6a'), ('.25', '#eeb235'), ('.53', '#f9cd61'),
                              ('.76', '#f0b237'), ('1', '#c98115')], '.15', '0', '.24', '1')
    defs += edge_filter('sponge-edge', '#ad6510', '.57', '2.2')
    defs += edge_filter('cake-edge', '#a17a51', '.38', '1.8')
    defs += radial('berry', '#ff6e60', '#f62027', '#9e0508', cx='.33', cy='.3', r='.78')
    defs += radial('slice', '#ff514d', '#ea2126', '#a00813', cx='.49', cy='.27', r='.85')
    defs += radial('seed-well', '#9d0807', '#be1716', '#f52a25', cx='.54', cy='.7')
    defs += radial('seed', '#fff29b', '#ffce50', '#cd5520')
    defs += edge_filter('berry-edge', '#8e0507', '.48', '1.8')
    defs += ('<radialGradient id="topping-shadow"><stop stop-color="#965d37" stop-opacity=".62"/>'
             '<stop offset="1" stop-color="#965d37" stop-opacity="0"/></radialGradient>'
             '<radialGradient id="berry-shine"><stop stop-color="#ffe0c5" stop-opacity=".68"/>'
             '<stop offset="1" stop-color="#ffc3aa" stop-opacity="0"/></radialGradient>')
    defs += f'<clipPath id="sponge-clip"><path d="{upper}{lower}"/></clipPath>'
    defs += f'<clipPath id="berry-clip"><path d="{berry}"/></clipPath>'

    parts = path(body, 'side', 'cake-edge') + path(face, 'icing-front', 'cake-edge')
    parts += path(upper, 'sponge', 'sponge-edge') + path(lower, 'sponge', 'sponge-edge')
    parts += '<g clip-path="url(#sponge-clip)">'
    rng = random.Random(13)
    for _ in range(92):
        x = rng.uniform(23, 159)
        # Keep the pores near one of the two visible sponge layers.
        y = rng.choice((103, 153)) - (x - 23) * .12 + rng.uniform(0, 25)
        radius = rng.uniform(.55, 1.45)
        colour = rng.choice(('#b87519', '#ffecad'))
        parts += (f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{radius:.1f}" '
                  f'ry="{radius * .65:.1f}" fill="{colour}" opacity=".32"/>')
    parts += '</g>'
    parts += path('M32 147C34 138 44 131 57 130C68 130 77 133 78 140Q78 143 74 143L36 148Q32 149 32 147Z', 'slice')
    parts += path('M95 138C97 129 106 122 120 121C131 120 141 123 143 131Q144 134 139 134L99 140Q95 140 95 138Z', 'slice')
    parts += path(top, 'icing-top', 'cake-edge')
    parts += '<ellipse cx="115" cy="71" rx="59" ry="11" fill="url(#topping-shadow)"/>'

    swirl = ('M108 65C112 59 120 54 126 47C130 42 129 36 129 31'
             'Q128 21 134 22C140 22 140 31 148 35C156 40 162 48 163 56'
             'C167 67 157 73 145 75C128 78 109 74 108 65Z')
    parts += path(swirl, 'cream-volume', 'cream-edge')
    parts += path('M113 66C118 55 141 53 140 41C151 46 157 54 153 63C149 71 126 76 113 66Z',
                  'cream-volume', 'cream-edge')
    parts += path('M125 49C133 41 126 27 133 23C138 24 134 34 142 39C145 47 136 50 125 49Z',
                  'cream-volume')
    parts += ('<path d="M120 68C138 70 155 64 155 55M126 56C140 53 146 47 141 40" '
              'fill="none" stroke="#fff9eb" stroke-width="2" opacity=".66" filter="url(#soft-line)"/>')

    parts += path(berry, 'berry', 'berry-edge')
    parts += ('<g clip-path="url(#berry-clip)">'
              '<ellipse cx="82" cy="30" rx="14" ry="18" fill="url(#berry-shine)" transform="rotate(22 82 30)"/>'
              '<ellipse cx="75" cy="49" rx="8" ry="13" fill="url(#berry-shine)" transform="rotate(12 75 49)"/>'
              '</g>')
    seeds = [(89, 22, -25), (104, 23, 0), (80, 34, -14), (94, 36, 5),
             (112, 36, 15), (74, 48, -8), (88, 49, 10), (105, 49, 10),
             (118, 50, 20), (80, 63, -5), (95, 63, 10), (111, 62, 15)]
    for x, y, angle in seeds:
        parts += (f'<g transform="rotate({angle} {x} {y})">'
                  f'<ellipse cx="{x}" cy="{y}" rx="2.65" ry="3.5" fill="url(#seed-well)"/>'
                  f'<ellipse cx="{x + .2}" cy="{y - .45}" rx="1.2" ry="1.85" fill="url(#seed)"/></g>')
    return defs, parts

def rebuild(slug,title):
 defs,parts={'burger':burger,'fries':fries,'ice-cream':ice_cream,'cake':cake}[slug]()
 svg='<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192" role="img" aria-label="'+html.escape(title,quote=True)+'"><defs>'+defs+'</defs>'+parts+'</svg>\n'
 source=ROOT/'png'/f'{slug}.png'
 return svg,{'source':f'png/{slug}.png','sourceSha256':hashlib.sha256(source.read_bytes()).hexdigest(),'strategy':f'component-authored-reference-fitted-{slug}-with-compact-material-gradients'}
