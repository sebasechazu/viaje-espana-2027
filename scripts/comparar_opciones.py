"""Genera comparacion-opciones.pdf (comparación gráfica de las opciones A y B).

Uso:  pip install matplotlib
      python scripts/comparar_opciones.py comparacion-opciones.pdf

Los números (costos, temperaturas, fechas) están escritos en este archivo y salen de
presupuesto.md y opciones.md: si esos documentos cambian, hay que actualizarlos acá.
Un segundo argumento opcional (prefijo) guarda también cada página como PNG.
"""
import sys, textwrap
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import Rectangle, FancyBboxPatch
from datetime import date, timedelta

OUT = sys.argv[1]
INK, MUTED = "#1f2933", "#6b7785"
REG = [  # nombre, dia ini, dia fin, color
    ("Galicia · Camino", 1, 8, "#2f7d5b"),
    ("País Vasco", 9, 11, "#2b6cb0"),
    ("Cataluña", 12, 16, "#c05621"),
    ("Andalucía", 17, 22, "#b7791f"),
    ("Madrid", 23, 25, "#6b46c1"),
]
A0, B0 = date(2027, 4, 14), date(2027, 9, 15)
MES = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sept", "oct", "nov", "dic"]
SEM = ["lun", "mar", "mié", "jue", "vie", "sáb", "dom"]
fmt = lambda d: f"{d.day} {MES[d.month-1]}"
color_of = lambda n: next(c for _, a, b, c in REG if a <= n <= b)

plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": INK})
pdf = PdfPages(OUT)


def wrap(t, w):
    return "\n".join(textwrap.wrap(t, w))


# ---------------- Página 1: línea de tiempo + tabla ----------------
fig = plt.figure(figsize=(11.69, 8.27))
fig.text(0.04, 0.945, "España 2027 · dos opciones de fecha", fontsize=20, weight="bold")
fig.text(0.04, 0.915, "Misma secuencia de 25 días; cambia la época, el clima y el costo.", fontsize=11, color=MUTED)

ax = fig.add_axes([0.04, 0.50, 0.92, 0.38])
ax.set_xlim(-4.2, 25.2)
ax.set_ylim(-1.9, 3.1)
ax.axis("off")
for row, (y, label, d0) in enumerate([(1.3, "A\nabril–mayo", A0), (-0.3, "B\nsept–oct", B0)]):
    ax.text(-4.0, y + 0.35, label, fontsize=11, weight="bold", va="center")
    for n in range(1, 26):
        ax.add_patch(Rectangle((n - 1 + 0.04, y), 0.92, 0.7, color=color_of(n)))
        ax.text(n - 0.5, y + 0.35, str(n), color="white", ha="center", va="center", fontsize=8.5, weight="bold")
    for n in (1, 8, 11, 17, 25):
        d = d0 + timedelta(days=n - 1)
        ax.text(n - 0.5, y - 0.2, f"{fmt(d)}\n{SEM[d.weekday()]}", ha="center", va="top", fontsize=7, color=MUTED)
for name, a, b, c in REG:
    ax.text((a + b - 1) / 2, 2.35, name, ha="center", fontsize=9, color=c, weight="bold")
    ax.plot([a - 0.9, b - 0.1], [2.15, 2.15], color=c, lw=2)
ax.text(-4.0, -1.55, "Día 1: vuelo desde Argentina · Día 25: vuelo de regreso · Los dos arrancan un miércoles y terminan un sábado.",
        fontsize=8, color=MUTED)

# tabla manual
tab = fig.add_axes([0.04, 0.05, 0.92, 0.41])
tab.set_xlim(0, 100)
tab.set_ylim(0, 100)
tab.axis("off")
cols = [0, 17, 58.5]
rows = [
    ("", "A · 14 abr a 8 may 2027", "B · 15 sept a 9 oct 2027"),
    ("Clima en el Camino", "6–20°C, 8–12 días de lluvia al mes", "11–24°C, menos lluvia (aprox.)"),
    ("Mar en Cataluña", "Frío", "~23–24°C: Salou sirve de playa"),
    ("Costo estimado", "~€5.750 por persona", "~€5.900 por persona"),
    ("Ahorro por mes*", "~€1.265 (5 meses)", "~€650 (10 meses)"),
    ("Se puede cotizar hoy", "Pasaje, vuelos y trenes (Sevilla–Cádiz desde fines de abril)", "Alojamientos y vuelos internos; todavía no el pasaje ni los trenes"),
    ("Riesgos propios", "Frío y lluvia en Galicia", "La Mercè (23–26 sept), ETIAS, Santiago y Bilbao más caros"),
]
h = 100 / len(rows)
for i, r in enumerate(rows):
    y = 100 - (i + 1) * h
    if i == 0:
        tab.add_patch(Rectangle((0, y), 100, h, color="#e8edf2"))
    elif i % 2 == 0:
        tab.add_patch(Rectangle((0, y), 100, h, color="#f6f8fa"))
    for j, t in enumerate(r):
        tab.text(cols[j] + 1, y + h / 2, wrap(t, 24 if j == 0 else 48), va="center", fontsize=9.5,
                 weight="bold" if (i == 0 or j == 0) else "normal")
tab.text(0, -4, "* Total con colchón del 10% dividido por los meses que faltan. Fuentes: presupuesto.md, cotizaciones.md, opciones.md (consultas del 13 nov 2026).",
         fontsize=7.5, color=MUTED)
pdf.savefig(fig); (len(sys.argv) > 2) and fig.savefig(f"{sys.argv[2]}{pdf.get_pagecount()}.png", dpi=80)
plt.close(fig)

# ---------------- Página 2: costos y temperaturas ----------------
fig = plt.figure(figsize=(11.69, 8.27))
fig.text(0.04, 0.945, "Costo y clima", fontsize=20, weight="bold")
fig.text(0.04, 0.915, "Estimaciones por persona; no hay nada reservado.", fontsize=11, color=MUTED)

axc = fig.add_axes([0.07, 0.12, 0.40, 0.72])
rubros = [
    ("Pasajes", 1250, 1250, "#2b6cb0"),
    ("Alojamiento", 2478, 2575, "#c05621"),
    ("Comida y bebida", 915, 915, "#2f7d5b"),
    ("Traslados internos", 650, 680, "#b7791f"),
    ("Entradas, seguro, ETIAS", 410, 410, "#6b46c1"),
    ("Inflación", 41, 64, "#9aa5b1"),
]
base = [0, 0]
for name, a, b, c in rubros:
    axc.bar([0, 1], [a, b], bottom=base, color=c, width=0.55, label=name)
    for k, v in enumerate((a, b)):
        if v > 300:
            axc.text(k, base[k] + v / 2, f"€{v:,}".replace(",", "."), ha="center", va="center", color="white", fontsize=9, weight="bold")
    base = [base[0] + a, base[1] + b]
for k, t in enumerate(("~€5.750", "~€5.900")):
    axc.text(k, base[k] + 90, t, ha="center", fontsize=12, weight="bold")
axc.set_xticks([0, 1])
axc.set_xticklabels(["A · abril–mayo", "B · sept–oct"], fontsize=10)
axc.set_ylim(0, 6900)
axc.set_yticks(range(0, 7000, 1000))
axc.set_yticklabels([f"€{v:,}".replace(",", ".") for v in range(0, 7000, 1000)], fontsize=8, color=MUTED)
axc.legend(loc="upper center", ncol=2, fontsize=8, frameon=False, bbox_to_anchor=(0.5, 1.0))
for s in ("top", "right"):
    axc.spines[s].set_visible(False)
axc.set_title("Costo estimado", loc="left", fontsize=12, weight="bold")

axt = fig.add_axes([0.58, 0.12, 0.37, 0.72])
temps = [  # región, A (min,max) o None, B (min,max)
    ("Camino (Galicia)", (6, 20), (11, 24)),
    ("País Vasco", (10, 18), (14, 23)),
    ("Cataluña", (18, 25), (18, 27)),
    ("Andalucía", (18, 25), (17, 28)),
    ("Madrid", None, (12, 22)),
]
for i, (name, a, b) in enumerate(temps):
    y = len(temps) - 1 - i
    if a:
        axt.barh(y + 0.18, a[1] - a[0], left=a[0], height=0.32, color="#2b6cb0")
        axt.text(a[1] + 0.4, y + 0.18, f"{a[0]}–{a[1]}°", va="center", fontsize=8)
    else:
        axt.text(10, y + 0.18, "sin dato", va="center", fontsize=8, color=MUTED)
    axt.barh(y - 0.18, b[1] - b[0], left=b[0], height=0.32, color="#c05621")
    axt.text(b[1] + 0.4, y - 0.18, f"{b[0]}–{b[1]}°", va="center", fontsize=8)
axt.set_yticks(range(len(temps)))
axt.set_yticklabels([t[0] for t in reversed(temps)], fontsize=9.5)
axt.set_xlim(0, 32)
axt.set_xlabel("°C (mínima a máxima)", fontsize=9, color=MUTED)
axt.tick_params(axis="x", labelsize=8, colors=MUTED)
for s in ("top", "right"):
    axt.spines[s].set_visible(False)
axt.set_title("Temperaturas", loc="left", fontsize=12, weight="bold")
axt.legend(handles=[Rectangle((0, 0), 1, 1, color="#2b6cb0"), Rectangle((0, 0), 1, 1, color="#c05621")],
           labels=["A · abril–mayo", "B · sept–oct (aprox.)"], loc="lower right", bbox_to_anchor=(1.0, 1.02), ncol=2, fontsize=8, frameon=False)
fig.text(0.04, 0.04, "B pierde ~€150 frente a A, pero da el doble de tiempo para ahorrar. Datos de presupuesto.md y opciones.md (13 nov 2026).",
         fontsize=8, color=MUTED)
pdf.savefig(fig); (len(sys.argv) > 2) and fig.savefig(f"{sys.argv[2]}{pdf.get_pagecount()}.png", dpi=80)
plt.close(fig)
pdf.close()
print("ok")
