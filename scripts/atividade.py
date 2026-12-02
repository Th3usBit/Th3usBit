"""Gera assets/atividade*.svg com a atividade pública da conta Th3usBit no GitHub.

    GITHUB_TOKEN=... python scripts/atividade.py

    GITHUB_TOKEN=... python scripts/atividade.py --retrato-privado   (renova dados/linguagens_privadas.json)
    Com LINGUAGENS_TOKEN no ambiente (segredo do workflow), o retrato é renovado sozinho a cada execução.

Só biblioteca padrão. As linguagens somam os repositórios públicos (lidos a cada execução) e um retrato
dos privados em dados/linguagens_privadas.json: só bytes por linguagem, sem nome de repositório nem código.
O GITHUB_TOKEN do workflow não lê repositórios privados: o retrato é renovado com LINGUAGENS_TOKEN (token só de
leitura de metadados) ou à mão. Se o token faltar ou vencer, vale o último retrato e a execução segue.
Demais dados: o calendário de contribuições (o mesmo número que o
perfil mostra para quem não está logado), os e as linguagens dos repositórios públicos.
Gera quatro arquivos: computador e celular, cada um em tema claro e escuro.
"""
import json
import os
import urllib.request
from collections import OrderedDict
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

USUARIO = "Th3usBit"
RAIZ = Path(__file__).resolve().parent.parent
ASSETS = RAIZ / "assets"
RETRATO = RAIZ / "dados" / "linguagens_privadas.json"
MESES = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]
# cores das linguagens iguais às do próprio GitHub (linguist)
COR_LING = {"JavaScript": "#f1e05a", "TypeScript": "#3178c6", "Python": "#3572A5", "CSS": "#663399",
            "HTML": "#e34c26", "Shell": "#89e051", "Batchfile": "#C1F12E", "Rust": "#dea584", "Java": "#b07219",
            "C++": "#f34b7d", "Jupyter Notebook": "#DA5B0B", "PowerShell": "#012456", "PLpgSQL": "#336790"}
TEMAS = {
    "": dict(bg="#f6f8fa", borda="#d1d9e0", num="#1a7f37", txt="#1f2328", mudo="#59636e",
             barra="#2da44e", barra_fraca="#aceebb", grade="#d1d9e0"),
    "-escuro": dict(bg="#151b23", borda="#3d444d", num="#3fb950", txt="#f0f6fc", mudo="#9198a1",
                    barra="#2ea043", barra_fraca="#0e4429", grade="#3d444d"),
}
# marcação e estilo não entram na barra de linguagens
MARCACAO = {"CSS", "HTML", "SCSS", "Less"}
FONTE = '-apple-system,"Segoe UI","Noto Sans",Helvetica,Arial,sans-serif'


def api(url, corpo=None, token=None):
    token = token or os.environ.get("GITHUB_TOKEN", "")
    cab = {"User-Agent": "perfil-atividade", "Accept": "application/vnd.github+json"}
    if token:
        cab["Authorization"] = f"Bearer {token}"
    dados = json.dumps(corpo).encode() if corpo is not None else None
    req = urllib.request.Request(url, data=dados, headers=cab)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def coletar():
    q = """query($u:String!){user(login:$u){
      contributionsCollection{
        contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}"""
    u = api("https://api.github.com/graphql", {"query": q, "variables": {"u": USUARIO}})["data"]["user"]
    cc = u["contributionsCollection"]
    dias = [d for w in cc["contributionCalendar"]["weeks"] for d in w["contributionDays"]]
    por_mes = OrderedDict()
    for d in dias:
        por_mes[d["date"][:7]] = por_mes.get(d["date"][:7], 0) + d["contributionCount"]
    ultimos = list(por_mes.items())[-6:]
    langs = {}
    if RETRATO.exists():
        for ling, n in json.loads(RETRATO.read_text(encoding="utf-8"))["bytes"].items():
            langs[ling] = langs.get(ling, 0) + n
    for repo in api(f"https://api.github.com/users/{USUARIO}/repos?per_page=100&type=owner"):
        if repo["fork"] or repo["private"] or repo["name"] == USUARIO:
            continue
        for ling, n in api(repo["languages_url"]).items():
            if ling in MARCACAO:
                continue
            langs[ling] = langs.get(ling, 0) + n
    total_b = sum(langs.values()) or 1
    top = [(l, n) for l, n in sorted(langs.items(), key=lambda x: -x[1]) if n / total_b >= 0.005][:7]
    return {
        "total": cc["contributionCalendar"]["totalContributions"],
        "dias_ativos": sum(1 for d in dias if d["contributionCount"] > 0),
        "ult30": sum(d["contributionCount"] for d in dias[-30:]),
        "meses": [(MESES[int(m[5:7]) - 1], v) for m, v in ultimos],
        "mes_atual": ultimos[-1][0] == date.today().strftime("%Y-%m"),
        "langs": [(l, n / total_b) for l, n in top] + ([("Outras", 1 - sum(n for _, n in top) / total_b)]
                                                      if 1 - sum(n for _, n in top) / total_b >= 0.005 else []),
        "atualizado": datetime.now(timezone(timedelta(hours=-3))).strftime("%d/%m/%Y"),
    }


def fmt(n):
    return f"{n:,}".replace(",", ".")


def svg(d, t, celular):
    W = 420 if celular else 880
    alt = (f"Atividade no GitHub: {fmt(d['total'])} contribuições no último ano, {d['dias_ativos']} dias com atividade, "
           f"{fmt(d['ult30'])} nos últimos 30 dias; contribuições por mês: " + ", ".join(f"{m} {v}" for m, v in d["meses"])
           + (" (o último mês está em andamento)" if d.get("mes_atual") else ""))
    p = []
    add = p.append
    # números
    nums = [(fmt(d["total"]), "contribuições", "no último ano"), (str(d["dias_ativos"]), "dias ativos", "com contribuições"),
            (fmt(d["ult30"]), "nos últimos", "30 dias")]
    if celular:
        col_w, y_num = W / 3, 58
        for i, (n, r, s) in enumerate(nums):
            cx = col_w * i + col_w / 2
            add(f'<text x="{cx:.0f}" y="{y_num}" font-size="30" font-weight="700" fill="{t["num"]}" text-anchor="middle">{n}</text>')
            add(f'<text x="{cx:.0f}" y="{y_num+22}" font-size="13" font-weight="600" fill="{t["txt"]}" text-anchor="middle">{r}</text>')
            add(f'<text x="{cx:.0f}" y="{y_num+39}" font-size="11" fill="{t["mudo"]}" text-anchor="middle">{s}</text>')
        gx, gy, gw, gh = 24, 150, W - 48, 120
    else:
        for i, (n, r, s) in enumerate(nums):
            y = 64 + i * 66
            add(f'<text x="32" y="{y}" font-size="34" font-weight="700" fill="{t["num"]}">{n}</text>')
            add(f'<text x="{32 + 21 * len(n) + 10}" y="{y-14}" font-size="15" font-weight="600" fill="{t["txt"]}">{r}</text>')
            add(f'<text x="{32 + 21 * len(n) + 10}" y="{y+3}" font-size="13" fill="{t["mudo"]}">{s}</text>')
        add(f'<line x1="300" y1="24" x2="300" y2="216" stroke="{t["grade"]}"/>')
        gx, gy, gw, gh = 336, 44, W - 336 - 32, 150
    # barras por mês
    add(f'<text x="{gx}" y="{gy - 14}" font-size="13" font-weight="600" fill="{t["txt"]}">Contribuições por mês</text>')
    vmax = max(v for _, v in d["meses"]) or 1
    n = len(d["meses"])
    passo = gw / n
    larg = passo * 0.56
    base = gy + gh
    add(f'<line x1="{gx}" y1="{base}" x2="{gx + gw}" y2="{base}" stroke="{t["grade"]}"/>')
    for i, (m, v) in enumerate(d["meses"]):
        h = max(2, (gh - 26) * v / vmax)
        x = gx + passo * i + (passo - larg) / 2
        forte = i == n - 1 or v >= vmax * 0.5
        cor = t["barra"] if forte else t["barra_fraca"]
        contorno = "" if forte else f' stroke="{t["barra"]}" stroke-width="1.5"'
        add(f'<rect x="{x:.1f}" y="{base - h:.1f}" width="{larg:.1f}" height="{h:.1f}" rx="3" fill="{cor}"{contorno}/>')
        add(f'<text x="{x + larg / 2:.1f}" y="{base - h - 6:.1f}" font-size="12" font-weight="600" fill="{t["txt"]}" text-anchor="middle">{v}</text>')
        add(f'<text x="{x + larg / 2:.1f}" y="{base + 17}" font-size="12" fill="{t["mudo"]}" text-anchor="middle">{m}</text>')
        if i == n - 1 and d.get("mes_atual"):
            add(f'<text x="{x + larg / 2:.1f}" y="{base + 30}" font-size="10" fill="{t["mudo"]}" text-anchor="middle">(até agora)</text>')
    # linguagens
    ly = base + 46
    add(f'<text x="{24 if celular else 32}" y="{ly}" font-size="13" font-weight="600" fill="{t["txt"]}">Linguagens de programação nos meus repositórios</text>')
    bx, bw, by = (24 if celular else 32), W - (48 if celular else 64), ly + 12
    add(f'<clipPath id="barra"><rect x="{bx}" y="{by}" width="{bw}" height="10" rx="5"/></clipPath><g clip-path="url(#barra)">')
    x = bx
    for ling, frac in d["langs"]:
        w = bw * frac
        add(f'<rect x="{x:.1f}" y="{by}" width="{w + 0.5:.1f}" height="10" fill="{COR_LING.get(ling, t["mudo"])}"/>')
        x += w
    add("</g>")
    lx, lyy = bx, by + 32
    for ling, frac in d["langs"]:
        rot = f"{ling} {frac * 100:.0f}%".replace(".", ",")
        w_rot = 18 + len(rot) * 7.2
        if lx + w_rot > bx + bw:
            lx, lyy = bx, lyy + 20
        add(f'<circle cx="{lx + 5}" cy="{lyy - 4}" r="5" fill="{COR_LING.get(ling, t["mudo"])}"/>')
        add(f'<text x="{lx + 15}" y="{lyy}" font-size="12" fill="{t["mudo"]}">{rot}</text>')
        lx += w_rot + 14
    H = lyy + 34
    add(f'<text x="{W - (24 if celular else 32)}" y="{H - 12}" font-size="11" fill="{t["mudo"]}" text-anchor="end">'
        f'Atualizado em {d["atualizado"]} · dados da API do GitHub</text>')
    topo = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{alt}">',
            f"<title>{alt}</title>", f"<style>text{{font-family:{FONTE}}}</style>",
            f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="8" fill="{t["bg"]}" stroke="{t["borda"]}" stroke-width="1.5"/>']
    return "\n".join(topo + p + ["</svg>"]) + "\n"


def retrato_privado(token=None):
    """Soma os bytes por linguagem dos repositórios privados (exige token que os enxergue)."""
    total = {}
    for repo in api("https://api.github.com/user/repos?per_page=100&affiliation=owner&visibility=private", token=token):
        if repo["fork"] or repo["owner"]["login"] != USUARIO:
            continue
        for ling, n in api(repo["languages_url"], token=token).items():
            if ling not in MARCACAO:
                total[ling] = total.get(ling, 0) + n
    if not total:
        raise RuntimeError("o token não enxergou nenhum repositório privado")
    RETRATO.parent.mkdir(exist_ok=True)
    RETRATO.write_text(json.dumps({"atualizado": date.today().isoformat(), "bytes": dict(sorted(total.items()))},
                                  ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("retrato privado:", RETRATO, total)


def main():
    import sys
    if "--retrato-privado" in sys.argv:
        retrato_privado()
    elif os.environ.get("LINGUAGENS_TOKEN"):
        try:
            retrato_privado(os.environ["LINGUAGENS_TOKEN"])
        except Exception as e:  # token vencido ou sem acesso: segue com o último retrato
            print(f"AVISO: retrato privado não renovado ({type(e).__name__}: {e}); usando o anterior")
    d = coletar()
    ASSETS.mkdir(exist_ok=True)
    for suf, t in TEMAS.items():
        (ASSETS / f"atividade{suf}.svg").write_text(svg(d, t, False), encoding="utf-8")
        (ASSETS / f"atividade-cel{suf}.svg").write_text(svg(d, t, True), encoding="utf-8")
    print(json.dumps({k: v for k, v in d.items()}, ensure_ascii=False))


if __name__ == "__main__":
    main()
