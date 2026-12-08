# Gera assets/cabecalho*.svg (claro/escuro, computador/celular). Uso: python scripts/cabecalho.py assets
import sys, pathlib
dest = pathlib.Path(sys.argv[1])
LINHAS = ["automação E2E e CI na MSTech", "4 aplicações no ar", "testes automatizados nos 4 projetos", "Java · TypeScript · Playwright"]
TEMAS = {"": dict(bg="#ffffff", borda="#d0d7de", ink="#1f2328", sub="#59636e", term="#f6f8fa", prompt="#0969da", ok="#1a7f37", dim="#59636e"),
         "-escuro": dict(bg="#0d1117", borda="#30363d", ink="#e6edf3", sub="#9198a1", term="#161b22", prompt="#4493f8", ok="#3fb950", dim="#9198a1")}
FONT = "font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
SANS = "font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
def svg(t, cel):
    W = 420 if cel else 900
    H = 350 if cel else 260
    tx, ty = (24, 40) if cel else (40, 70)
    nome = 30 if cel else 40
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">',
         '<title id="t">Matheus Bitencourt, Software Engineer, QA e Test Automation</title>',
         '<desc id="d">Um terminal roda os testes do perfil: ' + "; ".join(LINHAS) + '. 4 passed.</desc>',
         '<style>.l{opacity:0;animation:a .35s ease-out forwards}@keyframes a{from{opacity:0;transform:translateX(-6px)}to{opacity:1;transform:none}}'
         '.c{animation:b 1s steps(1) infinite}@keyframes b{50%{opacity:0}}'
         '@media (prefers-reduced-motion:reduce){.l{animation:none;opacity:1}.c{animation:none}}</style>',
         f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="12" fill="{t["bg"]}" stroke="{t["borda"]}"/>']
    if cel:
        o += [f'<text x="{tx}" y="{ty+4}" style="{SANS};font-weight:700;font-size:{nome}px" fill="{t["ink"]}">Matheus Bitencourt</text>',
              f'<text x="{tx}" y="{ty+34}" style="{SANS};font-size:16px" fill="{t["sub"]}">Software Engineer | QA &amp; Test Automation</text>']
        bx, by, bw, bh = 16, 100, W - 32, 230
    else:
        o += [f'<text x="{tx}" y="{ty+40}" style="{SANS};font-weight:700;font-size:{nome}px" fill="{t["ink"]}">Matheus Bitencourt</text>',
              f'<text x="{tx}" y="{ty+76}" style="{SANS};font-size:19px" fill="{t["sub"]}">Software Engineer | QA &amp; Test Automation</text>',
              f'<text x="{tx}" y="{ty+110}" style="{SANS};font-size:15px" fill="{t["sub"]}">Bauru, SP · Brasil</text>']
        bx, by, bw, bh = 450, 24, 426, 212
    o.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="8" fill="{t["term"]}" stroke="{t["borda"]}"/>')
    for i, c in enumerate(("#ff5f57", "#febc2e", "#28c840")):
        o.append(f'<circle cx="{bx+18+i*16}" cy="{by+16}" r="5" fill="{c}"/>')
    fs = 13 if cel else 14
    y = by + 50; dy = 28 if cel else 27
    o.append(f'<text x="{bx+16}" y="{y}" style="{FONT};font-size:{fs}px"><tspan fill="{t["prompt"]}">$</tspan><tspan fill="{t["ink"]}"> npx playwright test perfil</tspan></text>')
    for i, l in enumerate(LINHAS):
        y += dy
        o.append(f'<text class="l" style="{FONT};font-size:{fs}px;animation-delay:{.5+i*.45:.2f}s" x="{bx+28}" y="{y}"><tspan fill="{t["ok"]}">✓</tspan><tspan fill="{t["ink"]}"> {l}</tspan></text>')
    y += dy + 6
    o.append(f'<text class="l" style="{FONT};font-size:{fs}px;animation-delay:{.5+len(LINHAS)*.45:.2f}s" x="{bx+16}" y="{y}"><tspan fill="{t["ok"]}" font-weight="700">4 passed</tspan><tspan fill="{t["dim"]}"> (1.8s)</tspan></text>')
    o.append(f'<rect class="c" x="{bx+16}" y="{y+12}" width="8" height="15" fill="{t["dim"]}"/>')
    o.append('</svg>')
    return "\n".join(o) + "\n"
for suf, t in TEMAS.items():
    (dest / f"cabecalho{suf}.svg").write_text(svg(t, False), encoding="utf-8")
    (dest / f"cabecalho-cel{suf}.svg").write_text(svg(t, True), encoding="utf-8")
print("ok")
