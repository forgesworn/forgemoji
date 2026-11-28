"""Fitted farm-animal faces and mallard profile, with small material fields."""
from pathlib import Path
import hashlib,html
from compact_layered_food_vectors import radial,linear,path
from compact_food_vectors import edge_filter
ROOT=Path(__file__).resolve().parent.parent

def shared():
 return '<radialGradient id="white" cx=".4" cy=".28" r=".9"><stop stop-color="#fffdf6"/><stop offset=".6" stop-color="#f6efe4"/><stop offset="1" stop-color="#c6b9a7"/></radialGradient>'+edge_filter('white-edge','#9d8c76','.43','2.2')+radial('eye','#75654a','#1f170c','#060603',r='.7')+radial('red','#ff665c','#ec201e','#a90809',r='.7')+edge_filter('red-edge','#991008','.6','2')+radial('gold','#fff34c','#ffc713','#d88600',r='.7')+edge_filter('gold-edge','#b96800','.55','1.4')+radial('tongue','#f9544b','#dc2427','#8b070d',r='.73')+linear('mouth',[('0','#250902'),('.6','#4b0e06'),('1','#930e08')])+'<radialGradient id="shine"><stop stop-color="#fff9e7" stop-opacity=".85"/><stop offset="1" stop-color="#ffeecf" stop-opacity="0"/></radialGradient>'
def eyes(positions,rx=7.5,ry=11.5):
 out=''
 for x,y in positions:out+=f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="url(#eye)"/><ellipse cx="{x-1.4}" cy="{y-5}" rx="2.4" ry="3.5" fill="url(#shine)"/>'
 return out

def chicken():
 head='M93 44C126 39 148 66 157 98C164 126 175 127 172 142C171 152 163 157 157 151C150 174 128 181 97 181C63 181 42 178 34 153C28 159 19 153 19 143C19 130 30 123 36 107C47 72 63 44 93 44Z'
 comb='M64 41C60 26 71 19 82 25C86 1 113 7 111 29C128 29 126 47 121 56C117 66 110 64 103 52C91 43 80 45 69 54L64 47Z'
 defs=shared();parts=path(head,'white','white-edge')+path(comb,'red','red-edge')
 parts+=path('M87 120C79 121 72 140 72 151C72 166 85 167 92 159C101 150 101 134 97 124Z','red','red-edge')+path('M104 121C101 129 97 146 103 157C110 168 128 165 126 150C125 140 119 126 114 121Z','red','red-edge')
 parts+=eyes([(73,90),(127,90)],8,12)
 parts+=path('M79 106C81 98 96 92 105 97C114 101 122 108 121 112C117 130 108 139 101 139C92 138 82 128 79 110Z','gold','gold-edge')
 parts+=path('M83 110Q101 113 118 110C113 127 108 133 101 134C92 132 88 123 83 110Z','mouth')+path('M91 126C94 119 107 119 111 125Q107 133 101 133Q95 132 91 126Z','tongue')
 parts+=path('M79 107C88 96 94 90 102 90C109 90 115 98 122 107Q124 111 119 112C104 115 91 113 79 112Q76 111 79 107Z','gold','gold-edge')
 return defs,parts

def cow():
 head='M96 37C61 34 47 54 42 82C35 106 29 130 40 146C56 165 135 164 151 145C157 129 151 103 148 84C141 53 128 35 96 37Z'
 defs=shared()+radial('cream','#fff8e3','#f4e7ca','#c5ad85',r='.73')+radial('charcoal','#696660','#3b3934','#201f1c',r='.74')+radial('horn','#fff2b8','#e3b85e','#b57627',r='.73')+radial('pink','#ffc4bd','#f59994','#bd5b60',r='.71')+edge_filter('pink-edge','#bd6060','.5','1.8')+radial('nostril','#a91424','#85121c','#57040c',cx='.5',cy='.4',r='.62')+f'<clipPath id="head-clip"><path d="{head}"/></clipPath>'
 parts=path('M58 57C44 56 39 38 48 23Q52 17 52 27C50 38 60 42 68 45Z','horn','white-edge')+path('M123 45C133 42 133 34 132 27Q130 17 136 23C148 36 147 51 134 58Z','horn','white-edge')
 parts+=path('M51 60C34 50 15 52 9 60Q8 65 12 72C25 85 42 86 54 72Z','charcoal')+path('M137 62C155 49 177 56 181 61Q185 67 178 74C164 87 146 86 136 76Z','charcoal')
 parts+=path('M10 67C20 64 39 79 52 68Q50 80 39 82C28 86 18 78 12 74Z','pink')+path('M142 71C157 77 171 64 180 67C174 80 161 85 149 82Z','pink')
 parts+=path(head,'cream','white-edge')+'<g clip-path="url(#head-clip)">'+path('M81 36C66 55 90 68 84 87C81 109 57 108 40 125L26 117L35 55Z','charcoal')+'</g>'
 parts+=eyes([(67,94),(121,94)],7.8,11.8)
 parts+=path('M38 124C42 113 57 109 96 108C130 107 150 112 153 127C160 151 136 169 97 169C62 169 36 154 37 132Z','pink','pink-edge')
 for x in [73,119]:parts+=f'<ellipse cx="{x-.6}" cy="126" rx="7" ry="8" fill="#ffbbb2" opacity=".6"/><ellipse cx="{x}" cy="126" rx="6.3" ry="7.2" fill="url(#nostril)"/>'
 parts+=path('M77 143Q97 149 113 143Q116 141 114 147C109 159 100 163 91 159C83 156 78 152 77 147Q74 142 77 143Z','mouth')+path('M83 154C86 147 106 147 109 154Q104 161 96 161Q88 160 83 154Z','tongue')
 return defs,parts

def duck():
 body='M65 119C86 105 108 109 128 115C148 119 155 111 164 107C177 98 175 112 176 118C185 109 189 130 182 149C182 171 157 179 122 181C86 183 52 176 51 158C48 145 53 128 65 119Z'
 wing='M182 126C173 128 178 121 170 123C150 130 139 125 128 139C116 152 119 171 132 177C146 180 180 164 181 148Z'
 green='M94 116C103 127 128 116 134 105C156 93 165 77 164 56C164 30 143 11 122 11C101 9 84 25 77 46C71 64 73 79 83 98Z'
 defs=shared()+radial('green','#4bc46b','#179e3b','#045422',r='.73')+edge_filter('green-edge','#03441b','.65','2.3')+radial('brown','#b47b4e','#90542d','#54280f',r='.74')+edge_filter('brown-edge','#4d260f','.6','2.3')+radial('wing','#d8b78e','#be956c','#8b6040',r='.74')
 parts='<g transform="translate(-12 0)">'+path(body,'brown','brown-edge')+path(wing,'wing','brown-edge')+path('M53 142C48 151 51 164 58 169L60 153C62 142 72 131 78 126C69 128 59 133 53 142Z','brown')
 parts+='</g><g transform="translate(-17 0)">'+path(green,'green','green-edge')+path('M91 111C98 120 117 125 134 114L135 123C119 133 102 132 88 122Z','white','white-edge')
 parts+=eyes([(116,54)],9.2,12.5)+'</g>'
 # The lower bill wraps around an open red mouth rather than closing the gap.
 lower='M46 81C59 83 75 71 89 77C103 87 79 107 64 113C52 118 35 112 44 99Z'
 parts+=path(lower,'gold','gold-edge')+path('M49 84C63 87 83 78 87 80C82 94 65 107 52 108C43 110 39 104 46 96Z','mouth')
 parts+=path('M47 102C55 97 67 99 72 100Q63 109 52 109Q42 108 47 102Z','tongue')
 upper='M58 58C66 54 74 59 75 66C79 74 90 72 91 78C87 91 63 91 44 84C32 82 25 80 20 78C16 74 18 68 23 67C34 66 42 69 49 67C56 65 54 61 58 58Z'
 parts+=path(upper,'gold','gold-edge')+path('M22 76C23 71 36 78 47 83C37 85 24 82 22 76Z','brown')+'<ellipse cx="66" cy="68" rx="2.7" ry="1.7" transform="rotate(-25 66 68)" fill="#9e5903"/>'
 return defs,parts

def rebuild(slug,title):
 defs,parts={'chicken':chicken,'cow':cow,'duck':duck}[slug]()
 svg='<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192" role="img" aria-label="'+html.escape(title,quote=True)+'"><defs>'+defs+'</defs>'+parts+'</svg>\n'
 source=ROOT/'png'/f'{slug}.png'
 return svg,{'source':f'png/{slug}.png','sourceSha256':hashlib.sha256(source.read_bytes()).hexdigest(),'strategy':f'component-authored-reference-fitted-{slug}-with-material-volume-and-expression'}
