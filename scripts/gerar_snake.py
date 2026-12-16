# grafico de contribuicoes vermelho sobre fundo escuro, com a contagem do ano e uma borboleta azul morpho passeando entre os quadradinhos
import re, urllib.request

url = "https://github.com/users/marilluantunes/contributions"
html = urllib.request.urlopen(url).read().decode("utf-8", "ignore")
niveis = [int(n) for n in re.findall(r'data-level="(\d)"', html)]
m = re.search(r'([\d.,]+)\s+contributions?\s+in the last year', html)
total = m.group(1) if m else "?"
semanas = len(niveis) // 7
cores = ["#a8b3bd", "#5c0e1e", "#8c1230", "#c2183f", "#ff5c8a"]
cell, gap, topo = 11, 3, 26
w = semanas * (cell + gap) + 10
h = topo + 7 * (cell + gap) + 8
partes = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">']
partes.append('<style>.c{fill:#8c1230;font-weight:bold}@media (prefers-color-scheme: dark){.c{fill:#e6edf3}}</style>')
partes.append(f'<text class="c" x="5" y="17" font-family="sans-serif" font-size="13">{total} contribuições no último ano</text>')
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
borboleta = (
    '<g><g transform="scale(0.6)">'
    '<g><path d="M-1 -3 L-8 -12 L-15 -11 L-12 -4 L-5 0 Z" fill="#1e5adc"/><path d="M-1 -2.5 L-7.5 -10 L-13 -9.5 L-10.5 -4 L-5 -0.5 Z" fill="#96cdff"/><path d="M-9.5 -8.5 a2.2 2.2 0 1 1 2.2 2.2 a1.1 1.1 0 1 0 -1.1 -1.1" fill="none" stroke="#ffffff" stroke-width="0.7"/><path d="M-1 1 L-10 1 L-13 5 L-10 9 L-13 14 L-6 7 Z" fill="#96cdff"/><animateTransform attributeName="transform" type="scale" values="1 1;0.4 1;1 1" dur="0.7s" repeatCount="indefinite"/></g>'
    '<g><path d="M1 -3 L8 -12 L15 -11 L12 -4 L5 0 Z" fill="#1e5adc"/><path d="M1 -2.5 L7.5 -10 L13 -9.5 L10.5 -4 L5 -0.5 Z" fill="#96cdff"/><path d="M9.5 -8.5 a2.2 2.2 0 1 0 -2.2 2.2 a1.1 1.1 0 1 1 1.1 -1.1" fill="none" stroke="#ffffff" stroke-width="0.7"/><path d="M1 1 L10 1 L13 5 L10 9 L13 14 L6 7 Z" fill="#96cdff"/><animateTransform attributeName="transform" type="scale" values="1 1;0.4 1;1 1" dur="0.7s" repeatCount="indefinite"/></g>'
    '<ellipse cx="0" cy="0" rx="1.3" ry="6" fill="#141428"/><path d="M0 -6 Q -3 -10 -6 -11" stroke="#141428" fill="none" stroke-width="0.8"/><path d="M0 -6 Q 3 -10 6 -11" stroke="#141428" fill="none" stroke-width="0.8"/>'
    '</g>'
    '<animateMotion dur="30s" repeatCount="indefinite"><mpath href="#rota"/></animateMotion>'
    '</g>'
)
partes.append(borboleta)
partes.append("</svg>")
open("assets/snake-lana.svg", "w").write("\n".join(partes))
print("ok", semanas, "semanas, total", total)
