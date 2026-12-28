"""Component drawings for the chat collection. All coordinates use the 192px canvas."""
from pathlib import Path

# Skin highlight, midtone, edge and crease colours
TONES = [
    ('fff794', 'ffc028', 'e67906', 'ad4b0c'),
    ('fff0d5', 'f6cda7', 'd68960', '914836'),
    ('ffe5bd', 'e9b486', 'ba6948', '803b27'),
    ('f7c392', 'c78555', '8f4932', '5e281e'),
    ('cf9263', '96593e', '643325', '40211b'),
    ('996349', '633829', '3b201b', '261411'),
]
INK = '#452421'
# Drawn straight into sources/vectors, so there is nothing here to write them from.
OWN_MASTER = {'confused'}
GOLD = 'url(#g)'
SKIN = 'url(#s)'


def paint(name, colours):
    stops = ''.join(f'<stop offset="{n}" stop-color="#{c}"/>' for n, c in zip(('0','.72','1'), colours))
    return f'<radialGradient id="{name}" cx=".4" cy=".3" r=".73">{stops}</radialGradient>'


def path(d, colour=INK):
    return f'<path fill="{colour}" d="{d}"/>'


def line(d, w=8, colour=INK):
    return f'<path fill="none" stroke="{colour}" stroke-width="{w}" d="{d}"/>'


def oval(x, y, rx, ry, colour=INK):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{colour}"/>'


def mirror(shape):
    return f'<g transform="translate(192) scale(-1 1)">{shape}</g>'


def pair(shape):
    return shape + mirror(shape)


def eye(x, y, r):
    return oval(x,y,r,r+3,'#261c29') + oval(x-4,y-6,r//3,r//3,'white') + oval(x+5,y+5,2,2,'#edf5ff')


def drawing(name, tone):
    crease = '#' + TONES[tone][-1]
    face = oval(96,96,85,85,GOLD)
    smile = line('M66 120Q96 149 126 120',9)
    shut = pair(line('M42 81Q58 94 74 81'))
    eyes = eye(61,82,11) + eye(131,82,11)
    if name == 'eyes':
        return ''.join(oval(x,96,41,64,'url(#w)') + oval(x-11,96,26,39,'#7d4932') +
                       eye(x-13,95,21) + oval(x-21,78,8,9,'white') for x in (53,139))
    if name == 'hundred':
        return line('M22 70L48 43 28 133M95 37C65 40 42 137 76 124C101 115 124 31 95 37ZM159 25C127 30 102 127 138 112C164 101 188 20 159 25Z',15,'url(#r)') + line('M52 149Q107 128 163 129M61 169Q112 149 155 149',10,'#ea1744')
    if name == 'holding-tears':
        return face + pair(line('M34 61Q55 60 70 40',7)) + eye(61,91,23) + eye(131,91,23) + pair(path('M35 96Q60 100 86 93C86 123 36 130 35 96','#54c3fd')+line('M46 103L60 104',4,'white')) + line('M78 132Q96 147 114 132',7)
    if name == 'tired':
        return face + pair(oval(61,90,27,23,'#c2763c')+oval(61,84,24,18,'white')+oval(62,86,10,13)+path('M33 89Q32 55 89 69L90 79Z','#ed9b30')+line('M35 83L86 75',6)+line('M49 115Q63 120 76 113',4,'#9a552e'))+line('M76 142Q98 131 117 142')
    if name == 'salute':
        return face + smile + eyes + pair(line('M46 61L74 58',6)) + path('M13 56L61 29Q68 25 80 30L119 48Q129 58 116 62L73 53 45 80 11 100Z','#c86a0b') + path('M12 51L62 24Q70 21 80 25L119 45Q129 55 116 58L73 49 43 76 12 94Z',GOLD) + line('M67 35L103 50',4,'#de8e22')
    if name == 'melting':
        return path('M28 97C14 33 68 8 106 16C153 23 181 61 159 111C144 143 184 135 182 152C181 172 135 153 124 169Q103 188 76 169C60 159 16 175 12 149C9 130 40 142 28 97Z',GOLD) + eye(66,84,10)+eye(128,100,11)+line('M58 115Q80 147 117 132')+line('M25 148L49 151',4,'#ffe88a')
    if name == 'distorted':
        return path('M17 78Q14 11 90 14C185 7 206 124 142 161C128 170 111 180 85 177Q7 172 17 78',GOLD) + oval(60,74,36,44,'white')+oval(135,90,34,41,'white')+eye(58,72,15)+eye(140,89,11)+path('M51 130Q101 114 147 146Q91 168 51 130')+line('M70 133L122 141',7,'white')
    if name == 'cracking':
        return face + eyes + smile + path('M104 10L82 55L101 73L86 100L108 127L86 166L96 180L120 123L99 99L116 67L94 51Z','#7b3c19')+line('M104 106L130 101L149 114M93 44L75 31L59 35',5,'#934622')
    if name == 'exhale':
        return face + shut + oval(101,123,14,17) + path('M101 123Q124 121 137 130C146 103 183 115 174 140C198 168 153 184 143 160Q129 171 125 151Z','url(#w)')+line('M108 127Q136 132 142 147',5,'#7caad7')
    if name == 'shaking':
        return oval(96,96,64,74,GOLD)+pair(line('M27 36Q4 61 20 93M15 112L28 144',8,'#5087c9'))+pair(line('M49 68L77 82 52 92',8))+line('M60 123Q71 102 84 123T108 123T132 123',10)
    if name == 'facepalm':
        return path('M29 176Q33 136 96 130Q157 131 163 176Z','#7358d7')+oval(96,76,73,65,'#573329')+oval(96,89,62,59,SKIN)+path('M24 88Q63 89 80 50Q118 78 163 73Q158 9 84 16Q30 25 24 88','#59352d')+pair(line('M50 90Q65 100 77 90',6))+line('M73 127Q94 114 109 127',6)+path('M130 180L113 145Q93 140 80 113L55 101Q42 89 62 88L85 95 68 65Q69 51 81 57L89 64Q81 42 98 48L123 72Q135 65 141 82L153 133 165 170Z',crease)+path('M134 179L117 142Q97 137 83 110L56 98Q52 92 61 92L90 101 71 65Q70 57 79 62L113 96 91 56Q90 48 99 53L130 87Q134 73 140 87L151 136 165 169Z',SKIN)
    if name in ('left-thumb','right-thumb'):
        hand = path('M179 62H101L37 37C11 28 7 57 27 66L63 83C48 91 51 105 59 111Q47 125 62 137Q57 154 76 157L131 159Q147 159 157 148H179Z',SKIN)
        hand += line('M63 83L99 79Q117 80 112 98L104 106Q118 115 103 131Q114 142 98 155M59 108L104 106M63 135L102 131',4,crease)
        return hand if name=='left-thumb' else mirror(hand)
    if name == 'heart-hands':
        half = path('M10 98L24 59L56 30Q78 21 96 47V85Q77 47 55 68Q34 91 96 143V167Q84 167 50 142L11 136Z',SKIN)
        return pair(half+line('M29 80L42 53 63 37M16 100L26 76M58 111L38 104',4,crease))
    if name == 'crossed-fingers':
        return path('M58 177L41 144L37 91Q37 75 51 76L65 84 114 20C124 5 146 19 135 37L108 81Q130 65 138 86L151 128Q154 144 130 177Z',SKIN)+path('M119 91L79 24Q64 2 51 20Q45 29 53 42L90 111Z',SKIN)+line('M100 56L119 89M64 59L81 87M41 91Q52 79 94 116Q101 130 87 133L63 120M85 104Q87 90 121 82M112 108L140 99M125 132L145 124',5,crease)
    if name == 'raised-hands':
        palm = path('M27 175L29 140Q11 116 12 97V67Q16 60 24 67L28 94V49Q34 37 41 50L44 90 47 42Q54 32 60 43L60 89 67 54Q75 48 79 58L74 104Q91 86 93 103L76 139 69 175Z',SKIN)+line('M31 101L33 87M45 97L46 85M60 96L61 85M72 108Q55 111 53 125',4,crease)
        return pair(palm)+line('M96 36V15M79 35L67 21M114 35L127 21',8,'#4782cf')
    if name == 'handshake':
        return path('M14 69L65 42L100 49L141 42L179 75L156 113L101 154L42 122Z',SKIN)+path('M66 43L133 86L159 115Q162 130 144 126Q148 139 128 139Q126 156 109 149Q100 161 81 148L29 107Z',SKIN)+line('M147 127L118 105M128 139L105 120M110 149L90 132M57 114L48 124M74 124L65 136M88 134L81 146',6,crease)+path('M120 46Q98 36 83 48L58 75Q53 92 74 87L98 71 139 96Z',SKIN)+line('M57 76Q58 101 99 72L135 97',5,crease)+pair(path('M10 52L40 38L58 61 22 120 10 112Z','#4464a4'))
    if name == 'hug':
        return pair(oval(61,70,37,42,'url(#b)')+path('M10 154V130Q24 79 81 104L96 160Q44 177 10 154','url(#b)'))+line('M27 113Q48 145 124 125',26,'#94c4ff')+line('M165 114Q145 147 69 151',24,'#5285db')
    if name == 'mending-heart':
        return path('M96 172C-64 69 41 -21 96 55C151 -21 256 69 96 172Z','url(#r)')+path('M26 101L134 28Q152 27 164 38L44 127Z','url(#w)')+path('M32 64L140 139 119 155 14 84Z','url(#w)')+path('M59 140L171 63 179 86 79 159Z','url(#w)')
    raise KeyError(name)


def svg(name, tone=0):
    shape = drawing(name, tone)
    palette = dict(s=TONES[tone], g=TONES[0], w=('ffffff','f2f8ff','a2b2cc'),
                   r=('ff6b66','f71b43','aa0829'), b=('88beff','4782de','23499b'))
    defs = ''.join(paint(k,v) for k,v in palette.items() if f'#{k})' in shape)
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 192 192" stroke-linecap="round" stroke-linejoin="round">'
            f'<defs>{defs}</defs>{shape}</svg>\n')


if __name__ == '__main__':
    import json
    root = Path(__file__).resolve().parents[1]
    for entry in json.loads((root/'sources/chat.json').read_text()):
        if entry['slug'] in OWN_MASTER:
            continue
        for tone in range(6 if entry['toneable'] else 1):
            name = entry['slug']
            suffix = f'-tone{tone}' if tone else ''
            (root/'sources/vectors'/f'{name}{suffix}.svg').write_text(svg(name,tone))
