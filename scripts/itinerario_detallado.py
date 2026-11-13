"""Genera itinerario-detallado.pdf: el itinerario día por día, sin depender de la época.

Uso:  pip install matplotlib
      python scripts/itinerario_detallado.py itinerario-detallado.pdf

Los días están escritos en este archivo y reflejan itinerario.md, destinos/*.md y logistica.md
(que son la fuente): si esos documentos cambian, hay que actualizarlos acá. Las fechas de las
opciones A y B salen de opciones.md. Un segundo argumento opcional (prefijo) guarda cada página como PNG.
"""
import sys
import textwrap
from datetime import date, timedelta

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import Circle, Rectangle

OUT = sys.argv[1]
INK, MUTED, LINE = "#1f2933", "#6b7785", "#d9dee4"
GAL, PV, CAT, AND, MAD = "#2f7d5b", "#2b6cb0", "#c05621", "#b7791f", "#6b46c1"
A0, B0 = date(2027, 4, 14), date(2027, 9, 15)
MES = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sept", "oct", "nov", "dic"]
fmt = lambda d: f"{d.day} {MES[d.month - 1]}"

BLOQUES = [  # nombre, dias, color
    ("Galicia · Camino de Santiago", (1, 8), GAL),
    ("País Vasco", (9, 11), PV),
    ("Cataluña", (12, 16), CAT),
    ("Andalucía", (17, 22), AND),
    ("Madrid · cierre", (23, 25), MAD),
]

# día: (tipo, título, detalle, noche)
D = {
    1: ("VUELO", "Argentina → Madrid-Barajas", "Mendoza → Buenos Aires → Madrid (MAD).", "En el avión"),
    2: ("TREN", "Madrid → Sarria", "Alvia directo desde Chamartín, ~4 h (sale ~13:20). Credencial del peregrino y primer sello. Contratar el Paq Mochila para el carry-on.", "Sarria"),
    3: ("CAMINO", "Etapa 1: Sarria → Portomarín", "~22 km, 5–6 h. Barbadelo, el Kilómetro 100, embalse de Belesar y la entrada a Portomarín por el puente.", "Portomarín"),
    4: ("CAMINO", "Etapa 2: Portomarín → Palas de Rei", "~25 km, ~6 h. Subida constante de ~300 m en la primera mitad. Iglesia de San Nicolás antes de salir.", "Palas de Rei"),
    5: ("CAMINO", "Etapa 3: Palas de Rei → Arzúa", "~29 km, 7–8 h. Parada en Melide para el pulpo á feira; en Arzúa, queso de Arzúa-Ulloa.", "Arzúa"),
    6: ("CAMINO", "Etapa 4: Arzúa → O Pedrouzo", "~19 km, 4,5–5 h. Terreno llano entre eucaliptos y robles; la etapa más tranquila.", "O Pedrouzo"),
    7: ("CAMINO", "Etapa 5: O Pedrouzo → Santiago de Compostela", "~20 km, 4,5–5 h. Monte do Gozo y llegada a la Praza do Obradoiro frente a la Catedral.", "Santiago"),
    8: ("SANTIAGO", "Compostela y casco histórico", "Oficina del Peregrino (registro online previo), casco histórico, Rúa do Franco, Misa del Peregrino. Recogida del carry-on.", "Santiago"),
    9: ("VUELO", "Santiago → Bilbao", "Vuelo de ~1 h 10 min (en las consultas, 2 directos al día).", "Bilbao"),
    10: ("EXCURSIÓN", "San Juan de Gaztelugatxe, Bakio y Bermeo", "Día completo: ermita con 241 escalones, la playa más larga de Bizkaia y el pueblo pesquero de Bermeo. Ticket online si el día es controlado.", "Bilbao"),
    11: ("VUELO", "Bilbao → Barcelona", "Guggenheim y Siete Calles (pintxos), y luego vuelo directo a Barcelona (~1 h 15).", "Barcelona"),
    12: ("CIUDAD", "Barcelona", "Sagrada Familia (entrada online), Barrio Gótico y Passeig de Gràcia.", "Barcelona"),
    13: ("TREN", "Arenys de Mar", "Rodalies R1 desde Plaça Catalunya (~50 min). Visita a Micaela; puerto pesquero y centro histórico. Regreso a Barcelona.", "Barcelona"),
    14: ("TREN", "Barcelona → Tarragona", "Traslado a la Costa Daurada. Visita a Caren; anfiteatro y circo romanos, murallas y El Serrallo.", "Tarragona"),
    15: ("DESCANSO", "Salou", "Día de relax: Passeig Jaume I, Camí de Ronda entre calas y playas de Llevant, Ponent y Capellans.", "Tarragona"),
    16: ("TREN", "Regreso a Barcelona", "Regreso a Barcelona por la mañana y paseo cultural por la ciudad (Rambla, entre otros).", "Barcelona"),
    17: ("VUELO", "Barcelona → Málaga", "Vuelo directo de ~1 h 45 min. Visita a Natalia.", "Málaga"),
    18: ("EXCURSIÓN", "Ronda", "Día completo: Puente Nuevo, Palacio de Mondragón y miradores del Tajo. Bus directo de ~2 h; regreso a Málaga.", "Málaga"),
    19: ("TREN", "Málaga → Sevilla", "AVE de ~2 h. Tarde en Sevilla: Catedral y Giralda, Barrio de Santa Cruz.", "Sevilla"),
    20: ("TREN", "Sevilla → Cádiz", "Mañana en Sevilla (Real Alcázar, Plaza de España). Media Distancia a Cádiz (~1 h 45). Casco antiguo, Catedral y La Caleta.", "Cádiz"),
    21: ("TREN", "Cádiz → Málaga", "Mañana en Cádiz (pescaíto frito en el Mercado Central). Cádiz → Sevilla → Málaga, ~4 h 30 con el trasbordo.", "Málaga"),
    22: ("CIUDAD", "Málaga", "Alcazaba, Gibralfaro, Museo Picasso, Muelle Uno y espetos en la playa de La Malagueta.", "Málaga"),
    23: ("TREN", "Málaga → Madrid", "AVE o Iryo de ~2 h 30 min.", "Madrid"),
    24: ("CIUDAD", "Madrid", "Parque del Retiro, Gran Vía y últimas compras. Opcionales: Prado, Reina Sofía, Plaza Mayor, Templo de Debod.", "Madrid"),
    25: ("VUELO", "Madrid → Buenos Aires → Mendoza", "Vuelo de regreso desde Madrid-Barajas.", "—"),
}
NOCHES = [("Sarria", 1, GAL), ("Portomarín", 1, GAL), ("Palas de Rei", 1, GAL), ("Arzúa", 1, GAL),
          ("O Pedrouzo", 1, GAL), ("Santiago", 2, GAL), ("Bilbao", 2, PV), ("Barcelona", 4, CAT),
          ("Tarragona", 2, CAT), ("Málaga", 4, AND), ("Sevilla", 1, AND), ("Cádiz", 1, AND), ("Madrid", 2, MAD)]

plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": INK})
pdf = PdfPages(OUT)
PAGE = [0]


def color_of(n):
    return next(c for _, (a, b), c in BLOQUES if a <= n <= b)


def wrap(t, w):
    return "\n".join(textwrap.wrap(t, w))


def new_page(title, sub):
    fig = plt.figure(figsize=(8.27, 11.69))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 141.4)
    ax.axis("off")
    ax.text(6, 134, title, fontsize=17, weight="bold", va="center")
    ax.text(6, 129.8, sub, fontsize=9, color=MUTED, va="center")
    return fig, ax


def close_page(fig, ax):
    PAGE[0] += 1
    ax.text(6, 4, "Opción A: 14 abr–8 may 2027 · Opción B: 15 sept–9 oct 2027 · Fuente: itinerario.md y destinos/",
            fontsize=6.8, color=MUTED, va="center")
    ax.text(94, 4, str(PAGE[0]), fontsize=7, color=MUTED, ha="right", va="center")
    pdf.savefig(fig)
    if len(sys.argv) > 2:
        fig.savefig(f"{sys.argv[2]}{PAGE[0]}.png", dpi=80)
    plt.close(fig)


def day_rows(ax, days, y_top, row_h):
    y = y_top
    for n in days:
        tipo, titulo, detalle, noche = D[n]
        c = color_of(n)
        ax.add_patch(Rectangle((6, y - row_h + 1), 88, row_h - 1.4, color="#f6f8fa", lw=0))
        ax.add_patch(Rectangle((6, y - row_h + 1), 0.9, row_h - 1.4, color=c, lw=0))
        ax.add_patch(Circle((12.5, y - 3.6), 2.2, color=c, lw=0))
        ax.text(12.5, y - 3.6, str(n), color="white", ha="center", va="center", fontsize=9.5, weight="bold")
        ax.text(12.5, y - 7.0, f"A {fmt(A0 + timedelta(days=n - 1))}", fontsize=6.2, color=MUTED, ha="center", va="center")
        ax.text(12.5, y - 8.6, f"B {fmt(B0 + timedelta(days=n - 1))}", fontsize=6.2, color=MUTED, ha="center", va="center")
        ax.text(18, y - 2.6, titulo, fontsize=9.6, weight="bold", va="center")
        ax.text(18, y - 4.5, tipo, fontsize=6.3, color=c, weight="bold", va="center")
        ax.text(18, y - 7.9, wrap(detalle, 70), fontsize=7.8, va="center", linespacing=1.35)
        ax.text(77, y - 2.6, "NOCHE", fontsize=6.3, color=MUTED, weight="bold", va="center")
        ax.text(77, y - 5.3, wrap(noche, 20), fontsize=8.8, weight="bold", va="center")
        y -= row_h


# ---------- Página 1: resumen ----------
fig, ax = new_page("España 2027 · itinerario detallado", "25 días · 23 noches · la misma secuencia vale para cualquier ventana de fecha")
x = 6
for nombre, (a, b), c in BLOQUES:
    w = 88 * (b - a + 1) / 25
    ax.add_patch(Rectangle((x, 114), w - 0.4, 9, color=c, lw=0))
    ax.text(x + (w - 0.4) / 2, 120.3, f"Días {a}–{b}", color="white", ha="center", va="center", fontsize=7.5, weight="bold")
    ax.text(x + (w - 0.4) / 2, 116.8, nombre.split(" · ")[0], color="white", ha="center", va="center", fontsize=7, weight="bold")
    x += w
ax.text(6, 109.5, "Noches por lugar", fontsize=11, weight="bold", va="center")
bx, scale, by = 25, 12.5, 104.5
for nombre, k, c in NOCHES:
    ax.text(23.5, by, nombre, fontsize=8, ha="right", va="center")
    ax.add_patch(Rectangle((bx, by - 1.3), k * scale, 2.6, color=c, lw=0))
    ax.text(bx + k * scale + 1.2, by, f"{k}", fontsize=8, weight="bold", va="center")
    by -= 4.0
ax.text(6, by - 1, "Traslados", fontsize=11, weight="bold", va="center")
trasl = [("1", "Vuelo internacional EZE → MAD"), ("2", "Alvia Madrid → Sarria, ~4 h 12"), ("9", "Vuelo Santiago → Bilbao, ~1 h 10"),
         ("11", "Vuelo Bilbao → Barcelona, ~1 h 15"), ("13", "Rodalies R1 a Arenys de Mar, ~50 min"), ("14", "Rodalies a Tarragona"),
         ("17", "Vuelo Barcelona → Málaga, ~1 h 45"), ("18", "Bus a Ronda, ~2 h"), ("19", "AVE Málaga → Sevilla, ~2 h"),
         ("20", "Media Distancia Sevilla → Cádiz, ~1 h 45"), ("21", "Cádiz → Sevilla → Málaga, ~4 h 30"),
         ("23", "AVE / Iryo Málaga → Madrid, ~2 h 30"), ("25", "Vuelo de regreso MAD → EZE")]
ty = by - 5.5
for i, (dia, txt) in enumerate(trasl):
    col, row = divmod(i, 7)
    xx = 6 + col * 46
    yy = ty - row * 3.9
    ax.add_patch(Circle((xx + 1.7, yy), 1.5, color=color_of(int(dia)), lw=0))
    ax.text(xx + 1.7, yy, dia, color="white", ha="center", va="center", fontsize=6.3, weight="bold")
    ax.text(xx + 4.5, yy, txt, fontsize=7.8, va="center")
ky = ty - 7 * 3.9 - 1
ax.text(6, ky, "Conocidos en ruta", fontsize=11, weight="bold", va="center")
ax.text(6, ky - 4.5, "Visitas, no alojamiento: Micaela en Arenys de Mar (Día 13), Caren en Tarragona (Día 14) y Natalia en Málaga (Día 17).",
        fontsize=8, va="center")
close_page(fig, ax)

# ---------- Páginas 2-4: detalle ----------
for titulo, sub, bloques in [
    ("Galicia · Camino de Santiago", "Días 1–8 · 7 noches · Compostela en la Oficina del Peregrino", [(1, 8)]),
    ("País Vasco y Cataluña", "Días 9–16 · Bilbao 2 noches, Barcelona 4, Tarragona 2", [(9, 16)]),
    ("Andalucía y Madrid", "Días 17–25 · Málaga 4 noches, Sevilla 1, Cádiz 1, Madrid 2", [(17, 25)]),
]:
    fig, ax = new_page(titulo, sub)
    a, b = bloques[0]
    day_rows(ax, range(a, b + 1), 125, 12.2 if b - a + 1 <= 8 else 11.4)
    close_page(fig, ax)

pdf.close()
print("ok")
