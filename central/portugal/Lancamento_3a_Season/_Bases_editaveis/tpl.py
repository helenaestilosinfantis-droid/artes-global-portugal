# Bases editáveis · Liga Global Portugal 3.ª Season (campos XX para trocar)
import sys, re, os
sys.path.insert(0, '/home/claude/dos')
import dossie_eq as D
R = D.R
OUTD = '/home/claude/tpl'

def eb(t, light=False):
    c = '#7c3aed' if light else '#ffe08a'
    return f'<div class="abs" style="left:62px;top:150px"><div class="eb" style="color:{c}"><span>{t}</span><i style="background:{c}"></i></div></div>'
def title(t, y=200, size=128, light=False, w=956):
    fs = D.fit(t.upper(), 'BigShoulders-Bold.ttf', w, size, 60)
    col = '#2b0d52' if light else '#fff'
    return f'<div class="abs t" style="left:62px;top:{y}px;font-size:{fs}px;line-height:.92;white-space:nowrap;color:{col};text-shadow:none">{t}</div>' if light else \
           f'<div class="abs t" style="left:62px;top:{y}px;font-size:{fs}px;line-height:.92;white-space:nowrap"><span class="shine">{t}</span></div>'
def acc(t, y, size=66, light=False, x=66):
    c = '#7c3aed' if light else '#ffe08a'
    return f'<div class="abs a" style="left:{x}px;top:{y}px;font-size:{size}px;white-space:nowrap;color:{c};text-shadow:none">{t}</div>'
def slot(size, x, y, light=False, label='ESCUDO'):
    c = '#7c3aed' if light else '#ffe08a'
    return (f'<div class="abs" style="left:{x}px;top:{y}px;width:{size}px;height:{size}px;border:3px dashed {c};border-radius:{size*0.22:.0f}px;'
            f'display:flex;align-items:center;justify-content:center;font:700 {max(14,size//8)}px BS;letter-spacing:.2em;color:{c};background:rgba(255,255,255,.06)">{label}</div>')
def txt(t, x, y, size, col='#fff', w=700, align='left', bs=True, ls='.02em', up=True):
    f = 'BS' if bs else 'IS'
    return (f'<div class="abs" style="left:{x}px;top:{y}px;width:{w}px;text-align:{align};font:700 {size}px/1.05 {f};color:{col};'
            f'letter-spacing:{ls};{"text-transform:uppercase;" if up else ""}white-space:nowrap">{t}</div>')
def card(x, y, w, h, light=False, extra=''):
    if light:
        return f'<div class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:22px;background:rgba(255,255,255,.82);border:2px solid rgba(124,58,237,.3);{extra}"></div>'
    return f'<div class="abs card" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}"></div>'
def pill(t, y, size=30, x=None):
    return f'<div class="abs" style="left:0;right:0;top:{y}px;text-align:center"><span class="pill" style="font-size:{size}px;padding:12px 36px">{t}</span></div>'
def src(light=False, y=1222, t='Dados: globalproesports.com'):
    return f'<div class="abs" style="left:62px;right:62px;top:{y}px;font:400 16px IS;color:{"#4c1d95" if light else "rgba(255,255,255,.7)"}">{t}</div>'

def finish(html):
    html = html.replace('Torneio Global<br>Portugal', 'Liga Global Portugal<br>3.ª Season').replace('lg/trofeu.png', 'lg/trofeu3.png')
    html = re.sub(r'<span><b style="color:[^"]*">(?:Fim|Arrasta →)</b> \d+/\d+</span>', '<span>3.ª Season</span>', html)
    return html
THEMES = {
 'roxo':     dict(o=('26,8,64','30,8,72','14,4,36'), g=('217,70,239','255,59,92'), c=('60,22,120','26,8,64'), L=('#fff7e8','#ffeacb'), d='#2b0d52', a='#7c3aed', a2='#4c1d95', ar='124,58,237'),
 'vermelho': dict(o=('58,6,22','78,8,30','32,4,14'), g=('255,59,92','255,140,0'), c=('128,24,44','58,8,26'), L=('#fff2ee','#ffd9cf'), d='#4a0a1a', a='#dc2626', a2='#7f1d1d', ar='220,38,38'),
 'verde':    dict(o=('6,42,30','8,58,40','4,28,20'), g=('16,185,129','250,204,21'), c=('16,104,74','6,50,36'), L=('#f1fff8','#d3f5e5'), d='#053b2a', a='#059669', a2='#065f46', ar='5,150,105'),
 'azul':     dict(o=('8,26,70','10,38,98','4,16,48'), g=('47,107,255','56,189,248'), c=('30,72,156','10,32,86'), L=('#f1f7ff','#d4e6ff'), d='#0b2a63', a='#2563eb', a2='#1e3a8a', ar='37,99,235'),
 'dourado':  dict(o=('44,28,6','60,38,8','26,16,4'), g=('250,204,21','255,59,92'), c=('116,80,18','50,32,8'), L=('#fffbea','#fdeeb8'), d='#4a2d05', a='#b45309', a2='#78350f', ar='180,83,9'),
 'ciano':    dict(o=('4,42,54','6,58,72','3,28,38'), g=('20,184,166','217,70,239'), c=('14,100,120','5,48,62'), L=('#effcff','#cdf1f7'), d='#073a4a', a='#0891b2', a2='#155e75', ar='8,145,178'),
}
THEME = 'roxo'; BGOVR = None
def W(inner, bg='A', light=False, ovl=None, posy='50%', back=''):
    t = THEMES[THEME]; o = t['o']
    ovl = ovl or f'linear-gradient(180deg,rgba({o[0]},.45) 0%,rgba({o[1]},.78) 45%,rgba({o[2]},.95) 100%)'
    h = finish(D.wrap(1, 1, inner, bg=BGOVR or bg, light=light, ovl=ovl, posy=posy, back=back))
    h = h.replace('rgba(217,70,239,.30)', f'rgba({t["g"][0]},.30)').replace('rgba(255,59,92,.24)', f'rgba({t["g"][1]},.24)').replace('rgba(255,59,92,.25)', f'rgba({t["g"][1]},.25)')
    h = h.replace('#fff7e8,#ffeacb', f'{t["L"][0]},{t["L"][1]}')
    h = h.replace('#2b0d52', t['d']).replace('#7c3aed', t['a']).replace('#4c1d95', t['a2']).replace('124,58,237', t['ar'])
    h = h.replace('<style>', f'<style>.card{{background:linear-gradient(160deg,rgba({t["c"][0]},.84),rgba({t["c"][1]},.92))!important}}', 1)
    return h

def trophy(cx, cy, h, rc='rgba(255,224,138,.30)'):
    w = int(h * 500 / 777); r = h * 0.8
    tf = f'file://{R}/lg/trofeu3.png'
    return (f'<div class="abs rays" style="left:{cx - r:.0f}px;top:{cy - r:.0f}px;width:{2 * r:.0f}px;height:{2 * r:.0f}px;--rc:{rc}"></div>'
            f'<div class="abs floaty" style="left:{cx - w // 2}px;top:{cy - h // 2}px;width:{w}px;height:{h}px">'
            f'<img src="{tf}" style="width:100%;height:100%;filter:drop-shadow(0 0 40px rgba(242,193,78,.5))">'
            f'<div class="tshine" style="inset:0;-webkit-mask-image:url({tf});mask-image:url({tf});-webkit-mask-size:100% 100%"></div></div>')

T = {}
def tpl(name):
    def d(f): T[name] = f; return f
    return d

@tpl('natal')
def natal():
    inner = (eb('Boas festas') + title('Feliz Natal', 205, 190) + acc('da família Global Pro Portugal', 400, 70)
             + trophy(540, 800, 520)
             + pill('A 3.ª SEASON COMEÇA A XX DE JANEIRO', 1085, 30)
             + txt('Que 2027 seja o ano da tua equipa', 62, 1170, 30, '#fff', 956, 'center', bs=False, up=False))
    return W(inner, 'arena3')

@tpl('balanco')
def balanco():
    tiles = ''
    for i, (v, l) in enumerate((('16', 'Equipas'), ('32', 'Jogos'), ('72', 'Golos'))):
        x = 62 + i * 322
        tiles += (card(x, 430, 300, 300) + txt(v, x, 470, 190, '#ffe08a', 300, 'center') + txt(l, x, 665, 34, '#fff', 300, 'center', ls='.2em'))
    champ = (card(62, 770, 956, 190, extra='border-color:#f2c14e')
             + f'<div class="abs" style="left:96px;top:790px;width:200px;height:150px;display:flex;align-items:center;justify-content:center">{D.logo("chaves", 130, "", 190)}</div>'
             + txt('Campeão', 330, 802, 28, '#ffe08a', 600, ls='.3em') + txt('GD Chaves NL', 330, 845, 80, '#fff', 600))
    inner = (eb('Balanço 2026') + title('O ano da Global', 205, 150) + acc('Portugal em números', 345, 70) + tiles + champ
             + txt('2027 começa com a 3.ª Season', 62, 1030, 52, '#ffe08a', 956, 'center')
             + txt('As 16 equipas da 3.ª Season já estão confirmadas', 62, 1110, 28, '#fff', 956, 'center', bs=False, up=False)
             + src())
    return W(inner, 'arena5')

@tpl('faltam_vagas')
def faltam():
    pips = ''.join(f'<div style="width:46px;height:46px;border-radius:50%;background:{"linear-gradient(135deg,#f2c14e,#ffe08a)" if i < 13 else "rgba(255,255,255,.12)"};border:2px solid #f2c14e"></div>' for i in range(16))
    inner = (eb('Inscrições abertas') + txt('Faltam', 62, 215, 120, '#fff', 956, 'center')
             + txt('3', 62, 330, 560, '#ffe08a', 956, 'center').replace('line-height', 'line-height:.8;x')
             + txt('vagas', 62, 880, 130, '#fff', 956, 'center')
             + f'<div class="abs" style="left:62px;right:62px;top:1040px;display:flex;flex-wrap:wrap;gap:12px;justify-content:center">{pips}</div>'
             + txt('13/16 equipas confirmadas · inscrições até XX/XX', 62, 1135, 30, '#fff', 956, 'center', bs=False, up=False)
             + pill('globalproesports.com', 1180, 28))
    return W(inner, 'arena2')

@tpl('equipas_confirmadas')
def confirmadas():
    L = True; cells = ''
    for i in range(4):
        x = 62 + (i % 2) * 486; y = 330 + (i // 2) * 400
        cells += (card(x, y, 470, 380, L) + slot(190, x + 140, y + 36, L)
                  + txt('Nome da equipa', x, y + 250, 44, '#2b0d52', 470, 'center')
                  + txt('Manager: XXXXXXX', x, y + 312, 24, '#7c3aed', 470, 'center', bs=False, up=False, ls='0'))
    inner = (eb('Confirmados · XX/16', True) + title('As equipas confirmadas', 195, 112, True) + cells + src(True))
    return W(inner, light=True)

@tpl('votacao_campeao')
def votacao_campeao():
    rows = ''
    for i in range(4):
        y = 340 + i * 190
        rows += (card(62, y, 956, 170) + txt(str(i + 1), 90, y + 28, 110, '#ffe08a', 90, 'center') + slot(120, 220, y + 25)
                 + txt('Nome da equipa', 370, y + 55, 52, '#fff', 620))
    inner = (eb('Votação') + title('Quem levanta a taça?', 195, 120) + rows
             + txt('Comenta o número da tua equipa', 62, 1125, 36, '#ffe08a', 956, 'center')
             + txt('Votação aberta até XX/XX', 62, 1180, 24, '#fff', 956, 'center', bs=False, up=False))
    return W(inner, 'arena1')

@tpl('vespera')
def vespera():
    inner = (eb('Contagem decrescente') + title('Amanhã', 190, 290) + acc('arranca a 3.ª Season', 465, 84)
             + trophy(540, 860, 560)
             + pill('XX/XX · XXhXX (hora de Portugal)', 1150, 32))
    return W(inner, 'arena4')

@tpl('lancamento')
def lancamento():
    tiles = ''
    for i, (v, l) in enumerate((('XX', 'Equipas'), ('XX', 'Jornadas'), ('XX', 'Jogos'))):
        x = 62 + i * 322
        tiles += card(x, 740, 300, 230) + txt(v, x, 760, 140, '#ffe08a', 300, 'center') + txt(l, x, 905, 30, '#fff', 300, 'center', ls='.22em')
    inner = (eb('Liga Global Portugal') + title('Começou!', 195, 250, w=900) + acc('A 3.ª Season está no ar', 450, 78) + tiles
             + trophy(880, 590, 220)
             + card(62, 990, 956, 130, extra='border-color:#f2c14e')
             + txt('Primeiro jogo: XX/XX às XXhXX', 62, 1030, 48, '#fff', 956, 'center')
             + pill('globalproesports.com', 1160, 26))
    return W(inner, 'arena6')

@tpl('quem_leva')
def quem_leva():
    inner = (eb('Quem leva? · Jornada X') + title('O duelo de domingo', 195, 118)
             + slot(300, 80, 400) + slot(300, 700, 400)
             + txt('VS', 380, 470, 190, '#ffe08a', 320, 'center')
             + txt('Equipa A', 62, 725, 52, '#fff', 340, 'center') + txt('Equipa B', 678, 725, 52, '#fff', 340, 'center')
             + card(62, 830, 956, 120)
             + txt('XX%', 100, 850, 76, '#ffe08a', 300) + txt('chance de vitória', 62, 868, 24, '#fff', 956, 'center', bs=False, up=False)
             + txt('XX%', 618, 850, 76, '#ffe08a', 300, 'right')
             + pill('XX/XX · XXhXX', 1010, 40)
             + txt('Comenta o teu placar 👇', 62, 1120, 36, '#fff', 956, 'center', bs=False, up=False) + src())
    return W(inner, 'A')

def game_rows(n, mode):
    rows = ''
    for i in range(n):
        y = 330 + i * 200
        rows += card(62, y, 956, 180) + slot(110, 90, y + 35) + slot(110, 880, y + 35)
        rows += txt('Equipa A', 215, y + 30, 38, '#fff', 300) + txt('Equipa B', 505, y + 30, 38, '#fff', 300, 'right')
        mid = 'X × X' if mode == 'res' else 'XXhXX'
        rows += txt(mid, 330, y + 85, 62, '#ffe08a', 420, 'center')
    return rows

@tpl('match_day')
def match_day():
    return W(eb('Match Day · XX/XX') + title('Jogos de hoje', 195, 128) + game_rows(4, 'hora')
             + txt('Quem leva? Comenta o teu placar 👇', 62, 1150, 34, '#ffe08a', 956, 'center') , 'arena2')

@tpl('resultados')
def resultados():
    return W(eb('Resultados · Jornada X') + title('Fecha o pano', 195, 128) + game_rows(4, 'res')
             + txt('Qual foi o teu jogo da jornada? 👇', 62, 1150, 34, '#ffe08a', 956, 'center') + src(), 'arena5')

@tpl('dado_posicao')
def dado_posicao():
    inner = (eb('Quem manda · POSIÇÃO') + title('Os números do posto', 195, 120)
             + f'<div class="abs" style="left:62px;top:360px;width:360px;height:520px;border:3px dashed #ffe08a;border-radius:24px;display:flex;align-items:center;justify-content:center;font:700 26px BS;letter-spacing:.2em;color:#ffe08a;text-align:center;background:rgba(255,255,255,.06)">CARTA DO<br>JOGADOR<br>(SITE)</div>'
             + txt('Nome do jogador', 470, 370, 56, '#fff', 560) + slot(110, 470, 450) + txt('Equipa', 600, 485, 40, '#ffe08a', 400)
             + txt('XX', 470, 590, 260, '#ffe08a', 540) + txt('golos / assistências / nota', 470, 840, 28, '#fff', 560, ls='.12em')
             + card(62, 930, 956, 200)
             + ''.join(txt(v, 62 + i * 319, 950, 90, '#ffe08a', 319, 'center') + txt(l, 62 + i * 319, 1060, 24, '#fff', 319, 'center', ls='.2em') for i, (v, l) in enumerate((('XX', 'Jogos'), ('XX', 'Média'), ('XX', 'MVP'))))
             + txt('Quem merece o 1.º lugar? 👇', 62, 1160, 32, '#fff', 956, 'center', bs=False, up=False) + src())
    return W(inner, 'arena3')

@tpl('classificacao')
def classificacao():
    L = True
    hdr = ''.join(txt(h, 560 + i * 60, 342, 22, '#7c3aed', 60, 'center', ls='.12em') for i, h in enumerate(('J', 'V', 'E', 'D', 'GM', 'GS')))
    hdr += txt('PTS', 926, 342, 22, '#7c3aed', 80, 'center', ls='.12em')
    rows = ''
    for i in range(4):
        y = 385 + i * 170
        rows += card(62, y, 956, 150, L) + txt(str(i + 1), 80, y + 40, 76, '#7c3aed', 60, 'center') + slot(100, 160, y + 25, L) \
            + txt('Nome da equipa', 280, y + 55, 34, '#2b0d52', 330, bs=True)
        rows += ''.join(txt('X', 560 + k * 60, y + 50, 44, '#2b0d52', 60, 'center') for k in range(6))
        rows += txt('XX', 926, y + 44, 62, '#7c3aed', 80, 'center')
    return W(eb('Classificação · Jornada X', True) + title('A tabela', 190, 130, True) + hdr + rows + src(True), light=True)

@tpl('em_foco')
def em_foco():
    tiles = ''.join(card(62 + i * 243, 780, 225, 170) + txt(v, 62 + i * 243, 800, 90, '#ffe08a', 225, 'center') + txt(l, 62 + i * 243, 905, 20, '#fff', 225, 'center', ls='.14em')
                    for i, (v, l) in enumerate((('X.º', 'Classificação'), ('X', 'Jogos'), ('XX', 'Golos'), ('XX', 'Sofridos'))))
    inner = (eb('Em foco · Jornada X') + title('Nome da equipa', 195, 130) + acc('frase curta sobre a equipa', 335, 60)
             + slot(330, 375, 410) + tiles
             + card(62, 990, 956, 130, extra='border-color:#f2c14e')
             + txt('No comando: XXXXXXX', 62, 1015, 36, '#ffe08a', 956, 'center') + txt('Próximo jogo: XX/XX às XXhXX vs XXXXXXX', 62, 1065, 32, '#fff', 956, 'center', bs=False, up=False)
             + txt('Quem leva? Comenta o teu placar 👇', 62, 1160, 28, '#fff', 956, 'center', bs=False, up=False))
    return W(inner, 'arena1')

@tpl('votacao_posicao')
def votacao_posicao():
    L = True; rows = ''
    for i in range(5):
        y = 335 + i * 150
        rows += card(62, y, 956, 132, L) + txt(str(i + 1), 80, y + 22, 84, '#7c3aed', 80, 'center') \
            + txt('Nome do jogador', 190, y + 28, 44, '#2b0d52', 560) + txt('(Equipa)', 190, y + 78, 26, '#7c3aed', 560, bs=False, up=False, ls='0') \
            + slot(96, 900, y + 18, L)
    return W(eb('Votação · POSIÇÃO', True) + title('Quem é o melhor XXXX?', 195, 112, True) + rows
             + txt('Comenta o número do teu favorito · votação até XX/XX', 62, 1100, 28, '#4c1d95', 956, 'center', bs=False, up=False)
             + src(True, 1160, 'Base: ranking do torneio. Só aparecem jogadores com dados atuais.'), light=True)

@tpl('selecao_semana')
def selecao():
    inner = eb('Seleção da Semana · Jornada X') + title('Os melhores da jornada', 195, 112)
    inner += '<div class="abs" style="left:62px;right:62px;top:330px;height:820px;border-radius:24px;background:linear-gradient(180deg,rgba(20,120,70,.55),rgba(8,60,40,.7));border:2px solid rgba(255,255,255,.35)"></div>'
    for ri, (n, y) in enumerate(((3, 380), (3, 570), (4, 760), (1, 950))):
        for k in range(n):
            x = 62 + (956 / n) * (k + 0.5) - 100
            inner += slot(96, int(x + 52), y, label='CARTA') + txt('Nome', int(x), y + 104, 28, '#fff', 200, 'center')
    inner += src()
    return W(inner, 'arena4')

@tpl('grande_final')
def final():
    inner = (eb('Grande Final') + title('A decisão', 195, 170) + slot(290, 70, 470) + slot(290, 720, 470)
             + txt('Equipa A', 62, 785, 48, '#fff', 330, 'center') + txt('Equipa B', 688, 785, 48, '#fff', 330, 'center')
             + txt('VS', 380, 520, 170, '#ffe08a', 320, 'center') + trophy(540, 930, 300)
             + pill('XX/XX · XXhXX (hora de Portugal)', 1110, 30) + txt('Transmissão: XXXXXXX', 62, 1190, 26, '#fff', 956, 'center', bs=False, up=False))
    return W(inner, 'arena6')

@tpl('campeao')
def campeao():
    inner = (eb('3.ª Season · Liga Global Portugal') + title('Campeão', 190, 260) + trophy(540, 650, 520) + slot(150, 465, 930, label='ESCUDO')
             + txt('Nome da equipa', 62, 1105, 84, '#fff', 956, 'center') + pill('XX golos · XX jogos · XX vitórias', 1205, 26))
    return W(inner, 'arena3')

@tpl('premio')
def premio():
    inner = (eb('Prémios da época') + title('Bola de Ouro', 195, 150) + acc('nome do prémio', 345, 56)
             + f'<div class="abs" style="left:62px;top:430px;width:380px;height:560px;border:3px dashed #ffe08a;border-radius:24px;display:flex;align-items:center;justify-content:center;font:700 26px BS;letter-spacing:.2em;color:#ffe08a;text-align:center;background:rgba(255,255,255,.06)">CARTA DO<br>JOGADOR<br>(SITE)</div>'
             + txt('Nome do jogador', 490, 450, 62, '#fff', 530) + slot(110, 490, 540) + txt('Equipa', 620, 575, 42, '#ffe08a', 400)
             + txt('XX', 490, 690, 220, '#ffe08a', 530) + txt('golos / assistências / jogos', 490, 910, 26, '#fff', 530, ls='.12em')
             + pill('Parabéns, XXXXXXX!', 1060, 40) + src())
    return W(inner, 'arena5')

@tpl('premiacao')
def premiacao():
    rows = ''
    for i, (lab, big, sub) in enumerate((('Campeão', 'XXX €', '+ Coach Pro · 1 mês'), ('Vice-campeão', 'XX €', '+ Plano Pro · 1 mês'), ('3.º lugar', 'Coach Pro', 'Plano · 1 mês'))):
        y = 360 + i * 230
        rows += card(62, y, 640, 210, extra='border-color:#f2c14e' if i == 0 else '') + txt(f'{i+1}.º', 90, y + 28, 110, '#ffe08a', 130, 'center') \
            + txt(lab, 240, y + 30, 30, '#ffe08a', 440, ls='.2em') + txt(big, 240, y + 78, 92, '#fff', 440) + txt(sub, 240, y + 170, 26, '#fff', 440, bs=False, up=False, ls='0')
    inner = (eb('Prémios da 3.ª Season') + title('O que está em jogo', 195, 118) + rows + trophy(865, 640, 520)
             + pill('globalproesports.com', 1090, 28) + src(False, 1170, 'Valores a confirmar com a organização antes de publicar.'))
    return W(inner, 'arena1')

TEAMS16 = [('Valedouro SC','valedouro_c'),('Nego Joga','nego_c'),('Virtus eSports','virtus_c'),('Canelas 2010 eSports','canelas_c'),
 ('NoName Wolves','noname_c'),('Açores eSports','acores_c'),('Nova Elite FC','nova_c'),('GD Chaves NL','chaves_c'),
 ('Real do Sul Esports','realsul_c'),('Lusonix Esports','lusesp_c'),('Tarolas Esports','tarolas_c'),('Lusonix NG','lusng_c'),
 ('Almada A.C','almada_c'),('Vitória FC','vitoria_c'),('Piazii',None),('Lamego Esports','lamego_c')]
from PIL import Image as _Im
def lgimg(f, x, y, bw, bh):
    if not f: return slot(min(bw, bh), x + (bw - min(bw, bh)) // 2, y + (bh - min(bw, bh)) // 2)
    p = f'{R}/lg/{f}.png'; w0, h0 = _Im.open(p).size; sc = min(bw / w0, bh / h0); w, h = int(w0 * sc), int(h0 * sc)
    return f'<img class="abs lg" src="file://{p}" style="left:{x + (bw - w) // 2}px;top:{y + (bh - h) // 2}px;width:{w}px;height:{h}px;filter:drop-shadow(0 6px 14px rgba(0,0,0,.35))">'
def make_conf(n):
    def f():
        L = (n % 2 == 0); cells = ''
        for i in range(4):
            nm, fl = TEAMS16[(n - 1) * 4 + i]
            x = 62 + (i % 2) * 486; y = 330 + (i // 2) * 400
            cells += card(x, y, 470, 380, L) + lgimg(fl, x + 100, y + 30, 270, 200) \
                + txt(nm, x, y + 270, D.fit(nm.upper(), 'BigShoulders-Bold.ttf', 440, 46, 28), '#2b0d52' if L else '#fff', 470, 'center') \
                + txt('3.ª Season', x, y + 330, 22, '#7c3aed' if L else '#ffe08a', 470, 'center', ls='.3em')
        inner = eb(f'Confirmados · {n * 4}/16', L) + title(f'Equipas confirmadas {n}/4', 195, 112, L) + cells + src(L, 1222, 'Collab com as 4 equipas · globalproesports.com')
        return W(inner, ['arena2', 'arena5', 'arena1', 'arena4'][n - 1], light=L)
    return f
for _n in (1, 2, 3, 4): T[f'conf{_n}'] = make_conf(_n)

@tpl('vagas_fechadas')
def vagas_fechadas():
    pips = ''.join('<div style="width:46px;height:46px;border-radius:50%;background:linear-gradient(135deg,#f2c14e,#ffe08a);border:2px solid #f2c14e"></div>' for i in range(16))
    inner = (eb('Inscrições encerradas') + txt('Vagas', 62, 215, 120, '#fff', 956, 'center') + txt('fechadas', 62, 330, 150, '#ffe08a', 956, 'center')
             + txt('16', 62, 500, 380, '#ffe08a', 956, 'center') + txt('equipas confirmadas', 62, 880, 70, '#fff', 956, 'center')
             + f'<div class="abs" style="left:62px;right:62px;top:1010px;display:flex;flex-wrap:wrap;gap:12px;justify-content:center">{pips}</div>'
             + txt('A 3.ª Season da Liga Global Portugal está completa', 62, 1110, 30, '#fff', 956, 'center', bs=False, up=False)
             + pill('Quem vai levantar a taça?', 1160, 28))
    return W(inner, 'arena2')

if __name__ == '__main__':
    names = sys.argv[1:] or list(T)
    os.makedirs(OUTD + '/base', exist_ok=True)
    D.render_static([(T[n](), f'{OUTD}/base/{n}.jpg') for n in names])
    print('ok', names)
