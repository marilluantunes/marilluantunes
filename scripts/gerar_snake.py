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
    '<g>'
    '<ellipse cx="-7" cy="-3" rx="7" ry="5" fill="#286ee6"><animateTransform attributeName="transform" type="scale" values="1 1;0.35 1;1 1" dur="0.7s" repeatCount="indefinite"/></ellipse>'
    '<ellipse cx="7" cy="-3" rx="7" ry="5" fill="#286ee6"><animateTransform attributeName="transform" type="scale" values="1 1;0.35 1;1 1" dur="0.7s" repeatCount="indefinite"/></ellipse>'
    '<ellipse cx="-5" cy="4" rx="5" ry="3.5" fill="#5aa0ff"><animateTransform attributeName="transform" type="scale" values="1 1;0.4 1;1 1" dur="0.7s" repeatCount="indefinite"/></ellipse>'
    '<ellipse cx="5" cy="4" rx="5" ry="3.5" fill="#5aa0ff"><animateTransform attributeName="transform" type="scale" values="1 1;0.4 1;1 1" dur="0.7s" repeatCount="indefinite"/></ellipse>'
    '<ellipse cx="0" cy="0" rx="2" ry="6" fill="#0a1432"/>'
    '<path d="M0 -6 Q -4 -11 -7 -12" stroke="#0a1432" fill="none" stroke-width="1.2"/>'
    '<path d="M0 -6 Q 4 -11 7 -12" stroke="#0a1432" fill="none" stroke-width="1.2"/>'
    '<animateMotion dur="50s" repeatCount="indefinite"><mpath href="#rota"/></animateMotion>'
    '</g>'
)
partes.append(borboleta)
partes.append("</svg>")
open("assets/snake-lana.svg", "w").write("\n".join(partes))
print("ok", semanas, "semanas, total", total)
