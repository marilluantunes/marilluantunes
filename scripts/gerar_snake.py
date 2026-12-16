# gera a cobrinha vinho fininha que passeia sobre o grafico sem comer os quadradinhos
import re, urllib.request

url = "https://github.com/users/marilluantunes/contributions"
html = urllib.request.urlopen(url).read().decode("utf-8", "ignore")
niveis = [int(n) for n in re.findall(r'data-level="(\d)"', html)]
semanas = len(niveis) // 7
cores = ["#f5eee6", "#e3b7c2", "#d88aa0", "#c2183f", "#7a1030"]
cell, gap = 11, 3
w = semanas * (cell + gap) + 10
h = 7 * (cell + gap) + 10
partes = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">']
for i, n in enumerate(niveis):
    x = 5 + (i // 7) * (cell + gap)
    y = 5 + (i % 7) * (cell + gap)
    partes.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="2" fill="{cores[n]}"/>')
# caminho da cobrinha: passeia pelas linhas sem apagar nada
pontos = []
for s in range(0, semanas, 6):
    linha = 1 if (s // 6) % 2 == 0 else 5
    pontos.append((5 + s * (cell + gap) + cell / 2, 5 + linha * (cell + gap) + cell / 2))
pontos.append((w - 10, h / 2))
caminho = "M " + " L ".join(f"{x:.0f} {y:.0f}" for x, y in pontos)
partes.append(f'<path id="rota" d="{caminho}" fill="none"/>')
for k, (r, cor) in enumerate([(4, "#7a1030"), (3, "#6d0e2b"), (3, "#5f0c25"), (2, "#520a20"), (2, "#45081a")]):
    partes.append(
        f'<circle r="{r}" fill="{cor}"><animateMotion dur="60s" begin="{-k * 0.3}s" repeatCount="indefinite">'
        f'<mpath href="#rota"/></animateMotion></circle>'
    )
partes.append("</svg>")
open("assets/snake-lana.svg", "w").write("\n".join(partes))
print("ok", semanas, "semanas")
