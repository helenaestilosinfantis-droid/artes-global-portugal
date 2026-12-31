import sys, os, random, re, subprocess
sys.path.insert(0, '/home/claude/dos')
import tpl as TP, dossie_eq as D
R = D.R
OUT = '/home/claude/apres'; os.makedirs(OUT, exist_ok=True)
TEAMS = TP.TEAMS16
EXTRA = """
@keyframes runner{from{stroke-dashoffset:0}to{stroke-dashoffset:-1000}}
@keyframes bolt{0%{stroke-dashoffset:100;opacity:1}38%{stroke-dashoffset:-30;opacity:1}42%{stroke-dashoffset:-30;opacity:.9}80%{stroke-dashoffset:100;opacity:1}100%{stroke-dashoffset:100;opacity:1}}
@keyframes flick{0%,100%{opacity:1}10%{opacity:.55}20%{opacity:1}35%{opacity:.7}50%{opacity:1}65%{opacity:.6}80%{opacity:1}}
@keyframes sweepx{0%{transform:translateX(-600px) skewX(-18deg)}100%{transform:translateX(1500px) skewX(-18deg)}}
@keyframes bk{0%,100%{transform:translateY(0) scale(1);opacity:.55}50%{transform:translateY(-140px) scale(1.15);opacity:1}}
@keyframes hz{0%,100%{opacity:.35}50%{opacity:.8}}
.bolt{fill:none;stroke-linejoin:round;stroke-linecap:round;stroke-dasharray:30 70;animation:bolt 8s ease-in-out infinite}
.rn{fill:none;stroke-linecap:round;animation:runner 4s linear infinite}
.swp{position:absolute;top:-80px;left:0;width:340px;height:1520px;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.17),rgba(255,255,255,0));mix-blend-mode:screen;animation:sweepx 8s ease-in-out infinite}
.bkh{position:absolute;border-radius:50%;animation:bk 8s ease-in-out infinite;mix-blend-mode:screen}
@keyframes enter{0%{opacity:0;transform:translateY(70px) scale(.9)}9%{opacity:1;transform:translateY(0) scale(1.02)}13%{transform:translateY(0) scale(1)}100%{opacity:1;transform:none}}
@keyframes popin{0%{opacity:0;transform:scale(.2) rotate(-8deg)}7%{opacity:1;transform:scale(1.12) rotate(0)}11%{transform:scale(1)}100%{opacity:1;transform:scale(1)}}
.ent{animation:enter 8s linear both}.pin{animation:popin 8s linear both}
.cd{position:absolute;border-radius:22px;overflow:hidden;border:2px solid rgba(242,193,78,.6)}
.cd .sw{position:absolute;top:0;bottom:0;width:26%;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.28),rgba(255,255,255,0));animation:sweep 5s ease-in-out infinite}
.gn{position:absolute;right:20px;top:4px;font:700 150px/1 BS;color:transparent;-webkit-text-stroke:3px rgba(255,255,255,.14)}
.shd{position:absolute;display:flex;align-items:center;justify-content:center}
.shd img{max-width:100%;max-height:100%;object-fit:contain}
"""
def foot(h, n):
    return h.replace('<span>3.ª Season</span></div>', f'<span><b style="color:#ffe08a">{"Fim" if n==6 else "Arrasta →"}</b> {n:02d}/06</span></div>')
def shield(fl, w, h, glow, anim=''):
    if not fl:
        return f'<div style="width:{h}px;height:{h}px;border:3px dashed #ffe08a;border-radius:{int(h*.22)}px;display:flex;align-items:center;justify-content:center;font:700 {h//8}px BS;letter-spacing:.2em;color:#ffe08a;background:rgba(255,255,255,.06)">ESCUDO</div>'
    return f'<img src="file://{R}/lg/{fl}.png" style="max-width:{w}px;max-height:{h}px;object-fit:contain;filter:drop-shadow(0 0 28px {glow}) drop-shadow(0 12px 18px rgba(0,0,0,.55));{anim}">'
def bolt_path(rng, x0):
    pts = [(x0 + rng.uniform(-9, 9), 120)]
    y = 120
    while y < 1230:
        y += rng.uniform(46, 78); pts.append((x0 + rng.uniform(-16, 16), min(y, 1235)))
    return 'M' + ' L'.join(f'{x:.0f} {y:.0f}' for x, y in pts)

def fx(rng, theme):
    g = TP.THEMES[theme]['g'][1]
    col = f'rgb({g})'
    svg = '<svg class="abs" width="1080" height="1350" viewBox="0 0 1080 1350" style="left:0;top:0;overflow:visible">'
    # luz a correr pela moldura: cometas com rasto, duas voltas por ciclo
    R='<rect class="rn%s" x="22" y="22" width="1036" height="1306" rx="8" pathLength="1000" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round" stroke-dasharray="%s" style="stroke-dashoffset:%s;%s"/>'
    svg += ('<rect x="22" y="22" width="1036" height="1306" rx="8" fill="none" stroke="rgba(255,224,138,.35)" stroke-width="2" style="animation:hz 4s ease-in-out infinite;filter:drop-shadow(0 0 8px #ffd86b)"/>')
    for off in (0, 500):
        for stw, col2, dash, flt in ((16, col, '230 770', 'blur(9px)'), (9, '#ffd86b', '170 830', 'blur(3px)'), (5, '#ffffff', '70 930', 'drop-shadow(0 0 6px #fff) drop-shadow(0 0 16px #ffb300)')):
            svg += R % ('', col2, stw, dash, -off, 'animation-delay:%ss;filter:%s' % (-off/250, flt))
    svg += '</svg>'
    sw = ('<div class="swp" style="animation-delay:0s"></div><div class="swp" style="animation-delay:-4s;width:220px;opacity:.7"></div>')
    bk = ''
    for i in range(9):
        sz = rng.uniform(70, 190); x = rng.uniform(-20, 1000); y = rng.uniform(250, 1250)
        c = rng.choice(['255,224,138', g, '255,255,255'])
        bk += (f'<div class="bkh" style="left:{x:.0f}px;top:{y:.0f}px;width:{sz:.0f}px;height:{sz:.0f}px;'
               f'background:radial-gradient(circle,rgba({c},.30),rgba({c},.10) 45%,rgba({c},0) 70%);animation-delay:{-rng.uniform(0, 8):.2f}s"></div>')
    return bk + sw + svg

def mk_html(inner, theme, bg, seed, n, nofoot=False):
    TP.THEME = theme; TP.BGOVR = bg
    rng = random.Random(seed)
    back = D.beams(rng) + fx(rng, theme)
    h = TP.W(inner, bg, back=back, anim=True)
    h = h.replace('<style>', f'<style>{EXTRA}', 1)
    h = h.replace('class="shine"', 'class="sh0"').replace('class="abs floaty"', 'class="abs"').replace('shd floaty', 'shd').replace(' pin"', '"').replace(' ent"', '"')
    h = re.sub(r'<div class="tshine"[^>]*></div>', '', h)
    h = re.sub(r'<div class="sw"[^>]*></div>', '', h)
    return h if nofoot else foot(h, n)

def cover():
    cells = ''
    for i, (nm, fl) in enumerate(TEAMS):
        x = 62 + (i % 4) * 239; y = 560 + (i // 4) * 158
        cells += (f'<div class="abs pin" style="left:{x}px;top:{y}px;width:239px;height:146px;animation-delay:{0.3 + i * 0.09:.2f}s">'
                  f'<div class="shd floaty" style="inset:0;animation-delay:{-i * 0.37:.2f}s">{shield(fl, 190, 132, "rgba(255,224,138,.35)")}</div></div>')
    inner = (TP.eb('3.ª Season · Liga Global Portugal') + f'<div class="abs t" style="left:62px;top:200px;font-size:210px;line-height:.86"><span class="shine">16 equipas</span></div>'
             + TP.acc('uma só taça', 395, 90)
             + f'<img class="abs" src="file://{R}/lg/trofeu3.png" style="left:{540-190}px;top:520px;width:380px;opacity:.10">'
             + cells + TP.pill('QUEM VAI LEVANTAR A TAÇA?', 1215, 28))
    return mk_html(inner, 'roxo', 'arena3', 3, 1)

THEME_Q = ['azul', 'vermelho', 'verde', 'dourado']
BG_Q = ['arena2', 'arena5', 'arena1', 'arena4']
def quad(n):
    cards = ''
    for i in range(4):
        idx = (n - 1) * 4 + i; nm, fl = TEAMS[idx]
        x = 62 + (i % 2) * 486; y = 340 + (i // 2) * 410
        fs = D.fit(nm.upper(), 'BigShoulders-Bold.ttf', 430, 54, 30)
        cards += (f'<div class="abs ent" style="left:{x}px;top:{y}px;width:470px;height:390px;animation-delay:{0.15 + i * 0.22:.2f}s">'
                  f'<div class="cd card" style="inset:0"><div class="gn">{idx + 1:02d}</div><div class="sw" style="animation-delay:{i * 0.6:.1f}s"></div>'
                  f'<div class="shd floaty" style="left:90px;top:26px;width:290px;height:210px;animation-delay:{-i * 0.8:.1f}s">{shield(fl, 280, 200, "rgba(255,224,138,.4)")}</div>'
                  f'<div class="abs t" style="left:0;right:0;top:262px;text-align:center;font-size:{fs}px;line-height:1"><span class="shine">{nm}</span></div>'
                  f'<div class="abs" style="left:0;right:0;top:335px;text-align:center;font:700 22px BS;letter-spacing:.3em;color:#ffe08a">3.ª SEASON · {idx+1:02d}/16</div></div></div>')
    inner = TP.eb(f'Apresentação · {n}/4') + TP.title(f'Equipas {(n-1)*4+1} a {n*4}', 195, 118) + cards
    return mk_html(inner, THEME_Q[n - 1], BG_Q[n - 1], 10 + n, n + 1)

def closing():
    inner = (TP.eb('3.ª Season · Liga Global Portugal') + TP.title('Quem leva a taça?', 195, 130)
             + TP.trophy(540, 720, 640)
             + TP.pill('COMENTA A TUA EQUIPA 👇', 1100, 34) + TP.txt('globalproesports.com', 62, 1180, 26, '#fff', 956, 'center', bs=False, up=False))
    rng = random.Random(5)
    h = mk_html(inner, 'dourado', 'arena6', 5, 6)
    return h

def novas():
    cards = ''
    for i, idx in enumerate((13, 14, 15)):
        nm, fl = TEAMS[idx]; y = 450 + i * 262
        fs = D.fit(nm.upper(), 'BigShoulders-Bold.ttf', 520, 70, 36)
        cards += (f'<div class="abs ent" style="left:62px;top:{y}px;width:956px;height:244px;animation-delay:{0.15 + i * 0.25:.2f}s">'
                  f'<div class="cd card" style="inset:0"><div class="gn" style="font-size:190px;top:20px">{idx+1:02d}</div><div class="sw" style="animation-delay:{i * 0.7:.1f}s"></div>'
                  f'<div class="shd" style="left:26px;top:16px;width:250px;height:212px">{shield(fl, 240, 200, "rgba(255,224,138,.4)")}</div>'
                  f'<div class="abs t" style="left:310px;right:150px;top:62px;font-size:{fs}px;line-height:1"><span class="shine">{nm}</span></div>'
                  f'<div class="abs" style="left:310px;top:156px;font:700 26px BS;letter-spacing:.3em;color:#ffe08a">3.ª SEASON · {idx+1:02d}/16</div></div></div>')
    inner = (TP.eb('Pré-inscrição · vagas fechadas') + TP.title('3 novas equipas', 195, 130)
             + TP.acc('as 16 vagas estão preenchidas', 340, 66) + cards)
    return mk_html(inner, 'verde', 'arena2', 21, 7, nofoot=True)

JOBS = [('01_capa', cover), ('02_equipas_1a4', lambda: quad(1)), ('03_equipas_5a8', lambda: quad(2)), ('04_equipas_9a12', lambda: quad(3)),
        ('05_equipas_13a16', lambda: quad(4)), ('06_final', closing), ('07_novas_equipas', novas)]
if __name__ == '__main__':
    sel = sys.argv[1:]
    for name, f in JOBS:
        if sel and name[:2] not in sel: continue
        out = f'{OUT}/Apresentacao_{name}.mp4'
        rc = D.render_video(f(), out, dur=8)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '3.2', '-i', out, '-frames:v', '1', '-q:v', '2', f'{OUT}/Apresentacao_{name}.jpg'])
        print(name, rc, os.path.getsize(out), flush=True)
