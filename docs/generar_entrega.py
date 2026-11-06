# -*- coding: utf-8 -*-
"""Genera la entrega: Modelo lógico + Teoría del cambio del proyecto de
gestión inteligente del agua en el campus UAB.
Produce un .pptx y un .docx, siguiendo la estructura de la diapositiva de
referencia "3. Evaluacion de impacto A2 - Modelo logico y teoria del cambio
de la universidad" (Prof. Dario Cottafava)."""

import os
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_PPTX = os.path.join(HERE, "Teoria_del_cambio_UAB_agua.pptx")
OUT_DOCX = os.path.join(HERE, "Teoria_del_cambio_UAB_agua.docx")

# ---- Paleta (tema agua) ----
DARK   = RGBColor(0x12, 0x3B, 0x44)   # texto oscuro
TEAL   = RGBColor(0x1F, 0x6F, 0x78)   # primario
BLUE   = RGBColor(0x2E, 0x7D, 0xA1)   # azul
LIGHT  = RGBColor(0xE8, 0xF1, 0xF2)   # fondo claro
LIGHT2 = RGBColor(0xCF, 0xE8, 0xEA)   # fondo intermedio
ORANGE = RGBColor(0xE8, 0x8A, 0x3C)   # acento impacto
WHITE  = RGBColor(0xFF, 0xFF, 0xFF)
GREY   = RGBColor(0x55, 0x66, 0x6B)

AUTHORS = "Shengxuan Ling · Miquel Pau Yon · Albert Navarro · Arnau París"

# =====================================================================
# Contenido reutilizado en ambos formatos
# =====================================================================

BLOQUES = {
    "Inputs (recursos)": [
        "Equipo: 4 miembros con roles definidos (coordinación, análisis, sensores, web).",
        "Tiempo: cronograma del proyecto hasta diciembre de 2026.",
        "Presupuesto: componentes del prototipo (objetivo ≤150 €).",
        "Datos: histórico de consumo de la UAB (≥12 meses) + entrevista a servicios UAB.",
        "Hardware: caudalímetros, sensores de presión, humedad de suelo, placa Arduino/Raspberry.",
        "Software: HTML/CSS, Python y librerías de tratamiento de datos.",
        "Acceso al campus: puntos de medición (baños, fuentes, zonas verdes, cafeterías).",
    ],
    "Actividades": [
        "A. Mapear consumo por zona y entrevistar servicios UAB.",
        "B. Recopilar dataset histórico de consumo.",
        "C. Definir KPIs y umbrales de anomalía.",
        "D–H. Diseñar, montar y programar el sistema de sensores; lectura/filtrado; detección de fugas; ensamblar y documentar el prototipo.",
        "I–L. Diseñar, maquetar (HTML/CSS) y visualizar la web; integrar datos del prototipo.",
        "M. Revisar, corregir y publicar.",
        "N. Redactar la memoria del proyecto.",
        "O. Campaña de concienciación (consejos y retos).",
        "P. Presentación final y entrega.",
    ],
    "Outputs (productos)": [
        "Mapa de consumo por zona del campus.",
        "Dataset histórico normalizado y documentado.",
        "5 KPIs definidos (consumo por zona/franja, fugas, caudal, riego, ahorro) + umbrales.",
        "Prototipo funcional: captura datos de ≥1 sensor y alerta ≥1 anomalía/fuga.",
        "Web publicada (5 secciones, ≥1 visualización de consumo).",
        "Memoria del proyecto (objetivos, metodología, resultados, fuentes).",
        "Campaña de consejos y retos de ahorro.",
    ],
    "Outcomes (resultados)": [
        "Gestores UAB: monitorizan en tiempo real y deciden con datos; reparan fugas detectadas.",
        "Comunidad universitaria: conoce su consumo real y adopta hábitos responsables.",
        "Servicios UAB: adoptan el piloto como apoyo a la gestión del agua.",
        "Equipo del proyecto: adquiere capacidades técnicas (sensores, datos, web).",
    ],
    "Impacto": [
        "Reducción sostenida del consumo de agua del campus UAB.",
        "Campus más sostenible: ODS 6 (agua limpia y saneamiento), ODS 11 (ciudades sostenibles), ODS 12 (consumo responsable), ODS 4 (educación).",
        "Cultura de uso responsable del agua a largo plazo.",
    ],
}

NOTA_MODELO = (
    "Retroalimentación: los datos visibles generan más reportes de fugas → más ahorro → "
    "mejor reputación del campus → más apoyo a la iniciativa → más sensores y datos.\n"
    "Supuestos: adopción por los gestores; participación de estudiantes; fiabilidad del "
    "prototipo; disponibilidad de datos; continuidad tras el piloto.\n"
    "Contexto: el modelo de \"universidad cívica\" decide qué flechas se activan y cuáles se miden."
)

PRINCIPIOS = [
    ("1. Muchos a muchos",
     "Varias actividades alimentan un mismo output y varios outputs contribuyen a un mismo "
     "outcome. No existe una única cadena causal: hay rutas múltiples."),
    ("2. Actores destinatarios y socios",
     "Gestores, estudiantes y servicios UAB también aportan inputs (datos locales, validación, "
     "adopción). No son solo receptores."),
    ("3. Contribución, no atribución",
     "El ahorro de agua es compartido con otros actores. Se evalúa con análisis de contribución "
     "(Mayne, 2012), no de atribución exclusiva."),
    ("4. Bucles de retroalimentación",
     "El impacto vuelve como reputación, apoyo institucional y nuevos datos. Es un sistema "
     "complejo, con efectos no lineales."),
]
PREGUNTA_GUIA_1 = ("¿Qué flechas del modelo lógico no aparecerían si la universidad no abriera "
                   "sus datos de consumo a la comunidad?")

TOC = {
    "impacto": ("Impacto (largo plazo)",
                "Campus UAB sostenible y con cultura de uso responsable del agua. "
                "ODS 6 · 11 · 12 · 4."),
    "outcomes_finales": [
        ("Gestores UAB", "Gestión basada en evidencia y fugas reducidas."),
        ("Comunidad universitaria", "Conciencia y hábitos responsables del agua."),
        ("Servicios UAB", "Adopción del piloto como apoyo a la gestión."),
    ],
    "supuestos": [
        "S1 Los gestores quieren y pueden usar los datos para actuar.",
        "S2 Los estudiantes acceden a la web y cambian hábitos.",
        "S3 El prototipo es fiable y detecta anomalías reales.",
        "S4 Los datos históricos son accesibles y representativos.",
        "S5 La universidad mantiene el interés tras el piloto.",
    ],
    "outcomes_intermedios": [
        "Web con datos visibles y comprensibles para no expertos.",
        "Prototipo que demuestra la detección de fugas.",
        "Capacidades técnicas adquiridas por el equipo.",
        "Evidencia de ahorro potencial documentada.",
    ],
    "intervenciones": [
        ("Sensores y prototipo (D–H)", "Medir caudal/presión y detectar fugas."),
        ("Web y visualización (I–L)", "Mostrar los datos de forma clara."),
        ("Análisis y KPIs (A–C, N)", "Definir, documentar y justificar indicadores."),
        ("Concienciación (O)", "Campaña de consejos y retos de ahorro."),
    ],
}
BUCLE = ("Bucle de refuerzo (R): datos visibles → conciencia → reportes de fugas → ahorro → "
         "reputación → apoyo → más sensores y datos.")
LEYENDA_TOC = ('Se construye de arriba abajo (mapeo hacia atrás) y se lee de abajo arriba '
               '(lógica "para que…"). Color = bloque de la teoría del cambio.')

INDICADORES = [
    ("Inputs", "Presupuesto de componentes del prototipo", "≤150 €", "Dic 2026"),
    ("Inputs", "Roles de equipo asignados", "4 / 4", "Oct 2026"),
    ("Inputs", "Entrevistas a servicios UAB", "≥1", "Oct 2026"),
    ("Inputs", "Dataset histórico de consumo recopilado", "≥12 meses", "Nov 2026"),
    ("Outputs", "Zonas principales del campus mapeadas", "100%", "Nov 2026"),
    ("Outputs", "KPIs y umbrales definidos", "5", "Nov 2026"),
    ("Outputs", "Fugas/anomalías detectadas por el prototipo", "≥1", "Nov 2026"),
    ("Outputs", "Web publicada con ≥1 visualización", "1 web", "Dic 2026"),
    ("Outcomes", "Visitas a la web de consumo", "≥500", "3 meses post-lanzamiento"),
    ("Outcomes", "Estudiantes que conocen su consumo real", "+30 pp", "Encuesta pre/post"),
    ("Outcomes", "Fugas reparadas gracias al sistema", "≥3", "Fase piloto"),
    ("Outcomes", "Consumo fuera de horario / riego excesivo", "−15%", "Fase piloto"),
    ("Impacto", "Consumo total de agua del campus", "−10% a −15%", "12 meses tras despliegue"),
    ("Impacto", "Contribución a los ODS (6/11/12/4)", "Documentada", "Informe final"),
    ("Impacto", "Cambio de comportamiento sostenible", "Seguimiento", "A 2 años"),
]
GOODHART = ("Cuidado con la ley de Goodhart: cuando un indicador se convierte en objetivo, "
            "deja de ser un buen indicador. Combinad métricas con narrativas de impacto.")

CIERRE = ("Entregable: modelo lógico + teoría del cambio del proyecto (diagrama en PowerPoint o "
          "documento Word), siguiendo el ejemplo de la universidad.")
PREGUNTA_GUIA_2 = "¿Qué actor (gestores, estudiantes, servicios UAB) ha quedado fuera de vuestra ToC?"

# =====================================================================
# PPTX
# =====================================================================

def _set_bg(slide, color):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color

def _box(slide, l, t, w, h, fill=None, line=None, shape=MSO_SHAPE.RECTANGLE):
    sp = slide.shapes.add_shape(shape, Inches(l), Inches(t), Inches(w), Inches(h))
    if fill is None:
        sp.fill.background()
    else:
        sp.fill.solid(); sp.fill.fore_color.rgb = fill
    if line is None:
        sp.line.fill.background()
    else:
        sp.line.color.rgb = line; sp.line.width = Pt(1)
    sp.shadow.inherit = False
    return sp

def _text(sp, runs, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, space_after=4):
    """runs: lista de (texto, tamaño, negrita, color) o lista de párrafos."""
    tf = sp.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = Inches(0.08); tf.margin_right = Inches(0.08)
    tf.margin_top = Inches(0.05); tf.margin_bottom = Inches(0.05)
    first = True
    for item in runs:
        if isinstance(item, tuple):
            items = [item]
        else:
            items = item
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.alignment = align
        p.space_after = Pt(space_after)
        for (txt, size, bold, color) in items:
            r = p.add_run(); r.text = txt
            r.font.size = Pt(size); r.font.bold = bold
            r.font.color.rgb = color; r.font.name = "Calibri"
    return sp

def _title_bar(slide, text, sub=None):
    _box(slide, 0, 0, 13.333, 1.0, fill=TEAL)
    sp = _box(slide, 0.3, 0.12, 12.7, 0.8, fill=None)
    _text(sp, [(text, 26, True, WHITE)], anchor=MSO_ANCHOR.MIDDLE)
    if sub:
        sp2 = _box(slide, 0.3, 0.78, 12.7, 0.22, fill=None)
        _text(sp2, [(sub, 12, False, LIGHT2)])

def build_pptx():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # ---- Portada ----
    s = prs.slides.add_slide(blank)
    _set_bg(s, DARK)
    _box(s, 0, 2.4, 13.333, 0.12, fill=ORANGE)
    sp = _box(s, 0.8, 1.1, 11.7, 1.3, fill=None)
    _text(sp, [("Gestión inteligente del agua en el campus UAB", 34, True, WHITE),
               ("Modelo lógico y teoría del cambio", 22, False, LIGHT2)],
          anchor=MSO_ANCHOR.MIDDLE)
    sp2 = _box(s, 0.8, 3.6, 11.7, 1.5, fill=None)
    _text(sp2, [("Grado en Gestión de Ciudades Inteligentes y Sostenibles (UAB) · 2º curso", 14, False, LIGHT2),
                ("Asignatura: Gestión de Proyectos — Entrega 8 de noviembre de 2026", 14, False, LIGHT2),
                (AUTHORS, 14, True, WHITE)], space_after=8)
    sp3 = _box(s, 0.8, 6.6, 11.7, 0.4, fill=None)
    _text(sp3, [("Referencia: \"3. Evaluación de impacto A2 — Modelo lógico y teoría del cambio de la universidad\" (Prof. Dario Cottafava)", 10, False, GREY)])

    # ---- Índice ----
    s = prs.slides.add_slide(blank); _set_bg(s, WHITE)
    _title_bar(s, "Índice")
    items = [
        ("1", "Modelo lógico del proyecto", "Inputs → actividades → outputs → outcomes → impacto"),
        ("2", "Cómo leer el modelo", "Una red, no una cadena: lectura del diagrama"),
        ("3", "Teoría del cambio", "Mapeo hacia atrás, supuestos y bucles de retroalimentación"),
        ("4", "Indicadores por nivel", "Output · Outcome · Impacto (metas y horizonte)"),
        ("5", "Cierre", "Entregable y pregunta guía"),
    ]
    for i, (n, t, d) in enumerate(items):
        y = 1.3 + i * 1.05
        _box(s, 0.6, y, 0.8, 0.8, fill=TEAL, shape=MSO_SHAPE.OVAL)
        sp = _box(s, 0.6, y, 0.8, 0.8, fill=None)
        _text(sp, [(n, 26, True, WHITE)], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        sp2 = _box(s, 1.7, y, 11.0, 0.8, fill=LIGHT)
        _text(sp2, [(t + "  —  ", 18, True, DARK), (d, 13, False, GREY)], anchor=MSO_ANCHOR.MIDDLE)

    # ---- Modelo lógico (tabla 5 columnas) ----
    s = prs.slides.add_slide(blank); _set_bg(s, WHITE)
    _title_bar(s, "1. Modelo lógico del proyecto",
               "Una red causal: inputs → actividades → outputs → outcomes → impacto")
    cols = list(BLOQUES.keys())
    nrows = max(len(BLOQUES[c]) for c in cols) + 1
    left, top, width, height = 0.35, 1.25, 12.63, 4.05
    gtbl = s.shapes.add_table(nrows, 5, Inches(left), Inches(top), Inches(width), Inches(height)).table
    gtbl.columns[0].width = Inches(2.45)
    for c in range(1, 5):
        gtbl.columns[c].width = Inches((width - 2.45) / 4)
    # cabecera
    heads = ["Inputs (recursos)", "Actividades", "Outputs (productos)", "Outcomes (resultados)", "Impacto"]
    hcolors = [BLUE, BLUE, BLUE, BLUE, ORANGE]
    for c, (h, col) in enumerate(zip(heads, hcolors)):
        cell = gtbl.cell(0, c)
        cell.fill.solid(); cell.fill.fore_color.rgb = col
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        _text(cell, [(h, 12, True, WHITE)], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    # cuerpo
    for c, col in enumerate(cols):
        items = BLOQUES[col]
        for r in range(len(items)):
            cell = gtbl.cell(r + 1, c)
            cell.fill.solid(); cell.fill.fore_color.rgb = LIGHT if r % 2 == 0 else LIGHT2
            cell.vertical_anchor = MSO_ANCHOR.TOP
            _text(cell, [(("• " if c > 0 else "") + items[r], 9.5, False, DARK)])
    # nota
    sp = _box(s, 0.35, 5.45, 12.63, 1.7, fill=DARK)
    _text(sp, [("Retroalimentación · Supuestos · Contexto", 13, True, ORANGE),
               (NOTA_MODELO, 11, False, LIGHT2)], space_after=4)

    # ---- Cómo leer ----
    s = prs.slides.add_slide(blank); _set_bg(s, WHITE)
    _title_bar(s, "2. Cómo leer el modelo: una red, no una cadena")
    for i, (t, d) in enumerate(PRINCIPIOS):
        y = 1.3 + i * 1.25
        _box(s, 0.6, y, 0.18, 1.05, fill=TEAL)
        sp = _box(s, 0.95, y, 11.7, 1.05, fill=LIGHT)
        _text(sp, [(t, 16, True, TEAL), (d, 12, False, DARK)], anchor=MSO_ANCHOR.MIDDLE, space_after=3)
    sp = _box(s, 0.6, 6.4, 12.1, 0.7, fill=ORANGE)
    _text(sp, [("Pregunta guía: " + PREGUNTA_GUIA_1, 13, True, WHITE)], anchor=MSO_ANCHOR.MIDDLE)

    # ---- Teoría del cambio (diagrama vertical) ----
    s = prs.slides.add_slide(blank); _set_bg(s, WHITE)
    _title_bar(s, "3. Teoría del cambio (mapeo hacia atrás)")
    # Impacto (arriba)
    _box(s, 4.4, 1.2, 4.5, 0.7, fill=ORANGE)
    sp = _box(s, 4.4, 1.2, 4.5, 0.7, fill=None)
    _text(sp, [("IMPACTO (largo plazo)", 14, True, WHITE)], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    sp = _box(s, 3.0, 1.95, 7.3, 0.55, fill=LIGHT2)
    _text(sp, [(TOC["impacto"][1], 11, False, DARK)], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    # Outcomes finales (fila de 3)
    y = 2.75
    for i, (actor, txt) in enumerate(TOC["outcomes_finales"]):
        x = 0.6 + i * 4.15
        _box(s, x, y, 3.9, 0.95, fill=BLUE)
        sp = _box(s, x, y, 3.9, 0.95, fill=None)
        _text(sp, [(actor, 12, True, WHITE), (txt, 10, False, WHITE)], anchor=MSO_ANCHOR.MIDDLE, space_after=2)
    # Outcomes intermedios
    y = 3.95
    _box(s, 0.6, y, 12.1, 0.7, fill=LIGHT)
    _text(s.shapes[-1], [("Outcomes intermedios / precondiciones:  ", 11, True, TEAL)] +
          [(" · ".join(TOC["outcomes_intermedios"]), 10, False, DARK)], anchor=MSO_ANCHOR.MIDDLE)
    # Intervenciones (fila de 4)
    y = 4.85
    for i, (name, txt) in enumerate(TOC["intervenciones"]):
        x = 0.6 + i * 3.07
        _box(s, x, y, 2.9, 0.95, fill=TEAL)
        sp = _box(s, x, y, 2.9, 0.95, fill=None)
        _text(sp, [(name, 11, True, WHITE), (txt, 9, False, WHITE)], anchor=MSO_ANCHOR.MIDDLE, space_after=2)
    # Supuestos + bucle (lateral inferior)
    sp = _box(s, 0.6, 5.95, 7.3, 1.25, fill=DARK)
    _text(sp, [("Supuestos (S1–S5)", 12, True, ORANGE)] +
          [(sx, 10, False, LIGHT2) for sx in TOC["supuestos"]], space_after=1)
    sp = _box(s, 8.1, 5.95, 4.6, 1.25, fill=LIGHT2)
    _text(sp, [("Bucle de refuerzo (R)", 12, True, TEAL), (BUCLE, 10, False, DARK)], space_after=3)
    sp = _box(s, 0.6, 7.2, 12.1, 0.25, fill=None)
    _text(sp, [(LEYENDA_TOC, 9, False, GREY)])

    # ---- Indicadores ----
    s = prs.slides.add_slide(blank); _set_bg(s, WHITE)
    _title_bar(s, "4. Indicadores por nivel (borrador)")
    nrows = len(INDICADORES) + 1
    gtbl = s.shapes.add_table(nrows, 4, Inches(0.35), Inches(1.2), Inches(12.63), Inches(4.6)).table
    widths = [2.4, 6.3, 2.4, 1.53]
    for c, w in enumerate(widths):
        gtbl.columns[c].width = Inches(w)
    for c, h in enumerate(["Nivel", "Indicador", "Meta", "Horizonte"]):
        cell = gtbl.cell(0, c); cell.fill.solid(); cell.fill.fore_color.rgb = TEAL
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        _text(cell, [(h, 12, True, WHITE)], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    lvlcolor = {"Inputs": BLUE, "Outputs": BLUE, "Outcomes": TEAL, "Impacto": ORANGE}
    for r, (niv, ind, meta, hor) in enumerate(INDICADORES):
        row = r + 1
        vals = [niv, ind, meta, hor]
        for c, v in enumerate(vals):
            cell = gtbl.cell(row, c)
            cell.fill.solid(); cell.fill.fore_color.rgb = LIGHT if r % 2 == 0 else LIGHT2
            col = lvlcolor.get(niv, DARK)
            bold = (c == 0)
            _text(cell, [(v, 10, bold, col if c == 0 else DARK)])
    sp = _box(s, 0.35, 5.95, 12.63, 1.05, fill=DARK)
    _text(sp, [("Ley de Goodhart", 12, True, ORANGE), (GOODHART, 11, False, LIGHT2)], space_after=3)

    # ---- Cierre ----
    s = prs.slides.add_slide(blank); _set_bg(s, DARK)
    _box(s, 0, 0, 13.333, 1.0, fill=TEAL)
    sp = _box(s, 0.3, 0.12, 12.7, 0.8, fill=None)
    _text(sp, [("5. Cierre", 26, True, WHITE)], anchor=MSO_ANCHOR.MIDDLE)
    sp = _box(s, 0.8, 1.5, 11.7, 1.6, fill=None)
    _text(sp, [(CIERRE, 16, False, LIGHT2)], space_after=10)
    sp = _box(s, 0.8, 3.4, 11.7, 1.0, fill=ORANGE)
    _text(sp, [("Pregunta guía: " + PREGUNTA_GUIA_2, 15, True, WHITE)], anchor=MSO_ANCHOR.MIDDLE)
    sp = _box(s, 0.8, 4.8, 11.7, 1.6, fill=None)
    _text(sp, [("Siguiente paso del grupo:", 14, True, ORANGE),
               ("• Confirmar las metas numéricas (presupuesto, visitas, % de ahorro) con datos reales.", 13, False, LIGHT2),
               ("• Validar los supuestos S1–S5 con servicios UAB y compañeros.", 13, False, LIGHT2),
               ("• Repartir la redacción/maquetación según los roles del equipo.", 13, False, LIGHT2)], space_after=6)

    prs.save(OUT_PPTX)
    print("PPTX guardado:", OUT_PPTX)

# =====================================================================
# DOCX
# =====================================================================

def build_docx():
    from docx import Document
    from docx.shared import Pt, RGBColor as WRGB, Inches
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.enum.table import WD_TABLE_ALIGNMENT

    doc = Document()
    # estilo base
    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"; normal.font.size = Pt(11)

    def heading(text, level=1):
        h = doc.add_heading(text, level=level)
        return h

    def para(text, bold=False, italic=False, color=None, size=None, align=None):
        p = doc.add_paragraph()
        r = p.add_run(text); r.bold = bold; r.italic = italic
        if color: r.font.color.rgb = WRGB(*color)
        if size: r.font.size = Pt(size)
        if align: p.alignment = align
        return p

    def bullet(text, bold_prefix=None):
        p = doc.add_paragraph(style="List Bullet")
        if bold_prefix:
            r = p.add_run(bold_prefix); r.bold = True
            p.add_run(text)
        else:
            p.add_run(text)
        return p

    # Portada
    t = doc.add_paragraph()
    t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = t.add_run("Gestión inteligente del agua en el campus UAB")
    r.bold = True; r.font.size = Pt(24); r.font.color.rgb = WRGB(0x12, 0x3B, 0x44)
    st = doc.add_paragraph(); st.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = st.add_run("Modelo lógico y teoría del cambio"); r.font.size = Pt(18)
    r.font.color.rgb = WRGB(0x1F, 0x6F, 0x78)
    for line in [
        "Grado en Gestión de Ciudades Inteligentes y Sostenibles (UAB) · 2º curso",
        "Asignatura: Gestión de Proyectos — Entrega 8 de noviembre de 2026",
        AUTHORS,
    ]:
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run(line).font.size = Pt(12)
    doc.add_paragraph()
    para("Referencia: \"3. Evaluación de impacto A2 — Modelo lógico y teoría del cambio de la "
         "universidad\" (Prof. Dario Cottafava).", italic=True, size=10,
         color=(0x55, 0x66, 0x6B), align=WD_ALIGN_PARAGRAPH.CENTER)

    heading("Índice", 1)
    for n, t_ in [("1","Modelo lógico del proyecto"),("2","Cómo leer el modelo (una red, no una cadena)"),
                  ("3","Teoría del cambio (mapeo hacia atrás, supuestos y bucles)"),
                  ("4","Indicadores por nivel"),("5","Cierre")]:
        bullet(t_, bold_prefix=n + ". ")

    # 1. Modelo lógico
    heading("1. Modelo lógico del proyecto", 1)
    para("El proyecto se organiza como una red causal de cinco bloques: inputs → actividades → "
         "outputs → outcomes → impacto. A continuación se detalla cada bloque.")
    for block, items in BLOQUES.items():
        heading(block, 2)
        for it in items:
            bullet(it)

    para("Retroalimentación · Supuestos · Contexto", bold=True, color=(0xE8, 0x8A, 0x3C))
    for line in NOTA_MODELO.split("\n"):
        bullet(line)

    # 2. Cómo leer
    heading("2. Cómo leer el modelo: una red, no una cadena", 1)
    for t_, d in PRINCIPIOS:
        heading(t_, 2)
        para(d)
    para("Pregunta guía: " + PREGUNTA_GUIA_1, bold=True, color=(0xE8, 0x8A, 0x3C))

    # 3. Teoría del cambio
    heading("3. Teoría del cambio (mapeo hacia atrás)", 1)
    para("Se construye de arriba abajo (partiendo del impacto deseado) y se lee de abajo arriba "
         "(lógica \"para que…\").")

    heading("Impacto (largo plazo)", 2)
    para(TOC["impacto"][1])

    heading("Outcomes finales (por actor)", 2)
    for actor, txt in TOC["outcomes_finales"]:
        bullet(txt, bold_prefix=actor + ": ")

    heading("Supuestos (S1–S5)", 2)
    para("Cada flecha descansa en supuestos; son lo primero que hay que verificar. Si no se "
         "cumplen, la cadena se rompe aunque los outputs sean excelentes.")
    for sx in TOC["supuestos"]:
        bullet(sx)

    heading("Outcomes intermedios / precondiciones", 2)
    for it in TOC["outcomes_intermedios"]:
        bullet(it)

    heading("Intervenciones (actividades) por \"misión\" del proyecto", 2)
    for name, txt in TOC["intervenciones"]:
        bullet(txt, bold_prefix=name + ": ")

    heading("Bucle de refuerzo (R)", 2)
    para(BUCLE)
    para(LEYENDA_TOC, italic=True, size=10, color=(0x55, 0x66, 0x6B))

    # 4. Indicadores
    heading("4. Indicadores por nivel (borrador)", 1)
    para("Los valores son una propuesta inicial que el grupo debe confirmar con datos reales.")
    table = doc.add_table(rows=1, cols=4)
    table.style = "Light Grid Accent 1"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr = table.rows[0].cells
    for i, h in enumerate(["Nivel", "Indicador", "Meta", "Horizonte"]):
        hdr[i].paragraphs[0].add_run(h).bold = True
    for niv, ind, meta, hor in INDICADORES:
        cells = table.add_row().cells
        cells[0].text = niv; cells[1].text = ind; cells[2].text = meta; cells[3].text = hor
    doc.add_paragraph()
    para("Ley de Goodhart", bold=True, color=(0xE8, 0x8A, 0x3C))
    para(GOODHART)

    # 5. Cierre
    heading("5. Cierre", 1)
    para(CIERRE)
    para("Pregunta guía: " + PREGUNTA_GUIA_2, bold=True, color=(0xE8, 0x8A, 0x3C))
    heading("Siguiente paso del grupo", 2)
    bullet("Confirmar las metas numéricas (presupuesto, visitas, % de ahorro) con datos reales.")
    bullet("Validar los supuestos S1–S5 con servicios UAB y compañeros.")
    bullet("Repartir la redacción/maquetación según los roles del equipo.")

    doc.save(OUT_DOCX)
    print("DOCX guardado:", OUT_DOCX)

if __name__ == "__main__":
    build_pptx()
    build_docx()
