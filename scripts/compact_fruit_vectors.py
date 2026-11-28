"""Peeled banana and seeded strawberry with fitted component contours."""
from pathlib import Path
import hashlib,html
from compact_layered_food_vectors import radial,linear,path
from compact_food_vectors import edge_filter
ROOT=Path(__file__).resolve().parent.parent

def banana():
 flesh='M96 120C113 91 124 54 131 29C137 7 151 10 160 26C178 51 171 86 158 112L137 145Z'
 left='M31 123C30 109 41 92 59 86C79 75 96 78 106 90C123 109 114 124 102 135L87 140C94 120 98 103 84 98C70 94 48 112 40 121Q31 131 31 123Z'
 back='M132 118C148 110 162 111 172 122C187 140 173 166 165 177L143 177C156 156 151 135 141 129Z'
 fruit='M18 157C58 156 98 130 110 116C119 108 127 110 133 124C145 147 139 154 129 166C110 181 82 178 65 178C39 178 25 175 17 168Z'
 fold='M118 116C140 108 162 126 164 145C166 158 160 173 157 179L135 179C143 159 142 144 135 128C129 119 124 117 118 116Z'
 defs=radial('yellow','#fff27a','#ffcf2f','#cb8d00',r='.74')+radial('flesh','#ffffeb','#fff4c6','#dcba78',r='.72')+linear('peel-fold',[('0','#fff9d8'),('.4','#fff0ba'),('.75','#e8cb82'),('1','#c79939')],'0','0','1','0')+radial('stem','#c39245','#8a5719','#532e07')+edge_filter('peel-edge','#b47909','.45','1.5')+edge_filter('flesh-edge','#cfab6b','.35','1.7')
 parts=path(left,'yellow','peel-edge')+path(back,'yellow','peel-edge')+path(flesh,'flesh','flesh-edge')+path(fruit,'yellow','peel-edge')+path(fold,'peel-fold','flesh-edge')
 parts+='<path d="M33 116C49 89 81 84 97 101M22 158C61 155 96 132 109 118" fill="none" stroke="#fff399" stroke-width="2.3" stroke-linecap="round" opacity=".75"/><path d="M120 119C140 126 149 148 140 173" fill="none" stroke="#fffce1" stroke-width="2.8" stroke-linecap="round" opacity=".55"/>'
 parts+='<ellipse cx="17" cy="164" rx="6" ry="10" transform="rotate(-17 17 164)" fill="url(#stem)"/><ellipse cx="14.5" cy="161" rx="1.9" ry="5.8" transform="rotate(-17 14.5 161)" fill="#dfb26b" opacity=".5"/>'
 return defs,parts

def strawberry():
 fruit='M67 52C42 56 24 80 22 108C17 137 32 163 46 181Q47 184 51 184L90 184C118 169 143 146 158 121C175 89 158 61 132 54Z'
 defs=radial('berry','#ff7b7e','#f42237','#a30920',r='.72')+radial('leaf','#96d44c','#4ba015','#245a05',r='.72')+radial('seed','#fff399','#f7cc34','#c2870a')+linear('stem',[('0','#255b09'),('.5','#66b628'),('1','#2c680b')],'0','0','1','0')+edge_filter('berry-edge','#96051a','.4','2')+edge_filter('leaf-edge','#214b03','.65','2')
 defs+='<radialGradient id="berry-shine"><stop stop-color="#ffd6cf" stop-opacity=".65"/><stop offset="1" stop-color="#ff9295" stop-opacity="0"/></radialGradient>'+f'<clipPath id="berry-clip"><path d="{fruit}"/></clipPath>'
 parts=path(fruit,'berry','berry-edge')+'<g clip-path="url(#berry-clip)"><ellipse cx="53" cy="83" rx="23" ry="30" fill="url(#berry-shine)" transform="rotate(30 53 83)"/></g>'
 seeds=[(42,70,37),(66,67,35),(88,76,20),(110,84,10),(135,87,0),(36,93,10),(52,98,20),(78,100,20),(104,112,15),(131,109,12),(150,104,-5),(32,117,7),(48,124,20),(76,133,15),(98,139,25),(124,132,30),(47,154,0),(67,159,20),(89,160,30),(58,176,0)]
 parts+='<g clip-path="url(#berry-clip)">'
 for x,y,a in seeds:
  parts+=f'<g transform="translate({x} {y}) rotate({a})"><ellipse cy=".7" rx="3.6" ry="6.1" fill="#a91126" opacity=".55"/><ellipse rx="2.6" ry="4.8" fill="url(#seed)"/><ellipse cx="-.6" cy="-1.5" rx=".65" ry="1.8" fill="#fffbc5" opacity=".8"/></g>'
 parts+='</g>'
 parts+=path('M103 61L108 16C109 10 119 12 118 18L115 63Z','stem','leaf-edge')
 leaves=['M88 62C69 52 52 49 48 37C45 49 51 60 69 65Z','M93 57C74 38 73 25 78 11C83 28 91 35 104 53Z','M106 60C124 48 133 47 145 42C150 57 132 64 114 65Z','M112 66C136 61 151 70 169 70C169 83 151 90 134 83Z','M114 69C143 75 151 88 164 105C144 104 127 90 114 81Z','M103 61C81 56 65 60 57 73C75 80 91 74 103 67Z','M109 61C124 61 128 75 112 89C102 102 98 86 102 75Z']
 for d in leaves:parts+=path(d,'leaf','leaf-edge')
 parts+='<path d="M61 49Q75 58 89 59M83 27Q86 40 96 50M118 63Q132 57 141 47M123 73Q141 78 157 78M116 77Q136 88 156 99M105 65Q82 65 65 71M110 69Q111 80 109 88" fill="none" stroke="#83bb43" stroke-width=".8" opacity=".45" stroke-linecap="round"/>'
 return defs,parts

def rebuild(slug,title):
 defs,parts={'banana':banana,'strawberry':strawberry}[slug]()
 svg='<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192" role="img" aria-label="'+html.escape(title,quote=True)+'"><defs>'+defs+'</defs>'+parts+'</svg>\n'
 source=ROOT/'png'/f'{slug}.png'
 return svg,{'source':f'png/{slug}.png','sourceSha256':hashlib.sha256(source.read_bytes()).hexdigest(),'strategy':f'component-authored-reference-fitted-{slug}-with-compact-material-gradients'}
