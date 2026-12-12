"""Genera las ilustraciones en fresco de diciembre (HTML+SVG). Paleta: CLAUDE.md §4."""
import os
CAL,VID,BER,OCRE,SIENA,VERDE,AZUL,PIEDRA='#F3EEE4','#1E1C1A','#D9472B','#C9973F','#9C4A2F','#7C8A6A','#4F6E8F','#8A847A'
ROJO,NEGRO='#FF3500','#101113'
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'diciembre')

DEFS='''<defs>
<filter id="brush" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="3" seed="7" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="14" xChannelSelector="R" yChannelSelector="G"/></filter>
<filter id="fine" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.08" numOctaves="2" seed="3" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="6" xChannelSelector="R" yChannelSelector="G"/></filter>
<filter id="mottle"><feTurbulence type="fractalNoise" baseFrequency="0.012" numOctaves="4" seed="11" result="t"/><feColorMatrix in="t" type="matrix" values="0 0 0 0 0.12  0 0 0 0 0.11  0 0 0 0 0.10  0 0 0 -1.4 0.95" result="m"/><feComposite in="m" in2="SourceGraphic" operator="in"/></filter>
<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="3" seed="5" result="g"/><feColorMatrix in="g" type="matrix" values="0 0 0 0 0.12  0 0 0 0 0.11  0 0 0 0 0.10  0 0 0 -2.2 1.25"/></filter>
</defs>'''

def arch(x,y,w,h):
    r=w/2
    return f'M{x} {y+h} V{y+r} A{r} {r} 0 0 1 {x+w} {y+r} V{y+h} Z'

def page(name,W,H,paint,sello,sub,hand,extra_brand=''):
    wall_y,wall_h=(150,1080) if H==1350 else (200,1560)
    story=H==1920
    sy=290 if story else 80          # 9:16: zona segura 14 % arriba / 20 % abajo
    hy=1530 if story else H-50
    hx=110 if story else 70
    sig=(f'<text x="970" y="{hy-4}" text-anchor="end" font-family="Inter" font-weight="600" font-size="24" fill="{NEGRO}">VINÍCIUS · here&amp;now</text>' if story
         else f'<text x="1010" y="62" text-anchor="end" font-family="Inter" font-weight="600" font-size="24" fill="{NEGRO}">VINÍCIUS · here&amp;now</text>')
    if story:
        paint=f'<g filter="url(#brush)"><rect x="70" y="200" width="940" height="1560" fill="{BER}"/></g><g transform="translate(135 200) scale(.75)">{paint}</g>'
    brand=f'''<g id="sello"><rect x="{hx}" y="{sy}" width="10" height="150" fill="{ROJO}"/>
<text x="{hx+30}" y="{sy+80}" font-family="Anton" font-size="64" fill="{NEGRO}">{sello}</text>
<text x="{hx+32}" y="{sy+125}" font-family="Inter" font-weight="600" font-size="28" letter-spacing="2" fill="{NEGRO}">{sub}</text></g>
<text x="{hx}" y="{hy}" font-family="Caveat" font-weight="700" font-size="60" fill="{NEGRO}">{hand}</text>
{sig}{extra_brand}'''
    html=f'''<!DOCTYPE html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anton&family=Inter:wght@600&family=Caveat:wght@700&display=swap">
<style>html,body{{margin:0;background:{CAL}}}svg{{display:block}}</style></head><body>
<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">{DEFS}
<rect width="{W}" height="{H}" fill="{CAL}"/>
{paint}
<rect x="70" y="{wall_y}" width="940" height="{wall_h}" fill="{VID}" filter="url(#mottle)" opacity=".22" style="mix-blend-mode:multiply"/>
<rect width="{W}" height="{H}" filter="url(#grain)" opacity=".55" style="mix-blend-mode:multiply"/>
{brand}
</svg>
<script>document.fonts.ready.then(()=>{{for(const g of document.querySelectorAll('[id^=sello]')){{const t=g.querySelectorAll('text');let w=0;t.forEach(e=>w=Math.max(w,e.getBBox().width));g.querySelector('rect').setAttribute('width',w+60)}};document.body.dataset.ready=1}})</script>
</body></html>'''
    open(os.path.join(OUT,name+'.html'),'w').write(html)

def wall(H): 
    y,h=(150,1080) if H==1350 else (200,1560)
    return f'<rect x="70" y="{y}" width="940" height="{h}" fill="{BER}"/>'

def guitar(x,y,rot=-28,s=1):
    return f'''<g transform="translate({x} {y}) rotate({rot}) scale({s})"><ellipse cx="0" cy="0" rx="78" ry="62" fill="{OCRE}" stroke="{VID}" stroke-width="7"/><ellipse cx="62" cy="-30" rx="58" ry="48" fill="{OCRE}" stroke="{VID}" stroke-width="7"/><circle cx="30" cy="-15" r="18" fill="{VID}"/><rect x="90" y="-40" width="190" height="24" fill="{VID}"/><rect x="270" y="-47" width="44" height="38" fill="{VID}"/></g>'''

def person(cx,base,body=BER,head=CAL):
    return f'''<path d="M{cx-100} {base} C{cx-100} {base-110} {cx-70} {base-170} {cx-10} {base-180} C{cx+60} {base-190} {cx+100} {base-130} {cx+105} {base} Z" fill="{body}" stroke="{VID}" stroke-width="7"/><circle cx="{cx}" cy="{base-240}" r="52" fill="{head}" stroke="{VID}" stroke-width="7"/>'''

def notes(x,y,c=CAL):
    return f'<g fill="{c}" stroke="{c}" stroke-width="7" stroke-linecap="round"><ellipse cx="{x}" cy="{y}" rx="16" ry="12"/><path d="M{x+14} {y-2} V{y-70} l28 10" fill="none"/><ellipse cx="{x+70}" cy="{y-90}" rx="13" ry="10"/><path d="M{x+82} {y-92} V{y-145}" fill="none"/></g>'

def palm(x,y,s=1,c=VID):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 C-8 -100 -4 -170 15 -250" stroke="{c}" stroke-width="14" fill="none"/><path d="M15 -248 c-60 -10 -95 15 -120 45 M15 -248 c55 -25 95 -5 120 25 M15 -248 c-20 -55 5 -90 40 -110 M15 -248 c-55 -45 -105 -40 -130 -25 M15 -248 c45 -55 95 -55 115 -40" stroke="{c}" stroke-width="12" fill="none" stroke-linecap="round"/></g>'

pieces=[]

# 1 · 13 dic · Story 9:16 · "Mañana pasa algo" (ocre + gris piedra)
W,H=1080,1920
p=f'''<g filter="url(#brush)">{wall(H)}
<rect x="300" y="560" width="480" height="900" fill="{PIEDRA}"/>
<rect x="330" y="590" width="420" height="840" fill="{VID}"/>
<path d="M330 1430 L750 1430 L960 1700 L120 1700 Z" fill="{OCRE}" opacity=".95"/>
<rect x="337" y="1408" width="406" height="22" fill="{OCRE}"/></g>
<g filter="url(#fine)"><circle cx="700" cy="1010" r="16" fill="{OCRE}"/>
<path d="M540 1300 c40 -30 70 -30 100 0" stroke="{OCRE}" stroke-width="8" fill="none" opacity=".0"/>
{notes(560,1560,VID)}</g>'''
page('20261213_AQUIVIDA_IG_STORY916_V01',W,H,p,'DOMINGO · 13 DIC','MIAMI','Mañana pasa algo.')

# 2 · 14 dic · Manifiesto 4:5 · muro de aquís (azul + ocre)
W,H=1080,1350
cells=[(130,300,'cafe'),(420,300,'mar'),(710,300,'bus'),(130,760,'cancha'),(420,760,'cocina'),(710,760,'sol')]
inner=''
for x,y,k in cells:
    w,h=240,400
    inner+=f'<path d="{arch(x,y,w,h)}" fill="{AZUL if k in ("mar","bus","sol","cancha") else OCRE}"/>'
    cx=x+w/2
    if k=='cafe': inner+=f'<path d="M{cx-40} {y+250} h80 l-8 70 h-64Z" fill="{CAL}" stroke="{VID}" stroke-width="6"/><path d="M{cx-15} {y+235} c-10 -18 10 -26 0 -46 M{cx+12} {y+235} c-10 -18 10 -26 0 -46" stroke="{CAL}" stroke-width="6" fill="none"/>'
    if k=='mar': inner+=f'<circle cx="{cx}" cy="{y+170}" r="46" fill="{OCRE}"/><path d="M{x} {y+260} q30 -20 60 0 t60 0 t60 0 t60 0 V{y+h} H{x}Z" fill="{VID}"/>'
    if k=='bus': inner+=f'<rect x="{x+30}" y="{y+150}" width="{w-60}" height="160" fill="{CAL}" stroke="{VID}" stroke-width="8"/><rect x="{x+50}" y="{y+170}" width="60" height="60" fill="{AZUL}" stroke="{VID}" stroke-width="6"/><rect x="{x+130}" y="{y+170}" width="60" height="60" fill="{AZUL}" stroke="{VID}" stroke-width="6"/><circle cx="{x+70}" cy="{y+320}" r="22" fill="{VID}"/><circle cx="{x+170}" cy="{y+320}" r="22" fill="{VID}"/>'
    if k=='cancha': inner+=f'<rect x="{x}" y="{y+300}" width="{w}" height="100" fill="{OCRE}"/><circle cx="{cx}" cy="{y+270}" r="30" fill="{CAL}" stroke="{VID}" stroke-width="6"/><path d="M{x+30} {y+300} V{y+190} H{x+110} V{y+300}" stroke="{CAL}" stroke-width="8" fill="none"/>'
    if k=='cocina': inner+=f'<rect x="{x+40}" y="{y+260}" width="{w-80}" height="70" fill="{VID}"/><circle cx="{cx}" cy="{y+230}" r="40" fill="{BER}" stroke="{VID}" stroke-width="6"/><rect x="{cx+30}" y="{y+225}" width="70" height="12" fill="{VID}"/>'
    if k=='sol': inner+=palm(cx-10,y+h,0.7)+f'<circle cx="{cx+50}" cy="{y+160}" r="40" fill="{OCRE}"/>'
p=f'<g filter="url(#brush)">{wall(H)}</g><g filter="url(#fine)">{inner}'+''.join(f'<path d="{arch(x,y,240,400)}" fill="none" stroke="{CAL}" stroke-width="14"/>' for x,y,k in cells)+'</g>'
page('20261214_AQUIVIDA_IG_POST45_V01',W,H,p,'¡LA VIDA ES MEJOR, AQUÍ!','#LaVidaEsMejorAqui','Tu lugar también tiene una canción.')

# 3 · 15 dic · Story 9:16 · plantilla "Mi aquí" (tierra verde + ocre)
W,H=1080,1920
p=f'''<g filter="url(#brush)">{wall(H)}<path d="{arch(220,420,640,1000)}" fill="{CAL}"/></g>
<g filter="url(#fine)"><path d="{arch(220,420,640,1000)}" fill="none" stroke="{VID}" stroke-width="10" stroke-dasharray="34 22"/>
<path d="M540 760 c-90 0 -150 70 -150 150 c0 110 150 260 150 260 s150 -150 150 -260 c0 -80 -60 -150 -150 -150Z" fill="{VERDE}" stroke="{VID}" stroke-width="9"/>
<circle cx="540" cy="910" r="52" fill="{OCRE}" stroke="{VID}" stroke-width="8"/>
<path d="M300 1500 q80 -60 160 0 t160 0 t160 0" stroke="{VERDE}" stroke-width="16" fill="none" stroke-linecap="round"/></g>'''
page('20261215_AQUIVIDA_IG_STORY916_V01',W,H,p,'MI AQUÍ','Añade el tuyo','¿Cuál es el tuyo?')

# 4 · 16 dic · Carrusel portada 4:5 · balcón de VINÍCIUS (tierra verde + azul)
W,H=1080,1350
p=f'''<g filter="url(#brush)">{wall(H)}<path d="{arch(250,260,580,800)}" fill="{AZUL}"/></g>
<g filter="url(#brush)"><path d="M250 860 q70 -40 145 0 t145 0 t145 0 t145 0 V1060 H250Z" fill="{VID}" opacity=".9"/></g>
<g filter="url(#fine)"><path d="{arch(250,260,580,800)}" fill="none" stroke="{CAL}" stroke-width="22"/>
<rect x="200" y="960" width="680" height="24" fill="{VID}"/>
{''.join(f'<rect x="{220+i*60}" y="984" width="14" height="190" fill="{VID}"/>' for i in range(11))}
<rect x="200" y="1170" width="680" height="20" fill="{VID}"/>
<path d="M300 960 v-90 c0 -30 60 -30 60 0 v90Z" fill="{SIENA if False else BER}" stroke="{VID}" stroke-width="6"/>
<path d="M330 870 c-40 -60 -10 -120 0 -140 M330 870 c30 -50 60 -60 80 -60 M330 870 c-50 -30 -80 -20 -100 -10" stroke="{VERDE}" stroke-width="16" fill="none" stroke-linecap="round"/>
<path d="M700 960 v-70 c0 -26 50 -26 50 0 v70Z" fill="{BER}" stroke="{VID}" stroke-width="6"/>
<path d="M725 890 c-20 -40 0 -80 10 -95 M725 890 c25 -35 50 -40 70 -35" stroke="{VERDE}" stroke-width="14" fill="none" stroke-linecap="round"/>
{guitar(520,880,-60,0.9)}</g>'''
page('20261216_AQUIVIDA_IG_CARRUSEL45_V01',W,H,p,'MI AQUÍ','por VINÍCIUS','Así empieza el mío.')

# 5 · 18 dic · Tu aquí, en su voz #0 4:5 · micrófono y onda que dibuja un arco (ocre + siena)
p=f'''<g filter="url(#brush)">{wall(H)}</g>
<g filter="url(#fine)">
{''.join(f'<path d="{arch(540-r,700-r,2*r,r+360)}" fill="none" stroke="{c}" stroke-width="26"/>' for r,c in [(330,CAL),(260,OCRE),(190,SIENA),(120,CAL)])}
<rect x="500" y="560" width="80" height="170" rx="40" fill="{VID}"/>
<path d="M470 680 c0 70 140 70 140 0" stroke="{VID}" stroke-width="12" fill="none"/>
<rect x="532" y="745" width="16" height="230" fill="{VID}"/>
<path d="M450 1000 h180" stroke="{VID}" stroke-width="18" stroke-linecap="round"/>
<rect x="70" y="1060" width="940" height="170" fill="{SIENA}"/></g>'''
page('20261218_AQUIVIDA_IG_POST45_V01',W,H,p,'TU AQUÍ, EN SU VOZ','#0 · MIAMI','El próximo podría ser el tuyo.')

# 6 · 21 dic · Su aquí #1 4:5 · cuatro paneles de cal (azul + tierra verde)
frames=[(130,300,-3,'mar'),(560,320,2,'parque'),(150,760,2,'ventana'),(570,780,-2,'calle')]
inner=''
for x,y,rot,k in frames:
    w,h=380,400
    g=f'<rect x="0" y="0" width="{w}" height="{h}" fill="{CAL}" stroke="{VID}" stroke-width="6"/><rect x="24" y="24" width="{w-48}" height="{h-110}" fill="{AZUL if k in ("mar","ventana") else VERDE}"/>'
    if k=='mar': g+=f'<path d="M24 210 q40 -20 80 0 t80 0 t80 0 t92 0 V314 H24Z" fill="{VID}"/>'
    if k=='parque': g+=f'<circle cx="190" cy="140" r="70" fill="{VID}" opacity=".85"/><rect x="180" y="190" width="20" height="124" fill="{VID}"/>'
    if k=='ventana': g+=f'<rect x="110" y="70" width="160" height="200" fill="{CAL}" stroke="{VID}" stroke-width="8"/><path d="M190 70 V270 M110 170 H270" stroke="{VID}" stroke-width="8"/>'
    if k=='calle': g+=f'<path d="M24 314 L160 120 h60 L356 314Z" fill="{CAL}" opacity=".85"/><path d="M190 300 v-30 M190 240 v-30 M190 180 v-20" stroke="{VID}" stroke-width="8"/>'
    g+=f'<path d="M40 {h-50} h{w-120}" stroke="{PIEDRA if False else VID}" stroke-width="5" stroke-dasharray="14 10"/>'
    inner+=f'<g transform="translate({x} {y}) rotate({rot})">{g}</g>'
p=f'<g filter="url(#brush)">{wall(H)}</g><g filter="url(#fine)">{inner}</g>'
page('20261221_AQUIVIDA_IG_CARRUSEL45_V01',W,H,p,'SU AQUÍ','#1 · LA COMUNIDAD','Cada aquí cuenta una historia.')

# 7 · 24 dic · Nochebuena 23:40 4:5 (azul + ocre)
p=f'''<g filter="url(#brush)">{wall(H)}<path d="{arch(250,260,580,780)}" fill="{AZUL}"/><path d="{arch(250,260,580,780)}" fill="{VID}" opacity=".45"/></g>
<g filter="url(#fine)"><path d="{arch(250,260,580,780)}" fill="none" stroke="{CAL}" stroke-width="22"/>
<circle cx="640" cy="440" r="60" fill="{CAL}"/><circle cx="668" cy="425" r="56" fill="#3A4E66"/>
{''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="{CAL}"/>' for x,y in [(330,520),(420,430),(520,600),(760,560),(380,700),(720,720)])}
<path d="M90 300 Q300 380 540 300 T990 300" stroke="{VID}" stroke-width="5" fill="none"/>
{''.join(f'<circle cx="{90+i*75}" cy="{300+ (40 if i%2 else 20)}" r="15" fill="{OCRE}" stroke="{VID}" stroke-width="4"/>' for i in range(13))}
<path d="M120 1010 H960 L930 1080 H150 Z" fill="{OCRE}"/>
<rect x="190" y="1080" width="22" height="150" fill="{VID}"/><rect x="868" y="1080" width="22" height="150" fill="{VID}"/>
<rect x="330" y="900" width="40" height="110" fill="{CAL}" stroke="{VID}" stroke-width="6"/><path d="M350 900 c-14 -20 0 -40 0 -50 c10 15 14 30 0 50" fill="{OCRE}" stroke="{VID}" stroke-width="4"/>
<path d="M430 1010 c0 -40 130 -40 130 0Z" fill="{BER}" stroke="{VID}" stroke-width="6"/>
{guitar(700,930,-75,0.85)}</g>'''
page('20261224_AQUIVIDA_IG_POST45_V01',W,H,p,'NOCHEBUENA','23:40 · CASA','Mi aquí de esta noche.')

# 8 · 28 dic · Dúo de lugares 9:16 (tierra verde + azul)
W,H=1080,1920
second=f'''<g id="sello2"><rect x="150" y="1480" width="10" height="120" fill="{ROJO}"/><text x="180" y="1550" font-family="Anton" font-size="56" fill="{NEGRO}">MIAMI · 18:20</text><text x="182" y="1586" font-family="Inter" font-weight="600" font-size="24" fill="{NEGRO}">VINÍCIUS · toma única</text></g>'''
p=f'''<g filter="url(#brush)">{wall(H)}
<rect x="150" y="320" width="780" height="620" fill="{AZUL}"/>
<path d="M150 760 L330 520 L450 640 L600 440 L800 700 L930 600 V940 H150Z" fill="{VERDE}"/>
<path d="M150 840 h780 v100 h-780Z" fill="{VID}" opacity=".85"/>
<rect x="150" y="1000" width="780" height="620" fill="{AZUL}"/>
<path d="M150 1420 q65 -30 130 0 t130 0 t130 0 t130 0 t130 0 t130 0 V1620 H150Z" fill="{CAL}"/>
<path d="M150 1470 q65 -30 130 0 t130 0 t130 0 t130 0 t130 0 t130 0 V1620 H150Z" fill="{VERDE}" opacity=".6"/></g>
<g filter="url(#fine)"><circle cx="760" cy="470" r="50" fill="{CAL}"/>{palm(330,1420,1)}{person(700,1420)}{guitar(660,1330,-30,0.8)}{second}
<rect x="150" y="320" width="780" height="620" fill="none" stroke="{CAL}" stroke-width="18"/><rect x="150" y="1000" width="780" height="620" fill="none" stroke="{CAL}" stroke-width="18"/></g>'''

page('20261228_AQUIVIDA_IG_REEL916_V01',W,H,p,'QUITO · 18:20','Propuesto por @usuario','Dos lugares, una canción.')

# 9 · 31 dic · 23:59 → 00:00 4:5 (ocre + gris piedra)
W,H=1080,1350
import math
ticks=''.join(f'<rect x="536" y="330" width="8" height="{40 if i%3==0 else 20}" fill="{VID}" transform="rotate({i*30} 540 690)"/>' for i in range(12))
p=f'''<g filter="url(#brush)">{wall(H)}<circle cx="540" cy="690" r="380" fill="{PIEDRA}"/><circle cx="540" cy="690" r="340" fill="{CAL}"/></g>
<g filter="url(#fine)">{ticks}
<rect x="530" y="420" width="20" height="290" fill="{VID}" transform="rotate(-0.5 540 690)"/>
<rect x="533" y="380" width="14" height="330" fill="{BER}" transform="rotate(-6 540 690)"/>
<circle cx="540" cy="690" r="24" fill="{VID}"/>
{''.join(f'<rect x="{x}" y="{y}" width="{s}" height="{s*0.5}" fill="{c}" transform="rotate({r} {x} {y})"/>' for x,y,s,c,r in [(160,300,28,OCRE,20),(900,330,24,CAL,-30),(200,1080,30,OCRE,40),(880,1020,26,CAL,15),(140,640,22,CAL,-15),(950,700,28,OCRE,60),(300,230,20,CAL,10),(800,1150,22,OCRE,-40)])}</g>'''
page('20261231_AQUIVIDA_IG_POST45_V01',W,H,p,'31 DIC · 23:59','00:00 · 2027','Todavía hay vida por vivir.')
print('ok')
