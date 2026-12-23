#!/usr/bin/env python3
# Dossiê do Campeonato · Torneio Global Portugal · gerador (1080x1350)
import os, sys, subprocess
from concurrent.futures import ThreadPoolExecutor

R = '/home/claude/dos'
FD = '/mnt/skills/examples/canvas-design/canvas-fonts/'
os.makedirs(f'{R}/html', exist_ok=True)
os.makedirs(f'{R}/out', exist_ok=True)
N = 10

GOLD, GOLD2, RED, MAG, VIO, CREAM = '#f2c14e', '#ffe08a', '#ff3b5c', '#d946ef', '#7c3aed', '#fff4e0'

# ---------------------------------------------------------------- dados reais (site)
T = {  # chave: (nome, logo)
 'vitoria': ('Vitoria eSports', 'vitoria'), 'crazy': ('Crazy Dogss', 'crazy'),
 'tropa': ('Tropa do 45', 'tropa'), 'bcboys': ('BC Boys Esports', 'bcboys'),
 'tarolas': ('Tarolas Esports', 'tarolas'), 'valedouro': ('Valedouro SC', 'valedouro'),
 'nego': ('Os Nego Joga', 'nego'), 'dinastia': ('Dinastia Esp', 'dinastia'),
 'chaves': ('GD Chaves NL', 'chaves'), 'lamego': ('Lamego eSports', 'lamego'),
 'canelas': ('Canelas 2010', 'canelas'), 'viseu': ('Viseu eSports', 'viseu'),
 'lusesp': ('Lusonix Esports', 'lusesp'), 'lusng': ('Lusonix NG', 'lusng'),
 'nova': ('Nova Elite FC', 'nova'), 'carnide': ('Carnide eSports', 'carnide'),
}
GROUPS = {
 'A': ['vitoria', 'crazy', 'tropa', 'bcboys'], 'B': ['tarolas', 'valedouro', 'nego', 'dinastia'],
 'C': ['chaves', 'lamego', 'canelas', 'viseu'], 'D': ['lusesp', 'lusng', 'nova', 'carnide'],
}
M = {  # (rodada, casa, fora, gc, gf)
 'A': [(1, 'tropa', 'crazy', 0, 1), (1, 'vitoria', 'bcboys', 1, 0), (2, 'bcboys', 'tropa', 0, 1),
       (2, 'vitoria', 'crazy', 3, 1), (3, 'tropa', 'vitoria', 0, 1), (3, 'bcboys', 'crazy', 0, 1)],
 'B': [(1, 'valedouro', 'tarolas', 1, 3), (1, 'dinastia', 'nego', 0, 1), (2, 'nego', 'valedouro', 1, 3),
       (2, 'dinastia', 'tarolas', 0, 1), (3, 'nego', 'tarolas', 0, 1), (3, 'valedouro', 'dinastia', 1, 0)],
 'C': [(1, 'viseu', 'canelas', 0, 1), (1, 'chaves', 'lamego', 1, 1), (2, 'canelas', 'chaves', 0, 4),
       (2, 'viseu', 'lamego', 2, 5), (3, 'chaves', 'viseu', 1, 0), (3, 'canelas', 'lamego', 0, 0)],
 'D': [(1, 'nova', 'lusng', 2, 1), (1, 'carnide', 'lusesp', 0, 1), (2, 'lusesp', 'nova', 3, 1),
       (2, 'carnide', 'lusng', 0, 1), (3, 'lusesp', 'lusng', 0, 1), (3, 'nova', 'carnide', 1, 1)],
}


def table(g):
    row = {t: dict(t=t, j=0, v=0, e=0, d=0, gm=0, gs=0, p=0) for t in GROUPS[g]}
    for _, h, a, gh, ga in M[g]:
        for t, gf, gs in ((h, gh, ga), (a, ga, gh)):
            r = row[t]; r['j'] += 1; r['gm'] += gf; r['gs'] += gs
            if gf > gs: r['v'] += 1; r['p'] += 3
            elif gf == gs: r['e'] += 1; r['p'] += 1
            else: r['d'] += 1
    return sorted(row.values(), key=lambda r: (-r['p'], -(r['gm'] - r['gs']), -r['gm']))

# ---------------------------------------------------------------- CSS base
CSS = """
@font-face{font-family:'BS';src:url('file://%FD%BigShoulders-Bold.ttf');font-weight:700}
@font-face{font-family:'BS';src:url('file://%FD%BigShoulders-Regular.ttf');font-weight:400}
@font-face{font-family:'IS';src:url('file://%FD%InstrumentSans-Regular.ttf');font-weight:400}
@font-face{font-family:'IS';src:url('file://%FD%InstrumentSans-Bold.ttf');font-weight:700}
@font-face{font-family:'SE';src:url('file://%FD%InstrumentSerif-Italic.ttf');font-style:italic}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;overflow:hidden;background:#12062b}
.s{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:'IS',sans-serif;color:#fff}
.bg{position:absolute;inset:0;background-size:cover;background-position:center}
.ov{position:absolute;inset:0}
.abs{position:absolute}
.frame{position:absolute;inset:22px;border:2px solid rgba(242,193,78,.7);border-radius:8px}
.cn{position:absolute;width:30px;height:30px;border-color:#f2c14e;border-style:solid;border-width:0}
.hdr{position:absolute;left:62px;right:62px;top:48px;height:60px;display:flex;align-items:center;justify-content:space-between}
.hdr img.g{height:56px}
.hdr .tg{display:flex;align-items:center;gap:12px;font:700 20px 'BS';letter-spacing:.18em;color:#ffe08a;text-transform:uppercase}
.hdr .tg img{height:52px}
.ftr{position:absolute;left:62px;right:62px;bottom:46px;display:flex;justify-content:space-between;align-items:center;font:700 19px 'BS';letter-spacing:.2em;text-transform:uppercase;color:rgba(255,255,255,.82)}
.ftr b{color:#ffe08a}
.eb{display:flex;align-items:center;gap:16px;font:700 24px 'BS';letter-spacing:.26em;text-transform:uppercase;color:#ffe08a}
.eb i{display:block;height:2px;width:120px;background:rgba(255,224,138,.7)}
.idx{font:700 190px/0.8 'BS';color:transparent;-webkit-text-stroke:3px rgba(255,255,255,.55)}
.t{font:700 112px/0.9 'BS';text-transform:uppercase;letter-spacing:.005em;text-shadow:0 4px 24px rgba(0,0,0,.55)}
.a{font:italic 400 78px/1 'SE';color:#ffe08a;text-shadow:0 3px 18px rgba(0,0,0,.6)}
.card{background:linear-gradient(160deg,rgba(60,22,120,.82),rgba(26,8,64,.9));border:2px solid rgba(242,193,78,.55);border-radius:22px;box-shadow:0 14px 40px rgba(0,0,0,.45)}
.lg{object-fit:contain}
.pill{display:inline-block;font:700 22px 'BS';letter-spacing:.2em;text-transform:uppercase;padding:8px 20px;border-radius:40px;background:linear-gradient(90deg,#f2c14e,#ffe08a);color:#2b0d52}
.w{color:#ffe08a}
"""


from PIL import Image as _I
_ASP = {}
def logo(k, h, extra='', mw=None):
    f = f'{R}/lg/{T[k][1]}_c.png'
    if f not in _ASP:
        w0, h0 = _I.open(f).size; _ASP[f] = w0 / h0
    w = int(min(h * _ASP[f], mw or h * 1.9))
    hh = int(w / _ASP[f])
    h = min(h, hh) if mw else h
    return f'<img class="lg" src="file://{f}" style="height:{h}px;width:{w}px;{extra}">'


def wrap(n, inner, bg='A', theme='dark', ovl=None, flip=False, zoom=1.0, posy='50%'):
    light = theme == 'light'
    if light:
        base = (f'<div class="bg" style="background:radial-gradient(900px 700px at 95% 5%,rgba(217,70,239,.30),transparent 60%),'
                f'radial-gradient(800px 700px at 0% 100%,rgba(255,59,92,.25),transparent 60%),linear-gradient(180deg,#fff7e8,#ffeacb)"></div>')
        col = '#2b0d52'
    else:
        ov = ovl or 'linear-gradient(180deg,rgba(26,8,64,.45) 0%,rgba(30,8,72,.78) 45%,rgba(14,4,36,.95) 100%)'
        tr = f'transform:{"scaleX(-1) " if flip else ""}scale({zoom});' if (flip or zoom != 1.0) else ''
        base = (f'<div class="bg" style="background-image:url(file://{R}/bg/{bg}.jpg);background-position:50% {posy};{tr}"></div>'
                f'<div class="ov" style="background:{ov}"></div>'
                f'<div class="ov" style="background:radial-gradient(700px 500px at 100% 0%,rgba(217,70,239,.28),transparent 65%),radial-gradient(700px 500px at 0% 100%,rgba(255,59,92,.22),transparent 65%)"></div>')
        col = '#fff'
    fr = 'border-color:rgba(124,58,237,.55)' if light else ''
    cn = ''
    for pos, bw in (('top:40px;left:40px', 'border-width:3px 0 0 3px'), ('top:40px;right:40px', 'border-width:3px 3px 0 0'),
                    ('bottom:40px;left:40px', 'border-width:0 0 3px 3px'), ('bottom:40px;right:40px', 'border-width:0 3px 3px 0')):
        cn += f'<div class="cn" style="{pos};{bw};{"border-color:#7c3aed" if light else ""}"></div>'
    hdr_col = '#7c3aed' if light else '#ffe08a'
    gp = f'<img class="g" src="file://{R}/lg/globalpro_{"d" if light else "w"}.png">'
    hdr = (f'<div class="hdr">{gp}<div class="tg" style="color:{hdr_col}"><span>Torneio Global<br>Portugal</span>'
           f'<img src="file://{R}/lg/trofeu.png"></div></div>')
    dn = n if n == 1 else n - 1
    ftr = (f'<div class="ftr" style="color:{"#4c1d95" if light else "rgba(255,255,255,.85)"}"><span>@globalproportugal</span>'
           f'<span>globalproesports.com</span><span><b style="color:{"#7c3aed" if light else "#ffe08a"}">'
           f'{"Arrasta →" if dn < N else "Fim"}</b> {dn:02d}/{N}</span></div>')
    return (f'<!doctype html><meta charset="utf-8"><style>{CSS.replace("%FD%", FD)}</style>'
            f'<div class="s" style="color:{col}">{base}<div class="frame" style="{fr}"></div>{cn}{hdr}{inner}{ftr}</div>')


def head(idx, eyebrow, light=False):
    c = '#7c3aed' if light else '#ffe08a'
    st = '-webkit-text-stroke:3px rgba(124,58,237,.45)' if light else ''
    return (f'<div class="abs" style="left:62px;top:150px"><div class="eb" style="color:{c}"><span>{eyebrow}</span>'
            f'<i style="background:{c}"></i></div></div>'
            f'<div class="abs idx" style="right:64px;top:128px;{st}">{int(idx)-1:02d}</div>')


# ================================================================ SLIDES
def s1():
    inner = f'''
    <div class="abs" style="left:62px;top:136px"><div class="eb"><span>Torneio Global Portugal · EA FC 27</span><i></i></div></div>
    <div class="abs t" style="left:62px;top:214px;font-size:186px;line-height:.9">Dossiê</div>
    <div class="abs t" style="left:62px;top:386px;font-size:96px;line-height:.9">do campeonato</div>
    <div class="abs a" style="left:66px;top:474px;font-size:70px">da largada à taça</div>
    <img class="abs" src="file://{R}/lg/trofeu.png" style="left:300px;top:548px;width:480px;height:480px;filter:drop-shadow(0 0 60px rgba(242,193,78,.55)) drop-shadow(0 20px 30px rgba(0,0,0,.6))">
    <div class="abs card" style="left:150px;right:150px;top:1050px;height:92px;display:flex;align-items:center;justify-content:center;gap:20px;border-radius:50px;border-color:#f2c14e">
      {logo('chaves',64)}<div style="font:700 44px 'BS';letter-spacing:.06em;text-transform:uppercase"><span class="w">Campeão</span> · GD Chaves NL</div>
    </div>
    <div class="abs" style="left:62px;right:62px;top:1166px;display:flex;justify-content:space-between;text-align:center">
      {''.join(f'<div style="flex:1"><div style="font:700 64px/1 BS;color:#ffe08a">{a}</div><div style="font:700 19px BS;letter-spacing:.24em;text-transform:uppercase;color:rgba(255,255,255,.85)">{b}</div></div>' for a, b in (('16', 'Equipas'), ('32', 'Jogos'), ('72', 'Golos'), ('1', 'Taça')))}
    </div>'''
    return wrap(1, inner, bg='A', ovl='linear-gradient(180deg,rgba(26,8,64,.25) 0%,rgba(30,8,72,.55) 45%,rgba(14,4,36,.9) 100%)')


def s2():
    cards = ''
    for i, g in enumerate('ABCD'):
        x = 62 + (i % 2) * 489; y = 600 + (i // 2) * 326
        lg = ''.join(f'<div style="width:96px;text-align:center">{logo(k, 86, 'margin:0 auto', 92)}<div style="font:700 16px/1.05 BS;letter-spacing:.06em;text-transform:uppercase;margin-top:6px;color:rgba(255,255,255,.92)">{T[k][0]}</div></div>' for k in GROUPS[g])
        cards += (f'<div class="abs card" style="left:{x}px;top:{y}px;width:467px;height:304px;padding:20px 22px">'
                  f'<div style="font:700 34px BS;letter-spacing:.16em;color:#ffe08a;margin-bottom:16px">GRUPO {g}</div>'
                  f'<div style="display:flex;justify-content:space-between;gap:6px">{lg}</div></div>')
    inner = head('01', 'A largada · 22 de novembro') + f'''
    <div class="abs t" style="left:62px;top:262px;font-size:128px">16 equipas<br>4 grupos</div>
    <div class="abs a" style="left:66px;top:502px;font-size:72px">um só troféu</div>{cards}'''
    return wrap(2, inner, bg='A', flip=True, zoom=1.05)


def grp_block(g, y):
    rows = table(g)
    th = ''.join(f'<div style="width:{w}px;text-align:center">{t}</div>' for t, w in (('J', 44), ('V', 44), ('E', 44), ('D', 44), ('GOLOS', 92), ('PTS', 70)))
    body = ''
    for i, r in enumerate(rows):
        q = i < 2
        bgc = 'linear-gradient(90deg,rgba(242,193,78,.22),rgba(242,193,78,.04))' if q else 'transparent'
        cells = ''.join(f'<div style="width:{w}px;text-align:center;font:700 28px BS;color:{c}">{v}</div>' for v, w, c in
                        ((r['j'], 44, '#fff'), (r['v'], 44, '#fff'), (r['e'], 44, '#fff'), (r['d'], 44, '#fff'),
                         (f"{r['gm']}-{r['gs']}", 92, '#fff'), (r['p'], 70, '#ffe08a')))
        body += (f'<div style="display:flex;align-items:center;height:52px;background:{bgc};border-top:1px solid rgba(255,255,255,.12)">'
                 f'<div style="width:40px;text-align:center;font:700 30px BS;color:{"#ffe08a" if q else "#cbb8f0"}">{i + 1}</div>'
                 f'{logo(r["t"], 40, "margin-right:12px")}<div style="flex:1;font:700 31px BS;text-transform:uppercase;letter-spacing:.03em">{T[r["t"]][0]}</div>{cells}</div>')
    res = ''
    for rd, h, a, gh, ga in M[g]:
        res += (f'<div style="display:flex;align-items:center;gap:8px;font:400 19px IS;color:rgba(255,255,255,.9);white-space:nowrap">'
                f'<span style="font:700 17px BS;letter-spacing:.14em;color:#ffe08a;width:26px">R{rd}</span>{T[h][0]} <b style="font:700 22px BS;color:#fff;padding:0 6px">{gh}×{ga}</b> {T[a][0]}</div>')
    return (f'<div class="abs card" style="left:62px;right:62px;top:{y}px;height:438px;padding:14px 24px">'
            f'<div style="display:flex;justify-content:space-between;align-items:center"><div style="font:700 36px BS;letter-spacing:.18em;color:#ffe08a">GRUPO {g}</div>'
            f'<div style="display:flex;font:700 17px BS;letter-spacing:.14em;color:#cbb8f0;margin-right:0"><div style="width:44px;text-align:center">J</div><div style="width:44px;text-align:center">V</div><div style="width:44px;text-align:center">E</div><div style="width:44px;text-align:center">D</div><div style="width:92px;text-align:center">GOLOS</div><div style="width:70px;text-align:center">PTS</div></div></div>'
            f'<div style="margin-top:6px">{body}</div>'
            f'<div style="margin-top:12px;display:grid;grid-template-columns:1fr 1fr;gap:6px 14px;border-top:1px solid rgba(255,255,255,.18);padding-top:10px">{res}</div></div>')


def s3():
    inner = head('02', 'Fase de grupos · Grupos A e B') + f'''
    <div class="abs t" style="left:62px;top:262px;font-size:92px;line-height:.9;white-space:nowrap">Os primeiros capítulos</div>''' + grp_block('A', 372) + grp_block('B', 826)
    # compactar: bloco altura 480 -> dois blocos = 960; cabe de 374 a 1334? ajustado abaixo no render
    return wrap(3, inner, bg='A', posy='30%')


def s4():
    inner = head('03', 'Fase de grupos · Grupos C e D') + f'''
    <div class="abs t" style="left:62px;top:262px;font-size:92px;line-height:.9;white-space:nowrap">Os grupos fecham</div>''' + grp_block('C', 372) + grp_block('D', 826)
    return wrap(4, inner, bg='A', flip=True, posy='30%')


def s5():
    def stat(v, l, x):
        return (f'<div class="abs" style="left:{x}px;top:268px;width:300px;text-align:center"><div style="font:700 150px/.9 BS;color:#7c3aed">{v}</div>'
                f'<div style="font:700 24px BS;letter-spacing:.24em;text-transform:uppercase;color:#4c1d95;margin-top:8px">{l}</div></div>')

    def line(ic, lab, body, y, logos=()):
        lg = ''.join(logo(k, 54) for k in logos)
        return (f'<div class="abs" style="left:62px;right:62px;top:{y}px;height:128px;display:flex;align-items:center;gap:22px;background:rgba(255,255,255,.72);border:2px solid rgba(124,58,237,.35);border-radius:22px;padding:0 26px">'
                f'<div style="font:700 56px BS;color:#ff3b5c;width:56px;text-align:center">{ic}</div><div style="flex:1"><div style="font:700 21px BS;letter-spacing:.22em;color:#7c3aed;text-transform:uppercase">{lab}</div>'
                f'<div style="font:700 31px/1.08 BS;color:#2b0d52;text-transform:uppercase;letter-spacing:.02em;margin-top:4px">{body}</div></div>'
                f'<div style="display:flex;gap:10px;align-items:center">{lg}</div></div>')

    inner = head('04', 'Fase de grupos em números', light=True) + stat('24', 'jogos', 40) + stat('48', 'golos', 390) + stat('2,0', 'golos por jogo', 740) + \
        line('⚡', 'Maior goleada', 'Canelas 2010 0×4 GD Chaves NL', 540, ('canelas', 'chaves')) + \
        line('★', 'Mais golos num jogo', 'Viseu 2×5 Lamego · 7 golos', 682, ('viseu', 'lamego')) + \
        line('◆', 'A zebra dos grupos', 'Valedouro 3×1 Os Nego Joga · o 4.º derrubou o 2.º', 824, ('valedouro', 'nego')) + \
        line('✓', 'Passaram os grupos sem perder', 'Vitoria · Tarolas · GD Chaves NL · Lamego', 966, ()) + \
        line('▲', 'Viradas na tabela', 'Crazy Dogss, Valedouro, Lamego e Lusonix NG fecharam em 2.º', 1108, ())
    return wrap(5, inner, theme='light')


def mcard(y, a, b, ga, gb, win, w=300, h=122, x=0):
    def row(k, g, won):
        c = '#fff' if won else 'rgba(255,255,255,.55)'
        return (f'<div style="display:flex;align-items:center;gap:10px;height:{h // 2 - 4}px;color:{c}">{logo(k, 38, "" if won else "opacity:.6")}'
                f'<div style="flex:1;font:700 23px BS;text-transform:uppercase;letter-spacing:.03em;white-space:nowrap">{T[k][0]}</div>'
                f'<div style="font:700 38px BS;color:{"#ffe08a" if won else "rgba(255,255,255,.55)"}">{g}</div></div>')
    bd = 'rgba(242,193,78,.85)' if win else 'rgba(255,255,255,.25)'
    return (f'<div class="abs card" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;padding:6px 14px;border-color:{bd};border-radius:16px">'
            f'{row(a, ga, ga > gb)}{row(b, gb, gb > ga)}</div>')


def s6():
    qx, sx, fx = 40, 392, 744
    qy = [318, 454, 590, 726]
    h = 118
    cards = ''
    qf = [('vitoria', 'lamego', 0, 2), ('lusesp', 'valedouro', 1, 0), ('chaves', 'lusng', 6, 1), ('tarolas', 'crazy', 1, 0)]
    for y, (a, b, ga, gb) in zip(qy, qf):
        cards += mcard(y, a, b, ga, gb, True, x=qx, h=h)
    mid = lambda y1, y2: (y1 + y2) // 2
    s1y, s2y = mid(qy[0], qy[1]), mid(qy[2], qy[3])
    cards += mcard(s1y, 'lamego', 'lusesp', 2, 0, True, x=sx, h=h) + mcard(s2y, 'chaves', 'tarolas', 1, 0, True, x=sx, h=h)
    fy = mid(s1y, s2y)
    cards += mcard(fy, 'lamego', 'chaves', 4, 5, True, x=fx, h=h)
    lines = ''
    def L(x, y, w, hh): return f'<div class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{hh}px;background:rgba(255,224,138,.6)"></div>'
    for ya, yb, sy, xa, xb in ((qy[0], qy[1], s1y, qx + 300, sx), (qy[2], qy[3], s2y, qx + 300, sx), (s1y, s2y, fy, sx + 300, fx)):
        cy1, cy2 = ya + h // 2, yb + h // 2
        xm = xa + (xb - xa) // 2
        lines += L(xa, cy1, xm - xa, 3) + L(xa, cy2, xm - xa, 3) + L(xm, cy1, 3, cy2 - cy1) + L(xm, sy + h // 2, xb - xm, 3)
    lab = ''.join(f'<div class="abs" style="left:{x}px;top:290px;width:300px;text-align:center;font:700 22px BS;letter-spacing:.26em;color:#ffe08a">{t}</div>' for x, t in ((qx, 'QUARTAS'), (sx, 'MEIAS-FINAIS'), (fx, 'FINAL')))
    third = mcard(1040, 'lusesp', 'tarolas', 1, 0, False, x=fx, h=h)
    inner = head('05', 'O mata-mata') + f'''
    <div class="abs t" style="left:62px;top:262px;font-size:0px"></div>
    {lab}{lines}{cards}
    <img class="abs" src="file://{R}/lg/trofeu.png" style="left:{fx + 70}px;top:{fy + 138}px;width:160px;height:160px;filter:drop-shadow(0 0 24px rgba(242,193,78,.6))">
    <div class="abs" style="left:{fx}px;top:{fy + 300}px;width:300px;text-align:center;font:700 20px BS;letter-spacing:.1em;color:#ffe08a;white-space:nowrap">CAMPEÃO · GD CHAVES NL</div>
    <div class="abs" style="left:{fx}px;top:1010px;width:300px;text-align:center;font:700 20px BS;letter-spacing:.24em;color:rgba(255,255,255,.8)">3.º LUGAR</div>
    {third}
    <div class="abs card" style="left:40px;top:880px;width:660px;height:290px;padding:20px 26px">
      <div style="font:700 24px BS;letter-spacing:.24em;color:#ffe08a">AS ZEBRAS DO MATA-MATA</div>
      <div style="font:400 24px/1.35 IS;margin-top:10px">O <b>Lamego</b> (14.º cabeça de chave) eliminou o 8.º e o 12.º. O <b>Lusonix Esports</b> (12.º) derrubou o 2.º, o Valedouro.</div>
      <div style="font:400 24px/1.35 IS;margin-top:8px">O <b>GD Chaves NL</b> goleou por 6×1 nas quartas e fechou a final com 5 golos.</div>
    </div>'''
    return wrap(6, inner, bg='A', posy='30%')


def s7():
    inner = f'''
    <div class="abs" style="left:62px;top:150px"><div class="eb"><span>A grande final</span><i></i></div></div>
    <div class="abs t" style="left:62px;top:196px;font-size:138px;line-height:.86">GD Chaves NL<br><span style="color:#ffe08a">é campeão!</span></div>
    <img class="abs" src="file://{R}/lg/trofeu.png" style="left:340px;top:512px;width:400px;height:400px;filter:drop-shadow(0 0 70px rgba(242,193,78,.6)) drop-shadow(0 20px 30px rgba(0,0,0,.6))">
    {logo('lamego', 230, 'position:absolute;left:46px;top:560px;object-position:center;filter:drop-shadow(0 10px 22px rgba(0,0,0,.6))', 240)}
    {logo('chaves', 230, 'position:absolute;right:46px;top:560px;object-position:center;filter:drop-shadow(0 10px 22px rgba(0,0,0,.6))', 250)}
    <div class="abs" style="left:46px;top:806px;width:230px;text-align:center;font:700 28px BS;letter-spacing:.1em;text-transform:uppercase">Lamego eSports</div>
    <div class="abs" style="right:46px;top:806px;width:230px;text-align:center;font:700 28px BS;letter-spacing:.1em;text-transform:uppercase;color:#ffe08a">GD Chaves NL</div>
    <div class="abs" style="left:0;right:0;top:930px;text-align:center;font:700 200px/.8 BS;text-shadow:0 6px 30px rgba(0,0,0,.6)">4<span style="font-size:110px;color:#ffe08a;padding:0 26px">×</span><span style="color:#ffe08a">5</span></div>
    <div class="abs card" style="left:120px;right:120px;top:1130px;height:104px;display:flex;align-items:center;justify-content:center;text-align:center;border-radius:50px;font:400 25px/1.3 IS;padding:0 30px">
      <span>Venceu o Lamego eSports por 5×4 e levantou a taça. <b>9 golos:</b> o jogo com mais golos do torneio.</span></div>'''
    return wrap(7, inner, bg='B', ovl='linear-gradient(180deg,rgba(26,8,64,.30) 0%,rgba(30,8,72,.55) 50%,rgba(14,4,36,.9) 100%)')


def path_col(x, k, jogos, sumario):
    g = {'V': ('#34d399', 'V'), 'E': ('#cbd5e1', 'E'), 'D': ('#ff3b5c', 'D')}
    rows = ''
    for fase, opp, gm, gs in jogos:
        r = 'V' if gm > gs else ('E' if gm == gs else 'D')
        rows += (f'<div style="display:flex;align-items:center;gap:10px;height:98px;border-top:1px solid rgba(255,255,255,.14)">'
                 f'<div style="width:112px;font:700 17px/1.1 BS;letter-spacing:.12em;color:#ffe08a;text-transform:uppercase">{fase}</div>'
                 f'{logo(opp, 44)}<div style="flex:1;font:700 24px/1 BS;text-transform:uppercase">{T[opp][0]}</div>'
                 f'<div style="font:700 40px BS;width:72px;text-align:right">{gm}-{gs}</div>'
                 f'<div style="width:30px;height:30px;border-radius:50%;background:{g[r][0]};color:#12062b;font:700 20px/30px BS;text-align:center">{r}</div></div>')
    return (f'<div class="abs card" style="left:{x}px;top:268px;width:477px;height:940px;padding:22px 24px">'
            f'<div style="display:flex;align-items:center;gap:16px;margin-bottom:10px">{logo(k, 92, '', 130)}<div style="font:700 40px/.95 BS;text-transform:uppercase">{T[k][0]}<div style="font:700 20px BS;letter-spacing:.22em;color:#ffe08a;margin-top:6px">{"CAMPEÃO" if k == "chaves" else "VICE-CAMPEÃO"}</div></div></div>'
            f'{rows}<div style="border-top:2px solid rgba(242,193,78,.6);padding-top:12px;display:flex;justify-content:space-between;text-align:center">{sumario}</div></div>')


def s8():
    sm = lambda a: ''.join(f'<div style="flex:1"><div style="font:700 56px/1 BS;color:#ffe08a">{v}</div><div style="font:700 16px BS;letter-spacing:.18em;color:rgba(255,255,255,.8)">{l}</div></div>' for v, l in a)
    ch = [('Grupo C · R1', 'lamego', 1, 1), ('Grupo C · R2', 'canelas', 4, 0), ('Grupo C · R3', 'viseu', 1, 0),
          ('Quartas', 'lusng', 6, 1), ('Meias', 'tarolas', 1, 0), ('Final', 'lamego', 5, 4)]
    la = [('Grupo C · R1', 'chaves', 1, 1), ('Grupo C · R2', 'viseu', 5, 2), ('Grupo C · R3', 'canelas', 0, 0),
          ('Quartas', 'vitoria', 2, 0), ('Meias', 'lusesp', 2, 0), ('Final', 'chaves', 4, 5)]
    inner = head('07', 'Os dois caminhos até à final') + '''
    <div class="abs t" style="left:62px;top:196px;font-size:0px"></div>''' + \
        path_col(62 - 0, 'chaves', ch, sm([('5', 'VITÓRIAS'), ('1', 'EMPATE'), ('18-6', 'GOLOS')])) + \
        path_col(541, 'lamego', la, sm([('3', 'VITÓRIAS'), ('2', 'EMPATES'), ('14-8', 'GOLOS')]))
    # largura total: 62..539 e 541..1018
    return wrap(8, inner, bg='A', flip=True, posy='30%')


def card_img(n, h, x, y, extra=''):
    return f'<img class="abs" src="file://{R}/cards/{n}.png" style="left:{x}px;top:{y}px;height:{h}px;filter:drop-shadow(0 18px 30px rgba(0,0,0,.55));{extra}">'


def s9():
    st = lambda v, l: (f'<div style="flex:1;text-align:center"><div style="font:700 74px/1 BS;color:#ffe08a">{v}</div>'
                       f'<div style="font:700 17px BS;letter-spacing:.2em;color:rgba(255,255,255,.85)">{l}</div></div>')
    inner = head('08', 'MVP do campeonato') + f'''
    {card_img('rafa', 820, 40, 290)}
    <div class="abs" style="left:664px;top:268px;width:360px">
      <div class="pill">MVP</div>
      <div style="font:700 78px/.9 BS;text-transform:uppercase;margin-top:20px">xRafa_8</div>
      <div style="display:flex;align-items:center;gap:12px;margin-top:12px">{logo('chaves', 54)}<div style="font:700 26px BS;letter-spacing:.1em;color:#ffe08a">GD CHAVES NL</div></div>
      <div class="card" style="margin-top:30px;padding:20px 10px;display:flex;gap:4px">{st('3', 'GOLOS')}{st('9,5', 'NOTA')}</div>
      <div style="font:italic 400 44px/1.05 SE;color:#ffe08a;margin-top:30px">hat-trick nas quartas</div>
      <div style="font:400 23px/1.4 IS;margin-top:12px;color:rgba(255,255,255,.92)">Artilheiro do torneio e MVP do campeonato. Ganhou o <b>Coach Pro</b>.</div>
    </div>
    <div class="abs" style="left:62px;right:62px;top:1176px;font:400 18px/1.35 IS;color:rgba(255,255,255,.75)">Estatísticas individuais calculadas só com os jogos que têm relatório EA registado no site. Card real do jogador no globalproesports.com.</div>'''
    return wrap(9, inner, bg='B', ovl='linear-gradient(180deg,rgba(26,8,64,.5) 0%,rgba(30,8,72,.8) 50%,rgba(14,4,36,.95) 100%)')


def s10():
    cols = [('micael', 'Líder de assistências', 'xMicael-7 · 3 assistências'),
            ('freesty', '2.º melhor jogador', 'TTVFREESTY18 · 2 golos'),
            ('sanfla', 'Zagueiro-goleador', 'SanfLa_97 · 2 golos')]
    cs = ''
    for i, (c, lab, sub) in enumerate(cols):
        x = 40 + i * 346
        cs += (f'<div class="abs" style="left:{x}px;top:330px;width:330px;text-align:center"><div class="pill" style="font-size:19px;padding:6px 16px">{lab}</div></div>'
               + card_img(c, 462, x + 3, 392) +
               f'<div class="abs" style="left:{x}px;top:872px;width:330px;text-align:center;font:700 26px BS;letter-spacing:.08em;text-transform:uppercase;color:#ffe08a">{sub}</div>')
    inner = head('09', 'Os outros destaques') + f'''
    <div class="abs t" style="left:62px;top:262px;font-size:0px"></div>
    {cs}
    <div class="abs card" style="left:62px;right:62px;top:940px;height:236px;padding:22px 28px;display:flex;gap:26px;align-items:center">
      <img src="file://{R}/cards/abrantes.png" style="height:190px;filter:drop-shadow(0 10px 18px rgba(0,0,0,.5))">
      <div><div style="font:700 22px BS;letter-spacing:.22em;color:#ffe08a">GUARDA-REDES MENOS VAZADO</div>
      <div style="font:700 56px/1 BS;text-transform:uppercase;margin-top:6px">DBE_Abrantes</div>
      <div style="font:400 23px/1.35 IS;margin-top:8px;color:rgba(255,255,255,.92)">Vitoria eSports · 1 golo sofrido no jogo registado, nota média 5,2.</div></div>
    </div>'''
    return wrap(10, inner, bg='A', flip=True, posy='30%')


def s11():
    def step(k, lab, h, x, w, first=False):
        col = 'linear-gradient(180deg,#f2c14e,#b8861b)' if first else 'linear-gradient(180deg,rgba(124,58,237,.9),rgba(60,22,120,.95))'
        return (f'<div class="abs" style="left:{x}px;top:{1180 - h}px;width:{w}px;height:{h}px;background:{col};border-radius:18px 18px 0 0;border:2px solid rgba(255,224,138,.7);border-bottom:none;text-align:center">'
                f'<div style="font:700 {110 if first else 90}px/1 BS;color:{"#2b0d52" if first else "#ffe08a"};margin-top:8px">{lab}</div></div>')
    pod = (step('lamego', '2', 240, 62, 300) + step('chaves', '1', 330, 390, 300, True) + step('lusesp', '3', 190, 718, 300))
    names = (f'<div class="abs" style="left:62px;top:{1180 - 240 - 200}px;width:300px;text-align:center">{logo("lamego", 112, "margin:0 auto")}<div style="font:700 28px BS;letter-spacing:.06em;text-transform:uppercase;margin-top:6px">Lamego eSports</div></div>'
             f'<div class="abs" style="left:718px;top:{1180 - 190 - 200}px;width:300px;text-align:center">{logo("lusesp", 112, "margin:0 auto")}<div style="font:700 28px BS;letter-spacing:.06em;text-transform:uppercase;margin-top:6px">Lusonix Esports</div></div>')
    inner = head('10', 'O pódio') + f'''
    <div class="abs t" style="left:62px;top:262px;font-size:0px"></div>
    <div class="abs" style="left:400px;top:230px;width:280px;text-align:center">
      <img src="file://{R}/lg/trofeu.png" style="width:260px;height:260px;filter:drop-shadow(0 0 50px rgba(242,193,78,.6))"></div>
    <div class="abs" style="left:390px;top:{1180 - 330 - 200}px;width:300px;text-align:center">{logo("chaves", 100, "margin:0 auto", 240)}
      <div style="font:700 32px BS;letter-spacing:.06em;text-transform:uppercase;color:#ffe08a;margin-top:6px">GD Chaves NL</div></div>
    {names}{pod}
    <div class="abs" style="left:62px;right:62px;top:1196px;text-align:center;font:italic 400 40px/1 SE;color:#ffe08a">fim da história, começo da lenda · 4.º lugar: Tarolas Esports</div>'''
    return wrap(11, inner, bg='B', ovl='linear-gradient(180deg,rgba(26,8,64,.4) 0%,rgba(30,8,72,.7) 50%,rgba(14,4,36,.93) 100%)')


SL = {1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8, 9: s9, 10: s10, 11: s11}


def render(n):
    html = f'{R}/html/D_{n}.html'; out = f'{R}/out/D_{n}.png'
    open(html, 'w').write(SL[n]())
    subprocess.run(['google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu', '--hide-scrollbars',
                    '--allow-file-access-from-files', '--force-device-scale-factor=1', '--window-size=1080,1350',
                    f'--screenshot={out}', f'file://{html}'], capture_output=True, timeout=120)
    return out


if __name__ == '__main__':
    which = [int(a) for a in sys.argv[1:]] or list(SL)
    with ThreadPoolExecutor(2) as ex:
        for o in ex.map(render, which): print(o)
