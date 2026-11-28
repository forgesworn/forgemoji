"""Editable strawberry and koala: rounded materials and reference-fitted features."""
from pathlib import Path
import hashlib, html
from compact_layered_food_vectors import radial, linear, path
from compact_food_vectors import edge_filter
ROOT = Path(__file__).resolve().parent.parent

def strawberry():
    fruit = 'M65 48C39 52 24 74 21 101C17 130 29 160 44 182Q46 184 50 184L86 184C109 172 143 150 157 127C176 100 167 77 145 59C123 44 91 44 65 48Z'
    defs = radial('berry','#ff636b','#fb1327','#a70015',cx='.30',cy='.30',r='.72')
    defs += radial('leaf','#94d523','#4f9f03','#255400',cx='.30',cy='.24',r='.8')
    defs += radial('seed','#ffffb6','#ffdf28','#d38b00',cx='.30',cy='.25',r='.8')
    defs += linear('stem',[('0','#326900'),('.35','#7dbc0a'),('.7','#4b9200'),('1','#2c6100')],'0','0','1','0')
    defs += edge_filter('berry-edge','#880416','.48','2.2')+edge_filter('leaf-edge','#285200','.50','1.5')
    defs += '<radialGradient id="shine"><stop stop-color="#ffe0d8" stop-opacity=".73"/><stop offset=".35" stop-color="#ffaba9" stop-opacity=".35"/><stop offset="1" stop-color="#ff7d83" stop-opacity="0"/></radialGradient>'
    defs += f'<clipPath id="fruit"><path d="{fruit}"/></clipPath>'
    defs += '<radialGradient id="leaf-shine"><stop stop-color="#b9e95a" stop-opacity=".58"/><stop offset="1" stop-color="#83bd24" stop-opacity="0"/></radialGradient>'
    p = path(fruit,'berry','berry-edge')
    p += '<g clip-path="url(#fruit)"><ellipse cx="70" cy="79" rx="30" ry="32" fill="url(#shine)"/>'
    seeds=[(40,65,34),(58,76,29),(36,95,13),(63,108,14),(88,93,15),(119,102,10),(147,111,10),(43,125,0),(73,136,17),(99,123,21),(129,132,28),(53,153,0),(81,164,31),(104,151,32),(63,176,15)]
    for x,y,a in seeds:
        p += f'<g transform="translate({x} {y}) rotate({a})"><ellipse cy=".5" rx="4.2" ry="7.2" fill="#b7041c" opacity=".37"/><ellipse cy="1" rx="3.6" ry="6.5" fill="#ff7180" opacity=".75"/><ellipse rx="3" ry="5.8" fill="url(#seed)"/><ellipse cx="-.7" cy="-1.7" rx=".8" ry="2.5" fill="#ffffc1" opacity=".8"/></g>'
    p += '</g>'
    # Sepals radiate from the stem base; their tips curl around the berry.
    leaves=[
      'M108 49C86 44 58 51 48 30Q45 23 51 27C70 34 83 28 97 38Z',
      'M111 48C92 41 72 30 77 15Q79 5 84 12C89 28 105 31 111 48Z',
      'M114 49C126 42 141 43 148 35Q152 29 152 38C155 53 134 57 117 54Z',
      'M117 54C138 52 153 62 171 60Q178 57 173 65C165 79 141 72 123 63Z',
      'M131 65C154 67 169 83 172 96Q174 102 168 99C155 96 152 78 131 65Z',
      'M109 49C92 37 69 43 58 52Q52 57 60 59C77 63 99 58 109 49Z',
      'M114 52C130 51 148 69 149 85Q151 91 145 88C129 85 119 69 114 52Z',
      'M107 49C94 48 91 61 96 75Q98 82 102 79C117 75 127 57 115 51Z']
    # Back leaves sit beneath the stem and foreground sepals.
    for d in leaves[:5]: p += path(d,'leaf','leaf-edge')
    p += path('M106 47L109 21C110 13 128 14 127 22L121 52Z','stem','leaf-edge')
    p += '<ellipse cx="118" cy="21" rx="8.5" ry="4.2" fill="url(#leaf)"/>'
    for i,d in enumerate(leaves[5:]):
        defs += f'<clipPath id="leaf-{i}"><path d="{d}"/></clipPath>'
        p += path(d,'leaf','leaf-edge')
        x,y,rx,ry,a=[(79,51,16,5,-16),(129,67,7,16,-35),(103,61,5,13,22)][i]
        p += f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" transform="rotate({a} {x} {y})" fill="url(#leaf-shine)" clip-path="url(#leaf-{i})"/>'
    p += '<g fill="none" stroke="#a4d84b" stroke-linecap="round" opacity=".46"><path d="M81 15C78 28 95 39 105 45M51 31Q65 43 90 44M62 55Q82 44 103 49M101 74Q99 60 110 54M120 57Q133 71 145 84" stroke-width="1.3"/></g>'
    return defs,p

def koala():
    defs = radial('fur','#d9d3ce','#b3ada9','#756f6c',cx='.38',cy='.29',r='.69')
    defs += radial('ear','#c2bebc','#a6a09e','#726b69',cx='.43',cy='.33',r='.72')
    defs += radial('pink','#ffc1be','#ee9295','#ba656e',cx='.40',cy='.35',r='.74')
    defs += radial('nose','#565352','#242322','#080909',cx='.38',cy='.25',r='.8')
    defs += radial('eye','#40382e','#17140e','#020302',cx='.36',cy='.29',r='.85')
    defs += radial('tongue','#ff696b','#f64b50','#bc1722',cx='.43',cy='.38',r='.82')
    defs += radial('mouth','#730910','#400002','#1b0000',cx='.5',cy='.87',r='.9')
    defs += edge_filter('fur-edge','#625c5a','.32','1.6')+edge_filter('ear-edge','#625c5a','.38','1.3')
    ear='M79 53C76 40 61 31 48 29C41 28 39 31 45 35C30 33 19 40 17 47C16 51 19 52 24 51C16 57 10 66 10 74Q10 81 16 79C10 86 10 96 16 103Q19 106 22 103C20 114 28 122 32 118C35 125 43 122 50 118L65 88Z'
    inner='M64 55C51 47 41 54 35 63L38 65L30 71L33 74L29 83L33 83L30 91L35 91L34 98L39 96L41 105C51 100 57 81 64 55Z'
    defs += '<radialGradient id="ear-volume"><stop stop-color="#dfd9d4" stop-opacity=".65"/><stop offset=".45" stop-color="#c9c3be" stop-opacity=".3"/><stop offset="1" stop-color="#b4aeaa" stop-opacity="0"/></radialGradient><filter id="pink-soft" x="-15%" y="-15%" width="130%" height="130%" color-interpolation-filters="sRGB"><feGaussianBlur stdDeviation=".85"/></filter>'
    defs += f'<clipPath id="ear-clip"><path d="{ear}"/></clipPath>'
    p=''
    # Place each ear independently, keeping highlights on the upper left.
    for flip in [False, True]:
        transform=' transform="translate(192 0) scale(-1 1)"' if flip else ''
        p += '<g'+transform+'>'+path(ear,'ear','ear-edge')
        p += '<g clip-path="url(#ear-clip)">'
        for x,y,rx,ry,a in [(54,41,17,8,27),(33,47,17,7,-24),(24,66,10,15,25),(21,86,9,14,12),(33,106,10,17,-10)]:
            p += f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" transform="rotate({a} {x} {y})" fill="url(#ear-volume)"/>'
        p += '</g>'+path(inner,'pink','pink-soft')+'</g>'
    head='M95 49C67 48 48 66 39 93C32 114 33 137 47 149C61 162 79 163 96 163C117 163 140 157 151 143C165 125 157 93 145 75C133 56 115 48 95 49Z'
    p += path(head,'fur','fur-edge')
    for x in [68,126]:
        p += f'<ellipse cx="{x}" cy="103" rx="8.7" ry="11.1" fill="#d8d1cb"/><ellipse cx="{x}" cy="102.5" rx="7.7" ry="10.5" fill="url(#eye)"/><ellipse cx="{x-1.4}" cy="98" rx="2" ry="2.4" fill="#fff" opacity=".94"/><circle cx="{x+1.4}" cy="108" r=".6" fill="#8d795c" opacity=".5"/>'
    mouth='M79 129C88 134 103 135 115 129C110 144 104 151 97 151C88 152 82 141 79 129Z'
    p += '<path d="M78 129C87 133 105 135 116 129" fill="none" stroke="#796e68" stroke-width="2" stroke-linecap="round"/>'+path(mouth,'mouth')
    p += '<path d="M85 144C89 135 103 135 109 144C106 149 102 151 97 151C93 151 88 148 85 144Z" fill="url(#tongue)"/>'
    p += '<path d="M97 126L97 130Q90 135 81 131M97 130Q105 135 113 131" fill="none" stroke="#302321" stroke-width="1.4" stroke-linecap="round"/>'
    nose='M96 92C85 91 79 108 81 119C82 127 87 130 97 130C107 130 112 126 112 119C113 107 106 92 96 92Z'
    p += path(nose,'nose')
    p += '<path d="M86 122Q87 126 91 127M103 127Q108 126 109 122" fill="none" stroke="#080808" stroke-width="1.6" stroke-linecap="round" opacity=".65"/>'
    return defs,p

def rebuild(slug,title):
    defs,parts={'strawberry':strawberry,'koala':koala}[slug]()
    svg='<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192" role="img" aria-label="'+html.escape(title,quote=True)+'"><defs>'+defs+'</defs>'+parts+'</svg>\n'
    source=ROOT/'png'/f'{slug}.png'
    return svg,{'source':f'png/{slug}.png','sourceSha256':hashlib.sha256(source.read_bytes()).hexdigest(),'strategy':f'component-authored-reference-fitted-{slug}-with-rounded-material-volume-and-sculpted-details'}
