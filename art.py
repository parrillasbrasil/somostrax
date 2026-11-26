"""Composições SVG geradas em código (sem imagens externas). Cada motivo representa uma frente de solução.
viewBox 480x360. As classes de estilo vivem em site.css:
  .s traço claro · .d traço apagado · .g traço verde · .fa preenchimento verde · .fw preenchimento claro
  .fd preenchimento apagado · .fi preenchimento escuro (sobre verde) · .gi traço escuro (sobre verde)
"""


def _rng(seed):
    s = (int(seed) * 9301 + 49297) % 233280
    while True:
        s = (s * 9301 + 49297) % 233280
        yield s / 233280


def flow(r, k):
    ins = "".join(
        f'<rect class="s" x="44" y="{y}" width="96" height="48"/><rect class="fd" x="56" y="{y+14}" width="58" height="5"/><rect class="fd" x="56" y="{y+26}" width="38" height="5"/>'
        for y in (56, 156, 256))
    outs = "".join(
        f'<rect class="s" x="340" y="{y}" width="96" height="48"/><rect class="fa" x="352" y="{y+14}" width="14" height="14"/><rect class="fd" x="374" y="{y+16}" width="48" height="5"/><rect class="fd" x="374" y="{y+27}" width="30" height="5"/>'
        for y in (56, 156, 256))
    return f'''
{ins}{outs}
<path class="s d dash" d="M140 80C190 80 190 180 214 180M140 180H214M140 280C190 280 190 180 214 180"/>
<path class="s d dash" d="M266 180C300 180 300 80 340 80M266 180H340M266 180C300 180 300 280 340 280"/>
<path class="fa" d="M214 180L227 157H253L266 180L253 203H227Z"/>
<path class="gi" d="M229 180L237 188L252 171"/>
<rect class="fa pk" style="--i:0" x="146" y="177" width="7" height="7"/><rect class="fa pk" style="--i:1" x="146" y="177" width="7" height="7"/>
<rect class="fw pk2" style="--i:0" x="272" y="177" width="7" height="7"/><rect class="fw pk2" style="--i:1" x="272" y="177" width="7" height="7"/>
<path class="s d" d="M44 326H436"/><rect class="fd" x="44" y="334" width="60" height="5"/><rect class="fa" x="112" y="334" width="24" height="5"/>
'''


def agent(r, k):
    return f'''
<circle class="s d dash orb" style="--t:46s" cx="240" cy="180" r="112"/>
<circle class="s d" cx="240" cy="180" r="66"/>
<path class="s d" d="M240 146V92M214 168L132 128M266 168L348 128M214 192L132 232M266 192L348 232"/>
<circle class="fa" cx="240" cy="180" r="34"/>
<path class="fi" d="M240 154L247 173L266 180L247 187L240 206L233 187L214 180L233 173Z"/>
<rect class="s" x="196" y="40" width="88" height="56"/><path class="s d" d="M196 40L240 74L284 40"/>
<rect class="s" x="70" y="96" width="62" height="78"/><rect class="fd" x="82" y="112" width="38" height="5"/><rect class="fd" x="82" y="126" width="30" height="5"/><rect class="fd" x="82" y="140" width="38" height="5"/><rect class="fa" x="82" y="154" width="22" height="5"/>
<rect class="s" x="348" y="96" width="62" height="78"/><path class="s d" d="M348 122H410M348 148H410M370 96V174M392 96V174"/><rect class="fa" x="371" y="123" width="20" height="24"/>
<circle class="s" cx="100" cy="262" r="30"/><ellipse class="s" cx="100" cy="246" rx="22" ry="8"/><path class="s" d="M78 246V278C78 289 122 289 122 278V246"/>
<circle class="s" cx="380" cy="248" r="14"/><path class="s" d="M352 296C352 270 408 270 408 296"/><circle class="fa" cx="404" cy="232" r="11"/><path class="gi" d="M398 232L403 237L411 227"/>
<rect class="fd" x="60" y="326" width="120" height="6"/><rect class="fd" x="190" y="326" width="40" height="6"/>
'''


def chat(r, k):
    return f'''
<path class="s" d="M56 54H264V132H108L82 160V132H56Z"/>
<rect class="fd" x="76" y="74" width="150" height="6"/><rect class="fd" x="76" y="90" width="110" height="6"/><rect class="fd" x="76" y="106" width="70" height="6"/>
<path class="fa" d="M216 156H424V234H398V262L368 234H216Z"/>
<rect class="fi" x="236" y="176" width="160" height="6"/><rect class="fi" x="236" y="192" width="120" height="6"/><rect class="fi" x="236" y="208" width="80" height="6"/>
<circle class="fd pulse" style="animation-delay:0s" cx="74" cy="292" r="5"/><circle class="fd pulse" style="animation-delay:.2s" cx="92" cy="292" r="5"/><circle class="fd pulse" style="animation-delay:.4s" cx="110" cy="292" r="5"/>
<circle class="s" cx="380" cy="86" r="30"/><path class="s d" d="M380 60V66M380 106V112M354 86H360M400 86H406"/><path class="g" d="M380 86V68M380 86L394 94"/>
<rect class="s" x="196" y="270" width="226" height="58"/><path class="s d" d="M196 289H422M234 270V328M272 270V328M310 270V328M348 270V328M386 270V328"/><rect class="fa" x="273" y="290" width="36" height="19"/>
'''


def data(r, k):
    hs = (54, 88, 74, 128, 108, 168)
    bars = "".join(
        f'<rect class="{"fa" if i == len(hs)-1 else "fd"}" x="{70+i*52}" y="{300-h}" width="32" height="{h}"/>' for i, h in enumerate(hs))
    return f'''
<path class="s d" d="M54 300H432M54 52V300"/><path class="s d dash" d="M54 220H432M54 140H432"/>
{bars}
<path class="g" d="M86 228C130 200 150 232 190 190S270 170 300 150S380 96 418 70" style="stroke-width:2.6"/>
<circle class="fw" cx="418" cy="70" r="6"/>
<rect class="s" x="60" y="38" width="108" height="46" transform="translate(0 -4)"/><rect class="fa" x="72" y="50" width="44" height="8" transform="translate(0 -4)"/><rect class="fd" x="72" y="66" width="70" height="5" transform="translate(0 -4)"/>
<rect class="fd" x="54" y="320" width="90" height="6"/><rect class="fd" x="152" y="320" width="40" height="6"/>
'''


def system(r, k):
    rows = "".join(
        f'<path class="s d" d="M148 {y}H350"/><rect class="{"fa" if i == 1 else "fd"}" x="158" y="{y+8}" width="{60+(i*23)%50}" height="6"/><rect class="fd" x="268" y="{y+8}" width="{34+(i*17)%30}" height="6"/>'
        for i, y in enumerate((134, 168, 202, 236)))
    return f'''
<rect class="s d" x="108" y="42" width="304" height="200" transform="translate(0 0)"/>
<rect class="s" x="70" y="80" width="300" height="214"/>
<path class="s d" d="M70 106H370M148 106V294"/>
<circle class="fa" cx="86" cy="93" r="4"/><circle class="fd" cx="100" cy="93" r="4"/><circle class="fd" cx="114" cy="93" r="4"/>
<rect class="fd" x="82" y="124" width="52" height="6"/><rect class="fa" x="82" y="144" width="52" height="6"/><rect class="fd" x="82" y="164" width="40" height="6"/><rect class="fd" x="82" y="184" width="46" height="6"/>
{rows}
<path class="g" d="M392 214L356 250L392 286" style="stroke-width:3"/><path class="g" d="M426 214L462 250L426 286" style="stroke-width:3"/><path class="g" d="M418 208L400 292" style="stroke-width:3"/>
<rect class="fd" x="70" y="318" width="110" height="6"/><rect class="fd" x="190" y="318" width="44" height="6"/>
'''


def funnel(r, k):
    leads = "".join(
        f'<circle class="{"fa" if i % 3 == 0 else "fw"} pk3" style="--i:{i}" cx="{96+i*34}" cy="30" r="4"/>' for i in range(7))
    return f'''
{leads}
<path class="s" d="M60 56H292L260 120H92Z"/><path class="s" d="M92 132H260L234 196H118Z"/><path class="fa" d="M118 208H234L214 272H138Z"/>
<path class="s d" d="M176 272V316"/>
<rect class="s" x="316" y="56" width="42" height="216"/><rect class="s" x="366" y="56" width="42" height="216"/><rect class="s" x="416" y="56" width="42" height="216"/>
<rect class="fd" x="321" y="64" width="32" height="26"/><rect class="fd" x="321" y="96" width="32" height="26"/><rect class="fd" x="321" y="128" width="32" height="26"/>
<rect class="fd" x="371" y="64" width="32" height="26"/><rect class="fd" x="371" y="96" width="32" height="26"/>
<rect class="fd" x="421" y="64" width="32" height="26"/>
<g class="cursor-g"><rect class="fa" x="371" y="128" width="32" height="26"/></g>
<rect class="fd" x="60" y="330" width="100" height="6"/><rect class="fd" x="170" y="330" width="36" height="6"/>
'''


def presence(r, k):
    return f'''
<path class="s" d="M70 56H268A18 18 0 0 1 268 92H70A18 18 0 0 1 70 56Z"/>
<circle class="s" cx="252" cy="74" r="9"/><path class="s" d="M259 81L268 90"/><rect class="fd" x="92" y="71" width="90" height="6"/>
<rect class="fa" x="60" y="112" width="232" height="52"/><rect class="fi" x="76" y="126" width="120" height="7"/><rect class="fi" x="76" y="142" width="170" height="5"/>
<rect class="s" x="60" y="178" width="232" height="52"/><rect class="fd" x="76" y="192" width="100" height="7"/><rect class="fd" x="76" y="208" width="150" height="5"/>
<rect class="s" x="60" y="244" width="232" height="52"/><rect class="fd" x="76" y="258" width="110" height="7"/><rect class="fd" x="76" y="274" width="140" height="5"/>
<path class="s" d="M322 108H438V282H322Z"/><path class="s d" d="M322 130H438"/><circle class="fa" cx="334" cy="119" r="3"/>
<rect class="fa" x="336" y="146" width="88" height="14"/><rect class="fd" x="336" y="172" width="70" height="5"/><rect class="fd" x="336" y="184" width="88" height="5"/>
<path class="s" d="M336 208H424V262H336Z"/><path class="s d" d="M336 208L424 262M424 208L336 262"/>
<circle class="fa pulse-r" cx="448" cy="62" r="8"/><circle class="g pulse-r" cx="448" cy="62" r="18"/>
<rect class="fd" x="60" y="318" width="120" height="6"/>
'''


def people(r, k):
    steps = "".join(
        f'<rect class="{"fa" if i == 3 else "fd"}" x="{58+i*92}" y="{286-(i+1)*44}" width="84" height="{(i+1)*44}"/>' for i in range(4))
    folks = "".join(
        f'<circle class="{"fw" if i < 3 else "fa"}" cx="{100+i*92}" cy="{286-(i+1)*44-34}" r="13"/><path class="{"fw" if i < 3 else "fa"}" d="M{80+i*92} {286-(i+1)*44-4}C{80+i*92} {286-(i+1)*44-20} {120+i*92} {286-(i+1)*44-20} {120+i*92} {286-(i+1)*44-4}Z"/>'
        for i in range(4))
    return f'''
{steps}{folks}
<path class="s d dash" d="M58 286H432"/>
<path class="g" d="M96 270L190 226L282 182L372 138" style="stroke-width:2.6"/><path class="fa" d="M372 138L356 140L364 152Z"/>
<rect class="s" x="316" y="296" width="116" height="28"/><rect class="fa" x="326" y="304" width="12" height="12"/><rect class="fd" x="346" y="306" width="76" height="6"/>
<rect class="fd" x="58" y="302" width="90" height="6"/><rect class="fd" x="156" y="302" width="36" height="6"/>
'''


ART = dict(flow=flow, agent=agent, chat=chat, data=data, system=system, funnel=funnel, presence=presence, people=people)


def art(kind, seed=1, k=0):
    r = _rng(seed)
    body = ART[kind](r, k)
    return (f'<svg class="art-svg art-{kind}" viewBox="0 0 480 360" preserveAspectRatio="xMidYMid meet" '
            f'aria-hidden="true" focusable="false">{body}</svg>')
