# Gera assets/cabecalho*.svg (claro/escuro, computador/celular). Uso: python scripts/cabecalho.py assets
# Ao mudar um texto aqui, mude também o alt do cabeçalho no README.md.
import sys, pathlib
dest = pathlib.Path(sys.argv[1])
NOME, CARGO = "Matheus Bitencourt", "Software Engineer | QA & Test Automation"
TECS, LOCAL = "Java · TypeScript · Playwright", "Bauru, SP · Brasil"
# nome, o que é, cor do projeto, cor do texto
PROJETOS = [("Calorama", "Bolsa brasileira", "#966400", "#ffffff"),
            ("Rumo ao Júnior", "Estudo para devs", "#2568bf", "#ffffff"),
            ("Orbis", "Economia global", "#0b3f82", "#ffffff"),
            ("Curva", "Tesouro Direto", "#ad3f1c", "#ffffff"),
            ("Fluxo", "Finanças pessoais", "#047a52", "#ffffff")]
DESC = (f"{NOME}, {CARGO}. {TECS}. {LOCAL}. Projetos: "
        + "; ".join(f"{n}, {q.lower().replace('tesouro direto', 'Tesouro Direto')}" for n, q, _, _ in PROJETOS) + ".")
TEMAS = {"": dict(ink="#1f2328", sub="#59636e"), "-escuro": dict(ink="#f0f6fc", sub="#9198a1")}
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
# x, y, largura e altura de cada bloco, na ordem de PROJETOS
GRADE = [(0, 0, 246, 132), (250, 0, 298, 64), (250, 68, 298, 64), (552, 0, 298, 64), (552, 68, 298, 64)]
GRADE_CEL = [(0, 0, 408, 72), (0, 76, 202, 64), (206, 76, 202, 64), (0, 144, 202, 64), (206, 144, 202, 64)]


def esc(s):
    return s.replace("&", "&amp;")


def svg(suf, cel):
    t = TEMAS[suf]
    W, H = (408, 352) if cel else (850, 288)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">',
         f'<title id="t">{esc(NOME)}, {esc(CARGO)}</title>', f'<desc id="d">{esc(DESC)}</desc>',
         f'<style>text{{font-family:{SANS}}}</style>']

    def texto(x, y, s, tam, cor, peso=400):
        o.append(f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{tam}" font-weight="{peso}" fill="{cor}">{esc(s)}</text>')

    meio = W / 2
    texto(meio, 34 if cel else 40, NOME, 36 if cel else 42, t["ink"], 700)
    texto(meio, 66 if cel else 76, CARGO, 19, t["ink"], 600)
    texto(meio, 94 if cel else 105, TECS, 16, t["sub"])
    texto(meio, 118 if cel else 130, LOCAL, 16, t["sub"])
    by = 144 if cel else 156
    for (nome, oque, cor, tinta), (x, y, w, h) in zip(PROJETOS, GRADE_CEL if cel else GRADE):
        o.append(f'<rect x="{x}" y="{by+y}" width="{w}" height="{h}" fill="{cor}"/>')
        cx, cy = x + w / 2, by + y + h / 2
        texto(cx, cy - 2, nome, 24 if nome == PROJETOS[0][0] else 19, tinta, 700)
        texto(cx, cy + 20, oque, 15, tinta)
    return "\n".join(o + ["</svg>"]) + "\n"


for suf in TEMAS:
    (dest / f"cabecalho{suf}.svg").write_text(svg(suf, False), encoding="utf-8", newline="\n")
    (dest / f"cabecalho-cel{suf}.svg").write_text(svg(suf, True), encoding="utf-8", newline="\n")
print("ok\nalt do README:", DESC)
