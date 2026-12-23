#!/usr/bin/env python3
# Dossiê das equipas + capas animadas (vídeo) · Torneio Global Portugal
import os, sys, random, subprocess
sys.path.insert(0, '/home/claude/dos')
import gen
from gen import R, FD, T, GROUPS, M, table
from PIL import Image, ImageFont

OUT = f'{R}/eq'
HT = f'{R}/eqhtml'
for d in (OUT, HT):
    os.makedirs(d, exist_ok=True)
CSS = gen.CSS.replace('%FD%', FD)
logo = gen.logo

ANIM_CSS = """
@keyframes kb{0%{transform:scale(1.04)}50%{transform:scale(1.11)}100%{transform:scale(1.04)}}
@keyframes glowp{0%,100%{opacity:.5}50%{opacity:1}}
@keyframes beam{0%{transform:rotate(var(--a0))}50%{transform:rotate(var(--a1))}100%{transform:rotate(var(--a0))}}
@keyframes flash{0%{opacity:0;transform:scale(.4)}3%{opacity:1;transform:scale(1.3)}9%{opacity:0;transform:scale(.6)}100%{opacity:0}}
@keyframes fall{from{transform:translateY(-140px)}to{transform:translateY(1520px)}}
@keyframes flut{0%{transform:translateX(0) rotate3d(1,.35,.2,0deg)}50%{transform:translateX(var(--sw)) rotate3d(1,.35,.2,180deg)}100%{transform:translateX(0) rotate3d(1,.35,.2,360deg)}}
@keyframes rise{0%{transform:translateY(0);opacity:0}12%{opacity:1}85%{opacity:.9}100%{transform:translateY(-1500px);opacity:0}}
@keyframes spin{from{transform:rotate(0deg)}to{transform:rotate(360deg)}}
@keyframes floaty{0%,100%{transform:translateY(0)}50%{transform:translateY(-12px)}}
@keyframes shine{0%{background-position:130% 0}24%{background-position:-30% 0}100%{background-position:-30% 0}}
@keyframes pop{0%{transform:scale(1);filter:drop-shadow(0 0 0 rgba(255,224,138,0))}5%{transform:scale(1.16);filter:drop-shadow(0 0 20px rgba(255,224,138,.95))}13%{transform:scale(1);filter:drop-shadow(0 0 0 rgba(255,224,138,0))}100%{transform:scale(1);filter:drop-shadow(0 0 0 rgba(255,224,138,0))}}
@keyframes twinkle{0%,100%{transform:scale(0) rotate(0deg);opacity:0}8%{transform:scale(1) rotate(45deg);opacity:1}20%{transform:scale(0) rotate(90deg);opacity:0}}
@keyframes nudge{0%,100%{transform:translateX(0)}50%{transform:translateX(12px)}}
@keyframes pulse{0%,100%{transform:scale(1)}50%{transform:scale(1.045)}}
@keyframes sweep{0%{transform:translateX(-160%) skewX(-18deg)}30%{transform:translateX(330%) skewX(-18deg)}100%{transform:translateX(330%) skewX(-18deg)}}
.kb{animation:kb 8s ease-in-out infinite;transform-origin:50% 40%}
.glowp{animation:glowp 4s ease-in-out infinite}
.beam{position:absolute;top:-160px;width:240px;height:1750px;transform-origin:50% 0;mix-blend-mode:screen;animation:beam 8s ease-in-out infinite}
.beam img{width:100%;height:100%;display:block}
.fl{position:absolute;border-radius:50%;background:#fff;box-shadow:0 0 12px 5px rgba(255,255,255,.75);opacity:0;animation:flash 2s linear infinite}
.cf{position:absolute;top:0;animation:fall 8s linear infinite}
.cf i{display:block;width:100%;height:100%;border-radius:2px;opacity:.95;animation:flut 2s ease-in-out infinite}
.sp{position:absolute;bottom:-20px;border-radius:50%;animation:rise 8s linear infinite}
.rays{position:absolute;border-radius:50%;background:repeating-conic-gradient(from 0deg,var(--rc) 0deg 5deg,rgba(0,0,0,0) 5deg 20deg);-webkit-mask-image:radial-gradient(circle,#000 16%,rgba(0,0,0,0) 68%);mask-image:radial-gradient(circle,#000 16%,rgba(0,0,0,0) 68%);animation:spin 16s linear infinite}
.floaty{animation:floaty 4s ease-in-out infinite}
.tshine{position:absolute;overflow:hidden;-webkit-mask-size:100% 100%;mask-size:100% 100%}
.tshine:after{content:'';position:absolute;top:-10%;bottom:-10%;left:0;width:30%;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.8),rgba(255,255,255,0));animation:sweep 4s ease-in-out infinite}
.shine{background:linear-gradient(100deg,#fff 0%,#fff 40%,#ffd977 46%,#fffaf0 50%,#ffd977 54%,#fff 60%,#fff 100%);background-size:260% 100%;-webkit-background-clip:text;background-clip:text;color:transparent!important;text-shadow:none!important;animation:shine 4s linear infinite}
.lgw{display:inline-block;animation:pop 4s linear infinite}
.tw{position:absolute;filter:drop-shadow(0 0 8px #ffe08a);animation:twinkle 2s ease-in-out infinite}
.tw i{display:block;width:100%;height:100%;background:#fffbe6;clip-path:polygon(50% 0,61% 39%,100% 50%,61% 61%,50% 100%,39% 61%,0 50%,39% 39%)}
.ftr b{display:inline-block;animation:nudge 1s ease-in-out infinite}
.pulse{animation:pulse 2s ease-in-out infinite}
"""


def rgba(hexc, a):
    h = hexc.lstrip('#')
    return f'rgba({int(h[0:2], 16)},{int(h[2:4], 16)},{int(h[4:6], 16)},{a})'


_F = {}


def fw(text, font, size):
    if (font, size) not in _F:
        _F[(font, size)] = ImageFont.truetype(FD + font, size)
    return _F[(font, size)].getlength(text)


def fit(text, font, maxw, smax, smin=40):
    s = smax
    while s > smin and fw(text, font, s) > maxw:
        s -= 2
    return s


# ------------------------------------------------------------------ moldura
def corners(light=False):
    c = ''
    for pos, bw in (('top:40px;left:40px', 'border-width:3px 0 0 3px'), ('top:40px;right:40px', 'border-width:3px 3px 0 0'),
                    ('bottom:40px;left:40px', 'border-width:0 0 3px 3px'), ('bottom:40px;right:40px', 'border-width:0 3px 3px 0')):
        c += f'<div class="cn" style="{pos};{bw};{"border-color:#7c3aed" if light else ""}"></div>'
    return c


def wrap(n, N, inner, bg='A', light=False, ovl=None, posy='50%', back='', anim=False):
    if light:
        base = ('<div class="bg" style="background:radial-gradient(900px 700px at 95% 5%,rgba(217,70,239,.30),transparent 60%),'
                'radial-gradient(800px 700px at 0% 100%,rgba(255,59,92,.25),transparent 60%),linear-gradient(180deg,#fff7e8,#ffeacb)"></div>')
        col = '#2b0d52'
    else:
        ov = ovl or 'linear-gradient(180deg,rgba(26,8,64,.45) 0%,rgba(30,8,72,.78) 45%,rgba(14,4,36,.95) 100%)'
        base = (f'<div class="bg{" kb" if anim else ""}" style="background-image:url(file://{R}/bg/{bg}.jpg);background-position:50% {posy}"></div>'
                f'<div class="ov" style="background:{ov}"></div>'
                f'<div class="ov{" glowp" if anim else ""}" style="background:radial-gradient(700px 500px at 100% 0%,rgba(217,70,239,.30),transparent 65%),'
                f'radial-gradient(700px 500px at 0% 100%,rgba(255,59,92,.24),transparent 65%)"></div>')
        col = '#fff'
    hc = '#7c3aed' if light else '#ffe08a'
    hdr = (f'<div class="hdr"><img class="g" src="file://{R}/lg/globalpro_{"d" if light else "w"}.png">'
           f'<div class="tg" style="color:{hc}"><span>Torneio Global<br>Portugal</span><img src="file://{R}/lg/trofeu.png"></div></div>')
    ftr = (f'<div class="ftr" style="color:{"#4c1d95" if light else "rgba(255,255,255,.85)"}"><span>@globalproportugal</span>'
           f'<span>globalproesports.com</span><span><b style="color:{hc}">{"Fim" if n >= N else "Arrasta →"}</b> {n:02d}/{N}</span></div>')
    return (f'<!doctype html><meta charset="utf-8"><style>{CSS}{ANIM_CSS}</style>'
            f'<div class="s" style="color:{col}">{base}{back}<div class="frame" style="{"border-color:rgba(124,58,237,.55)" if light else ""}"></div>'
            f'{corners(light)}{hdr}{inner}{ftr}</div>')


def head(idx, eyebrow, light=False):
    c = '#7c3aed' if light else '#ffe08a'
    st = '-webkit-text-stroke:3px rgba(124,58,237,.45)' if light else ''
    return (f'<div class="abs" style="left:62px;top:150px"><div class="eb" style="color:{c}"><span>{eyebrow}</span><i style="background:{c}"></i></div></div>'
            f'<div class="abs idx" style="right:64px;top:128px;{st}">{idx}</div>')


# ------------------------------------------------------------------ camadas animadas
def beams(rng):
    out = ''
    for x, a0, a1 in ((170, -26, -10), (540, -10, 10), (910, 26, 10)):
        out += (f'<div class="beam" style="left:{x - 120}px;--a0:{a0}deg;--a1:{a1}deg;animation-delay:{-rng.uniform(0, 8):.2f}s">'
                f'<img src="file://{R}/bg/beam.png"></div>')
    return out


def flashes(rng, n=44, y0=330, y1=760):
    out = ''
    for _ in range(n):
        dur = rng.choice([2, 4]); s = rng.uniform(3, 6)
        out += (f'<div class="fl" style="left:{rng.uniform(60, 1020):.0f}px;top:{rng.uniform(y0, y1):.0f}px;width:{s:.1f}px;height:{s:.1f}px;'
                f'animation-duration:{dur}s;animation-delay:{-rng.uniform(0, dur):.2f}s"></div>')
    return out


CONF = ['#f2c14e', '#ffe08a', '#d946ef', '#ff3b5c', '#7c3aed', '#ffffff']


def confetti(rng, n=48, cols=CONF):
    out = ''
    for _ in range(n):
        dur = rng.choice([4, 8, 8]); fd = rng.choice([1, 2])
        out += (f'<div class="cf" style="left:{rng.uniform(0, 1080):.0f}px;width:{rng.uniform(9, 17):.0f}px;height:{rng.uniform(5, 9):.0f}px;'
                f'animation-duration:{dur}s;animation-delay:{-rng.uniform(0, dur):.2f}s">'
                f'<i style="background:{rng.choice(cols)};animation-duration:{fd}s;animation-delay:{-rng.uniform(0, fd):.2f}s;--sw:{rng.uniform(-36, 36):.0f}px"></i></div>')
    return out


def sparks(rng, acc, n=42):
    out = ''
    for _ in range(n):
        s = rng.uniform(3, 7); dur = rng.choice([4, 8]); c = rng.choice([acc, '#ffe08a', '#ffffff', '#d946ef'])
        out += (f'<div class="sp" style="left:{rng.uniform(20, 1060):.0f}px;width:{s:.1f}px;height:{s:.1f}px;background:{c};'
                f'box-shadow:0 0 {s * 3:.0f}px {s:.0f}px {rgba(c, .5)};animation-duration:{dur}s;animation-delay:{-rng.uniform(0, dur):.2f}s"></div>')
    return out


def twinkles(rng, pts):
    out = ''
    for x, y in pts:
        s = rng.uniform(22, 34)
        out += (f'<div class="tw" style="left:{x - s / 2:.0f}px;top:{y - s / 2:.0f}px;width:{s:.0f}px;height:{s:.0f}px;'
                f'animation-delay:{-rng.uniform(0, 2):.2f}s"><i></i></div>')
    return out


def trophy_block(cx, cy, size, rc='rgba(255,224,138,.30)'):
    r = size * 1.15
    tf = f'file://{R}/lg/trofeu.png'
    return (f'<div class="abs rays" style="left:{cx - r:.0f}px;top:{cy - r:.0f}px;width:{2 * r:.0f}px;height:{2 * r:.0f}px;--rc:{rc}"></div>'
            f'<div class="abs floaty" style="left:{cx - size / 2:.0f}px;top:{cy - size / 2:.0f}px;width:{size}px;height:{size}px">'
            f'<img src="{tf}" style="width:100%;height:100%;filter:drop-shadow(0 0 50px rgba(242,193,78,.55))">'
            f'<div class="tshine" style="inset:0;-webkit-mask-image:url({tf});mask-image:url({tf})"></div></div>')


# ------------------------------------------------------------------ dados (site)
PO = [('Quartos', 'vitoria', 'lamego', 0, 2), ('Quartos', 'lusesp', 'valedouro', 1, 0), ('Quartos', 'chaves', 'lusng', 6, 1),
      ('Quartos', 'tarolas', 'crazy', 1, 0), ('Meias', 'lamego', 'lusesp', 2, 0), ('Meias', 'chaves', 'tarolas', 1, 0),
      ('Final', 'lamego', 'chaves', 4, 5), ('3.º lugar', 'lusesp', 'tarolas', 1, 0)]
PH = {'Quartos': 'Quartos de final', 'Meias': 'Meias-finais', 'Final': 'Final', '3.º lugar': 'Jogo do 3.º lugar'}
DATES = {1: '22/11', 2: '22/11', 3: '29/11'}
NOTES = {
    ('vitoria', 'crazy'): 'Golos de TTVFREESTY18 (2) e Cafubsj*',
    ('crazy', 'vitoria'): 'Golo de Migasmarujo, assistência de Pedro_fcp17*',
    ('valedouro', 'nego'): 'Golos de Eduardo27santos e Xx_freitasjp_xX*',
    ('nego', 'valedouro'): 'Golo de Thor_ihr_Konig, assistência de DJZUKA*',
    ('vitoria', 'lamego'): 'Surpresa: o 14.º cabeça de série eliminou o 8.º',
    ('lusesp', 'valedouro'): 'O 12.º cabeça de série eliminou o 2.º',
    ('valedouro', 'lusesp'): 'Caiu frente ao 12.º cabeça de série',
    ('lusesp', 'lamego'): 'O Lamego seguiu para a final',
    ('tarolas', 'chaves'): 'Frente ao futuro campeão',
    ('lusesp', 'tarolas'): 'Bronze garantido',
    ('tarolas', 'lusesp'): 'Decisão do 3.º lugar',
    ('lusng', 'chaves'): 'Frente ao futuro campeão',
    ('crazy', 'tarolas'): 'O Tarolas seguiu até às meias-finais',
    ('viseu', 'chaves'): 'Só 1×0 frente ao futuro campeão',
    ('viseu', 'lamego'): 'Marcou 2 golos ao futuro vice-campeão',
    ('canelas', 'lamego'): 'O único jogo em que o Lamego não marcou',
    ('canelas', 'chaves'): 'Frente ao futuro campeão',
    ('nova', 'lusng'): 'A única derrota do Lusonix NG no grupo',
    ('lusng', 'nova'): 'A única derrota na fase de grupos',
    ('lusng', 'lusesp'): 'Dérbi Lusonix',
    ('lusesp', 'lusng'): 'Dérbi Lusonix',
    ('tropa', 'vitoria'): 'Frente ao líder 100% do grupo',
    ('bcboys', 'vitoria'): 'Frente ao líder 100% do grupo',
    ('dinastia', 'tarolas'): 'Frente ao líder 100% do grupo',
    ('nego', 'tarolas'): 'Frente ao líder 100% do grupo',
    ('carnide', 'lusesp'): 'Frente ao vencedor do grupo',
    ('carnide', 'lusng'): 'Frente ao 2.º do grupo',
}


def group_of(k):
    return next(g for g, ts in GROUPS.items() if k in ts)


def journey(k):
    js = []
    g = group_of(k)
    for rd, h, a, gh, ga in sorted(M[g]):
        if k in (h, a):
            mine = h == k
            js.append(dict(ph=f'Grupo {g} · {rd}.ª jornada', dt=DATES[rd], opp=a if mine else h, gf=gh if mine else ga, ga=ga if mine else gh))
    for ph, h, a, gh, ga in PO:
        if k in (h, a):
            mine = h == k
            js.append(dict(ph=PH[ph], dt='', opp=a if mine else h, gf=gh if mine else ga, ga=ga if mine else gh))
    for j in js:
        j['note'] = NOTES.get((k, j['opp']), '')
    return js


def stats(k):
    js = journey(k)
    V = sum(j['gf'] > j['ga'] for j in js); E = sum(j['gf'] == j['ga'] for j in js)
    g = group_of(k); tb = table(g); pos = [r['t'] for r in tb].index(k) + 1
    return dict(J=len(js), V=V, E=E, D=len(js) - V - E, GF=sum(j['gf'] for j in js), GA=sum(j['ga'] for j in js),
                CS=sum(j['ga'] == 0 for j in js), g=g, pos=pos, pts=tb[pos - 1]['p'])


def stage(k):
    s = stats(k)
    return ({'chaves': 'Campeão', 'lamego': 'Vice-campeão', 'lusesp': '3.º lugar · Bronze', 'tarolas': '4.º lugar'}.get(k)
            or ('Quartos de final' if k in ('vitoria', 'valedouro', 'lusng', 'crazy') else f'Fase de grupos · {s["pos"]}.º do Grupo {s["g"]}'))


# ------------------------------------------------------------------ histórias (dados reais do site)
INFO = {
    'lusesp': dict(accent='#ff3b52', tag='do 12.º cabeça de série ao pódio', head=('12.º', 'cabeça de série à entrada dos quartos, e acabou no pódio'),
                   facts=['Venceu o Grupo D no saldo de golos, à frente do Lusonix NG',
                          'Eliminou o 2.º cabeça de série, o Valedouro SC, por 1×0 nos quartos',
                          'Bronze com 1×0 ao Tarolas Esports e 3 jogos sem sofrer golos'],
                   hook='Entrou como 12.º cabeça de série e saiu com o bronze. 🥉',
                   story='Venceu o Grupo D no saldo de golos, eliminou o 2.º cabeça de série nos quartos e fechou o torneio com um 1×0 ao Tarolas Esports.',
                   verse=('Em todas estas coisas somos mais do que vencedores.', 'Romanos 8:37')),
    'tarolas': dict(accent='#e5e7eb', tag='a muralha do torneio', head=('0,5', 'golos sofridos por jogo, a melhor média defensiva do torneio'),
                    facts=['3 golos sofridos em 6 jogos, nunca mais do que 1 por jogo',
                           'Chegou às meias-finais só com vitórias: 4 em 4',
                           'As duas derrotas foram por 0×1, frente ao campeão e ao 3.º classificado'],
                    hook='0,5 golos sofridos por jogo: a melhor defesa do Torneio Global Portugal. 🧱',
                    story='Chegou às meias-finais com 4 vitórias em 4 jogos e só perdeu por 0×1, frente ao futuro campeão e no jogo do 3.º lugar.',
                    verse=('O nome do Senhor é torre forte; o justo corre para ela e está seguro.', 'Provérbios 18:10')),
    'vitoria': dict(accent='#22c55e', tag='só o vice-campeão o travou', head=('1', 'derrota em 4 jogos, frente ao futuro vice-campeão'),
                    facts=['Venceu o Crazy Dogss por 3×1, o outro apurado do Grupo A',
                           'Marcou em 3 dos 4 jogos que disputou',
                           'A única derrota foi nos quartos, por 0×2, frente ao Lamego eSports'],
                    hook='Só uma equipa venceu o Vitoria eSports neste torneio: a que chegou à final. 💚',
                    story='Passou a fase de grupos sem perder e só caiu nos quartos de final, frente ao Lamego eSports, futuro vice-campeão.',
                    verse=('Sede firmes e constantes, sempre abundantes na obra do Senhor.', '1 Coríntios 15:58')),
    'valedouro': dict(accent='#c9a15a', tag='caiu na estreia, levantou-se', head=('2.º', 'cabeça de série à entrada dos quartos de final'),
                      facts=['Perdeu a estreia por 1×3 com o Tarolas Esports e respondeu com duas vitórias seguidas',
                             '3×1 a Os Nego Joga, com golos de Eduardo27santos e Xx_freitasjp_xX*',
                             'Caiu nos quartos por 0×1 frente ao Lusonix Esports, futuro 3.º classificado'],
                      hook='Caiu na estreia, levantou-se e entrou nos quartos como 2.º cabeça de série. 💪',
                      story='Depois do 1×3 com o Tarolas Esports, venceu Os Nego Joga e o Dinastia Esp e garantiu o 2.º lugar do Grupo B.',
                      verse=('Ainda que caia, não ficará prostrado, porque o Senhor o sustém pela mão.', 'Salmos 37:24')),
    'crazy': dict(accent='#e5e7eb', tag='a força do 1×0', head=('2', 'vitórias por 1×0 que valeram os quartos de final'),
                  facts=['Venceu Tropa do 45 e BC Boys Esports, ambos por 1×0',
                         'Migasmarujo marcou frente ao Vitoria eSports, com assistência de Pedro_fcp17*',
                         'Caiu nos quartos por 0×1 frente ao Tarolas Esports, futuro 4.º classificado'],
                  hook='Duas vitórias por 1×0 e bilhete para os quartos de final. 🐶',
                  story='Terminou o Grupo A em 2.º lugar, com 6 pontos, e nos quartos só perdeu pela margem mínima.',
                  verse=('Ainda que o teu princípio seja pequeno, o teu último estado aumentará grandemente.', 'Jó 8:7')),
    'lusng': dict(accent='#ff2a3d', tag='o dono do dérbi Lusonix', head=('1×0', 'no dérbi frente ao Lusonix Esports'),
                  facts=['Depois de perder 1×2 na estreia, venceu os dois jogos seguintes por 1×0',
                         'Ganhou o dérbi Lusonix e terminou o Grupo D em 2.º, com 6 pontos',
                         'Nos quartos de final, caiu frente ao futuro campeão, o GD Chaves NL'],
                  hook='Perdeu na estreia, ganhou o dérbi e foi aos quartos de final. 🔴',
                  story='Respondeu à derrota da estreia com duas vitórias por 1×0, incluindo o dérbi frente ao Lusonix Esports.',
                  verse=('Melhor é o fim das coisas do que o princípio delas.', 'Eclesiastes 7:8')),
    'canelas': dict(accent='#3d6bff', tag='o muro que travou o Lamego', head=('0', 'golos sofridos frente ao Lamego eSports, o futuro vice-campeão'),
                    facts=['0×0 com o Lamego: o único jogo em que o vice-campeão não marcou',
                           'Venceu o Viseu eSports por 1×0 na estreia',
                           'Terminou a 1 ponto do apuramento, com 4 pontos'],
                    hook='O Lamego eSports marcou em todos os jogos do torneio. Menos num: contra o Canelas 2010. 🧤',
                    story='Somou 4 pontos no Grupo C, com uma vitória, um empate e uma derrota, e ficou a um ponto dos quartos de final.',
                    verse=('Eu, diz o Senhor, serei para ela um muro de fogo em redor.', 'Zacarias 2:5')),
    'nova': dict(accent='#a3e635', tag='bateu o Lusonix NG na estreia', head=('4', 'golos, o melhor ataque das equipas que saíram na fase de grupos'),
                 facts=['Venceu o Lusonix NG por 2×1, a única derrota do Lusonix NG na fase de grupos',
                        'Empatou 1×1 com o Carnide eSports',
                        'Terminou o Grupo D em 3.º lugar, com 4 pontos'],
                 hook='Bateu o Lusonix NG na estreia e teve o melhor ataque das equipas que saíram na fase de grupos. ⚡',
                 story='Somou 4 pontos no Grupo D e marcou 4 golos em 3 jogos.',
                 verse=('Eis que farei uma coisa nova; agora sairá à luz.', 'Isaías 43:19')),
    'tropa': dict(accent='#e8b04b', tag='a defesa menos batida', head=('2', 'golos sofridos em todo o torneio, o número mais baixo das 16 equipas'),
                  facts=['Venceu o BC Boys Esports por 1×0 na 2.ª jornada',
                         'As duas derrotas foram por 0×1, com o Crazy Dogss e o Vitoria eSports',
                         'Terminou o Grupo A em 3.º lugar, com 3 pontos'],
                  hook='Só 2 golos sofridos em todo o torneio. Nenhuma das 16 equipas sofreu menos. 🛡️',
                  story='Perdeu só pela margem mínima com os dois apurados do Grupo A e venceu o BC Boys Esports.',
                  verse=('O Senhor é a minha força e o meu escudo.', 'Salmos 28:7')),
    'nego': dict(accent='#ffb020', tag='a estreia com vitória', head=('3', 'pontos e o 3.º lugar no Grupo B'),
                 facts=['Venceu o Dinastia Esp por 1×0 na primeira jornada',
                        'Thor_ihr_Konig marcou frente ao Valedouro SC, com assistência de DJZUKA*',
                        'Perdeu por 0×1 com o Tarolas Esports, que terminou o torneio em 4.º'],
                 hook='Entraram no Torneio Global Portugal a ganhar: 1×0 na primeira jornada. 🔥',
                 story='Terminou o Grupo B em 3.º lugar, com 3 pontos, num grupo com o futuro 4.º classificado do torneio.',
                 verse=('Tudo posso naquele que me fortalece.', 'Filipenses 4:13')),
    'viseu': dict(accent='#93c5fd', tag='deu luta até ao campeão', head=('1×0', 'foi tudo o que o futuro campeão conseguiu frente ao Viseu'),
                  facts=['Perdeu só por 0×1 frente ao GD Chaves NL, o futuro campeão',
                         'Defrontou os dois finalistas do torneio, GD Chaves NL e Lamego eSports, ainda na fase de grupos',
                         'Estreou-se frente ao Canelas 2010 (0×1)'],
                  hook='O campeão só ganhou ao Viseu eSports pela margem mínima. 💙',
                  story='Num Grupo C com o campeão e o vice-campeão, marcou 2 golos ao Lamego e perdeu só por 0×1 com o GD Chaves NL.',
                  verse=('Esforçai-vos, e não desfaleçam as vossas mãos, porque a vossa obra tem uma recompensa.', '2 Crónicas 15:7')),
    'carnide': dict(accent='#ff4a2b', tag='a um golo dos apurados', head=('1', 'ponto conquistado, no empate 1×1 com o Nova Elite FC'),
                    facts=['Perdeu por 0×1 com as duas equipas que passaram do Grupo D',
                           'Empatou 1×1 com o Nova Elite FC na última jornada',
                           'Sofreu só 3 golos em 3 jogos'],
                    hook='Os dois apurados do Grupo D só o venceram por 1×0. 🔥',
                    story='Somou 1 ponto no Grupo D e perdeu pela margem mínima com o Lusonix Esports e o Lusonix NG.',
                    verse=('O meu socorro vem do Senhor.', 'Salmos 121:2')),
    'bcboys': dict(accent='#3aa7ff', tag='sempre a um golo', head=('3', 'jogos e nenhuma derrota por mais de um golo'),
                   facts=['Os três jogos terminaram 0×1',
                          'Defrontou os dois apurados do Grupo A, Vitoria eSports e Crazy Dogss',
                          'Sofreu só 3 golos em 3 jogos'],
                   hook='Três jogos, três decisões por um golo. O BC Boys Esports nunca deixou o jogo fugir. 💙',
                   story='No Grupo A, com o Vitoria eSports a 100%, perdeu os três jogos pela margem mínima.',
                   verse=('Não nos cansemos de fazer o bem, porque a seu tempo ceifaremos.', 'Gálatas 6:9')),
    'dinastia': dict(accent='#ff7a1a', tag='três batalhas, um golo cada', head=('3', 'jogos decididos por um único golo'),
                     facts=['Os três jogos terminaram 0×1: Os Nego Joga, Tarolas Esports e Valedouro SC',
                            'Defrontou o Tarolas Esports, dono da melhor média defensiva do torneio',
                            'Sofreu só 3 golos na fase de grupos'],
                     hook='Três jogos, três batalhas decididas por um golo. 🧡',
                     story='Num Grupo B exigente, com o futuro 4.º classificado do torneio, perdeu os três jogos pela margem mínima.',
                     verse=('Os que esperam no Senhor renovarão as suas forças.', 'Isaías 40:31')),
}
ORDER = ['lusesp', 'tarolas', 'vitoria', 'valedouro', 'crazy', 'lusng', 'canelas', 'nova', 'tropa', 'nego', 'viseu', 'carnide', 'bcboys', 'dinastia']
CONFETTI_TEAMS = {'lusesp'}


INFO['chaves'] = dict(accent='#2f6bff', tag='invicto do início ao fim', head=('18', 'golos, o melhor ataque do torneio'),
                      facts=['6 jogos sem perder: 5 vitórias e 1 empate', 'Marcou em todos os jogos do torneio', '3 jogos sem sofrer golos'],
                      hook='O campeão.', story='', verse=('Tudo posso naquele que me fortalece.', 'Filipenses 4:13'))
INFO['lamego'] = dict(accent='#22c55e', tag='a estreia que chegou à final', head=('14', 'golos, o 2.º melhor ataque do torneio'),
                      facts=['Só perdeu um jogo: a final, por 4×5', 'Eliminou o Vitoria eSports e o Lusonix Esports, ambos por 2×0', '3 jogos sem sofrer golos'],
                      hook='O vice-campeão.', story='', verse=('Sê forte e corajoso.', 'Josué 1:9'))
CONFETTI_TEAMS.add('chaves')

# ------------------------------------------------------------------ capa (vídeo)
def team_cover(k, seed=1):
    name = T[k][0]; s = stats(k); I = INFO[k]; acc = I['accent']
    rng = random.Random(seed)
    fs = fit(name.upper(), 'BigShoulders-Bold.ttf', 956, 150, 80)
    tfs = fit(I['tag'], 'InstrumentSerif-Italic.ttf', 950, 70, 44)
    ty = 200; tagy = ty + int(fs * 0.92) + 4
    cy, bw_, bh_ = 700, 560, 440
    lf = f'file://{R}/lg/{T[k][1]}_c.png'
    strip = ''.join(f'<div style="flex:1"><div style="font:700 80px/1 BS;color:#ffe08a">{v}</div>'
                    f'<div style="font:700 19px BS;letter-spacing:.24em;text-transform:uppercase;color:rgba(255,255,255,.85);margin-top:4px">{l}</div></div>'
                    for v, l in ((s['J'], 'Jogos'), (s['V'], 'Vitórias'), (s['GF'], 'Golos'), (s['GA'], 'Sofridos')))
    inner = (f'<div class="abs" style="left:62px;top:150px"><div class="eb"><span>Dossiê das equipas · Grupo {s["g"]}</span><i></i></div></div>'
             f'<div class="abs t" style="left:62px;top:{ty}px;font-size:{fs}px;line-height:.92;white-space:nowrap;filter:drop-shadow(0 4px 20px rgba(0,0,0,.55))">'
             f'<span class="shine">{name}</span></div>'
             f'<div class="abs a" style="left:66px;top:{tagy}px;font-size:{tfs}px;white-space:nowrap">{I["tag"]}</div>'
             f'<img class="abs" src="file://{R}/lg/trofeu.png" style="left:{540 - 290}px;top:{cy - 290}px;width:580px;height:580px;opacity:.09">'
             f'<div class="abs rays" style="left:{540 - 380}px;top:{cy - 380}px;width:760px;height:760px;--rc:{rgba(acc, .30)}"></div>'
             f'<div class="abs floaty" style="left:{540 - bw_ // 2}px;top:{cy - bh_ // 2}px;width:{bw_}px;height:{bh_}px;display:flex;align-items:center;justify-content:center">'
             f'<img src="{lf}" style="max-width:{bw_}px;max-height:{bh_ - 20}px;object-fit:contain;'
             f'filter:drop-shadow(0 0 36px {rgba(acc, .55)}) drop-shadow(0 18px 30px rgba(0,0,0,.6))"></div>'
             + twinkles(rng, [(250, 520), (830, 545), (232, 870), (848, 885), (540, 470)]) +
             f'<div class="abs" style="left:0;right:0;top:985px;text-align:center"><span class="pill pulse" style="font-size:30px;padding:12px 36px">{stage(k)}</span></div>'
             f'<div class="abs" style="left:62px;right:62px;top:1078px;display:flex;justify-content:space-between;text-align:center">{strip}</div>')
    back = beams(rng) + flashes(rng) + (confetti(rng) if k in CONFETTI_TEAMS else sparks(rng, acc))
    return wrap(1, 3, inner, bg='A', anim=True, back=back,
                ovl=f'linear-gradient(180deg,rgba(26,8,64,.35) 0%,{rgba(acc, .10)} 40%,rgba(30,8,72,.72) 58%,rgba(14,4,36,.94) 100%)')


def zebras_cover(seed=7):
    rng = random.Random(seed)
    keys = ['vitoria', 'lamego', 'lusesp', 'valedouro', 'chaves', 'lusng', 'tarolas', 'crazy']
    cells = ''.join(f'<div style="width:222px;height:150px;display:flex;align-items:center;justify-content:center">'
                    f'<span class="lgw" style="animation-delay:{i * 0.5}s">{logo(k, 120, "", 150)}</span></div>' for i, k in enumerate(keys))
    inner = (f'<div class="abs" style="left:62px;top:150px"><div class="eb"><span>Série dossiê · parte 2</span><i></i></div></div>'
             f'<div class="abs t" style="left:62px;top:206px;font-size:200px;line-height:.85;filter:drop-shadow(0 4px 22px rgba(0,0,0,.55))">'
             f'<span class="shine">Mata-<br>mata</span></div>'
             f'<div class="abs a" style="left:66px;top:540px;font-size:74px">zebras, goleada e coroação</div>'
             f'<div class="abs" style="left:62px;right:62px;top:680px;display:flex;flex-wrap:wrap;gap:16px 8px;justify-content:center">{cells}</div>'
             + trophy_block(540, 1140, 260)
             + twinkles(rng, [(395, 1060), (690, 1078), (378, 1195), (706, 1210), (540, 978)]))
    back = beams(rng) + flashes(rng) + confetti(rng)
    return wrap(1, 3, inner, bg='A', anim=True, back=back,
                ovl='linear-gradient(180deg,rgba(26,8,64,.3) 0%,rgba(30,8,72,.7) 50%,rgba(14,4,36,.93) 100%)')


# ------------------------------------------------------------------ slides estáticos
def slide_caminho(k):
    js = journey(k); s = stats(k); n = len(js)
    rh = {3: 176, 4: 158, 5: 146, 6: 138}[n]; gap = 12; y0 = 322
    rows = ''
    for i, j in enumerate(js):
        y = y0 + i * (rh + gap)
        r = 'V' if j['gf'] > j['ga'] else ('E' if j['gf'] == j['ga'] else 'D')
        rc = {'V': '#34d399', 'E': '#cbd5e1', 'D': '#ff3b5c'}[r]
        note = f'<div style="font:400 19px/1.2 IS;color:rgba(255,255,255,.85);margin-top:6px">{j["note"]}</div>' if j['note'] else ''
        rows += (f'<div class="abs card" style="left:62px;right:62px;top:{y}px;height:{rh}px;padding:14px 26px;display:flex;align-items:center;gap:20px">'
                 f'<div style="width:168px;flex:none"><div style="font:700 19px/1.15 BS;letter-spacing:.12em;color:#ffe08a;text-transform:uppercase">{j["ph"]}</div>'
                 f'<div style="font:700 18px BS;letter-spacing:.14em;color:rgba(255,255,255,.6);margin-top:5px">{j["dt"]}</div></div>'
                 f'<div style="width:92px;flex:none;display:flex;justify-content:center">{logo(j["opp"], 76, "", 92)}</div>'
                 f'<div style="flex:1;min-width:0"><div style="font:700 13px BS;letter-spacing:.22em;color:rgba(255,255,255,.55)">ADVERSÁRIO</div>'
                 f'<div style="font:700 34px/1.02 BS;text-transform:uppercase;letter-spacing:.02em;white-space:nowrap">{T[j["opp"]][0]}</div>{note}</div>'
                 f'<div style="font:700 64px BS;color:{"#ffe08a" if r == "V" else "#fff"};white-space:nowrap;flex:none">{j["gf"]}'
                 f'<span style="font-size:38px;color:rgba(255,255,255,.55);padding:0 8px">×</span>{j["ga"]}</div>'
                 f'<div style="width:46px;height:46px;border-radius:50%;background:{rc};color:#12062b;font:700 28px/46px BS;text-align:center;flex:none">{r}</div></div>')
    yb = y0 + n * (rh + gap)
    extra = ''
    if n <= 4:
        extra += (f'<div class="abs card" style="left:62px;right:62px;top:{yb + 6}px;height:118px;padding:0 30px;display:flex;align-items:center;gap:30px;border-color:#f2c14e">'
                  f'<div style="font:700 22px/1.2 BS;letter-spacing:.2em;color:#ffe08a;width:240px">FASE DE GRUPOS</div>'
                  f'<div style="font:700 40px/1.05 BS;text-transform:uppercase">{s["pos"]}.º do Grupo {s["g"]} · {s["pts"]} ponto{"" if s["pts"] == 1 else "s"}</div></div>')
        if n == 3:
            extra += (f'<div class="abs" style="left:62px;right:62px;top:{yb + 140}px;height:118px;border-radius:22px;padding:0 30px;display:flex;align-items:center;gap:24px;'
                      f'background:linear-gradient(90deg,rgba(255,59,92,.88),rgba(124,58,237,.88));box-shadow:0 14px 40px rgba(0,0,0,.45)">'
                      f'<div style="font:700 40px/1.05 BS;text-transform:uppercase;flex:1">A próxima edição está a chegar</div>'
                      f'<div style="font:400 22px/1.25 IS;width:330px">Inscrições em breve em <b>globalproesports.com</b></div></div>')
    if any('*' in j['note'] for j in js):
        extra += ('<div class="abs" style="left:62px;right:62px;top:1238px;font:400 16px IS;color:rgba(255,255,255,.7)">'
                  '*Estatísticas individuais só dos jogos com relatório EA registado no site.</div>')
    inner = head('01', f'O caminho · {T[k][0]}') + '<div class="abs t" style="left:62px;top:198px;font-size:96px">Jogo a jogo</div>' + rows + extra
    return wrap(2, 3, inner, bg='A', posy='30%')


def slide_numeros(k):
    s = stats(k); I = INFO[k]; big, lab = I['head']
    bw = fw(big, 'BigShoulders-Bold.ttf', 190)
    tiles = [('Jogos', s['J']), ('Vitórias', s['V']), ('Empates', s['E']), ('Derrotas', s['D']),
             ('Golos marcados', s['GF']), ('Golos sofridos', s['GA']), ('Jogos sem sofrer', s['CS']), ('Pontos no grupo', s['pts'])]
    tl = ''
    for i, (l, v) in enumerate(tiles):
        x = 62 + (i % 4) * (225 + 18); y = 476 + (i // 4) * (150 + 16)
        tl += (f'<div class="abs" style="left:{x}px;top:{y}px;width:225px;height:150px;border-radius:20px;background:rgba(255,255,255,.78);'
               f'border:2px solid rgba(124,58,237,.3);text-align:center;padding-top:16px">'
               f'<div style="font:700 74px/1 BS;color:#7c3aed">{v}</div>'
               f'<div style="font:700 17px BS;letter-spacing:.18em;text-transform:uppercase;color:#4c1d95;margin-top:8px">{l}</div></div>')
    fc = ''
    for i, f in enumerate(I['facts']):
        y = 820 + i * 130
        fc += (f'<div class="abs" style="left:62px;right:62px;top:{y}px;height:116px;border-radius:22px;background:rgba(255,255,255,.82);'
               f'border:2px solid rgba(124,58,237,.3);display:flex;align-items:center;gap:22px;padding:0 28px">'
               f'<div style="width:54px;height:54px;border-radius:50%;background:linear-gradient(135deg,#ff3b5c,#7c3aed);color:#fff;'
               f'font:700 30px/54px BS;text-align:center;flex:none">{i + 1}</div>'
               f'<div style="font:700 27px/1.2 IS;color:#2b0d52">{f}</div></div>')
    note = ('<div class="abs" style="left:62px;right:62px;top:1206px;font:400 16px IS;color:#4c1d95">'
            '*Estatísticas individuais só dos jogos com relatório EA registado no site. Dados: globalproesports.com</div>') if any('*' in f for f in I['facts']) else \
           ('<div class="abs" style="left:62px;right:62px;top:1222px;font:400 16px IS;color:#4c1d95">Dados: globalproesports.com</div>')
    inner = (head('02', f'{T[k][0]} em números', light=True)
             + f'<div class="abs" style="left:62px;top:200px;font:700 180px/.9 BS;color:#7c3aed">{big}</div>'
             + f'<div class="abs" style="left:62px;right:62px;top:372px;font:700 36px/1.1 BS;text-transform:uppercase;color:#2b0d52">{lab}</div>'
             + tl + fc + note)
    return wrap(3, 3, inner, light=True)


# ------------------------------------------------------------------ render
def _browser(p):
    return p.chromium.launch(executable_path='/usr/bin/google-chrome',
                             args=['--allow-file-access-from-files', '--no-sandbox', '--disable-gpu', '--hide-scrollbars'])


def _load(pg, html, name):
    hp = f'{HT}/{name}.html'
    open(hp, 'w').write(html)
    pg.goto('file://' + hp)
    pg.evaluate("async()=>{await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode().catch(()=>0)));}")


def render_static(jobs):
    """jobs: list of (html, out_jpg)"""
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = _browser(p); pg = b.new_page(viewport={'width': 1080, 'height': 1350}, device_scale_factor=1)
        for html, out in jobs:
            _load(pg, html, os.path.basename(out)[:-4])
            pg.evaluate("()=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=0})")
            pg.screenshot(path=out, type='jpeg', quality=93)
        b.close()


def stills(html, name, times):
    from playwright.sync_api import sync_playwright
    outs = []
    with sync_playwright() as p:
        b = _browser(p); pg = b.new_page(viewport={'width': 1080, 'height': 1350}, device_scale_factor=1)
        _load(pg, html, name)
        pg.evaluate("()=>document.getAnimations().forEach(a=>a.pause())")
        for t in times:
            pg.evaluate("t=>document.getAnimations().forEach(a=>a.currentTime=t)", t * 1000)
            o = f'{OUT}/_{name}_{t:.1f}.jpg'; pg.screenshot(path=o, type='jpeg', quality=90); outs.append(o)
        b.close()
    return outs


def render_video(html, out, dur=8, fps=30):
    from playwright.sync_api import sync_playwright
    tmp = out[:-4] + '.part.mp4'
    with sync_playwright() as p:
        b = _browser(p); pg = b.new_page(viewport={'width': 1080, 'height': 1350}, device_scale_factor=1)
        _load(pg, html, os.path.basename(out)[:-4])
        pg.evaluate("()=>document.getAnimations().forEach(a=>a.pause())")
        ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(fps), '-c:v', 'mjpeg', '-i', '-',
                               '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-shortest', '-map', '0:v', '-map', '1:a',
                               '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-maxrate', '3000k', '-bufsize', '6000k',
                               '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '64k', '-movflags', '+faststart', tmp], stdin=subprocess.PIPE)
        for i in range(int(dur * fps)):
            pg.evaluate("t=>document.getAnimations().forEach(a=>a.currentTime=t)", i * 1000 / fps)
            ff.stdin.write(pg.screenshot(type='jpeg', quality=92))
        ff.stdin.close(); rc = ff.wait(); b.close()
    if rc == 0:
        os.replace(tmp, out)
    return rc


def caption(k):
    I = INFO[k]; name = T[k][0]; st = stage(k)
    fim = {'Quartos de final': 'Chegou aos quartos de final do Torneio Global Portugal.',
           '4.º lugar': 'Terminou o Torneio Global Portugal em 4.º lugar.',
           '3.º lugar · Bronze': 'Bronze no Torneio Global Portugal. 🥉'}.get(st, f'Terminou o Grupo {stats(k)["g"]} em {stats(k)["pos"]}.º lugar.')
    star = '\n\n*Estatísticas individuais só dos jogos com relatório EA registado no site.' if any('*' in f for f in I['facts']) else ''
    return (f'📂 DOSSIÊ DAS EQUIPAS | {name}\n\n{I["hook"]}\n\n{I["story"]} {fim}\n\n'
            f'Arrasta 👉 e vê o caminho jogo a jogo e os números da equipa.\n\n'
            f'Jogas no {name} ou conheces quem jogue? Marca-o nos comentários! 👇{star}\n\n'
            f'"{I["verse"][0]}" ({I["verse"][1]})\n\n🔗 globalproesports.com\n\n'
            f'#TorneioGlobalPortugal #GlobalProEsports #EAFC #ProClubs #FC27 #eSportsPortugal')
