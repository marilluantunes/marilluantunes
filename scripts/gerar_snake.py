# grafico de contribuicoes vermelho sobre fundo escuro, com a contagem do ano e a cobrinha fininha passeando sem comer os quadradinhos
import re, urllib.request

url = "https://github.com/users/marilluantunes/contributions"
html = urllib.request.urlopen(url).read().decode("utf-8", "ignore")
niveis = [int(n) for n in re.findall(r'data-level="(\d)"', html)]
m = re.search(r'([\d.,]+)\s+contributions?\s+in the last year', html)
total = m.group(1) if m else "?"
semanas = len(niveis) // 7
cores = ["#161b22", "#5c0e1e", "#8c1230", "#c2183f", "#ff5c8a"]
cell, gap, topo = 11, 3, 26
w = semanas * (cell + gap) + 10
h = topo + 7 * (cell + gap) + 8
partes = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">']
partes.append(f'<text x="5" y="17" font-family="sans-serif" font-size="13" fill="#e6edf3">{total} contribuições no último ano</text>')
for i, n in enumerate(niveis):
    x = 5 + (i // 7) * (cell + gap)
    y = topo + (i % 7) * (cell + gap)
    partes.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="2" fill="{cores[n]}"/>')
pontos = []
for s in range(0, semanas, 6):
    linha = 1 if (s // 6) % 2 == 0 else 5
    pontos.append((5 + s * (cell + gap) + cell / 2, topo + linha * (cell + gap) + cell / 2))
pontos.append((w - 10, topo + 3 * (cell + gap)))
caminho = "M " + " L ".join(f"{x:.0f} {y:.0f}" for x, y in pontos)
partes.append(f'<path id="rota" d="{caminho}" fill="none"/>')
for k, (r, cor) in enumerate([(4, "#ffd3e0"), (3, "#ffb3c6"), (3, "#ff8fab"), (2, "#ff7d9c"), (2, "#ff5c8a")]):
    partes.append(
        f'<circle r="{r}" fill="{cor}"><animateMotion dur="60s" begin="{-k * 0.3}s" repeatCount="indefinite">'
        f'<mpath href="#rota"/></animateMotion></circle>'
    )
partes.append("</svg>")
open("assets/snake-lana.svg", "w").write("\n".join(partes))
print("ok", semanas, "semanas, total", total)
