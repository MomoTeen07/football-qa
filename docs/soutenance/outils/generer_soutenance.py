"""Génère le support de soutenance Football QA (PPTX 16:9) — version 2.

Structure : présentation personnelle, découverte de l'app, périmètre, risques,
test manuel (vidéo | résultats), tests API (vidéo | résultats),
automatisation UI (vidéo | résultats), CI, démo live, bilan, anomalies,
limites, recommandations, Pour aller plus loin (Football QA Agents), conclusion.
Slides de secours A1–A4 en annexe.

Exécution :
    python -m pip install --target %TEMP%\\pptx-lib python-pptx
    set PYTHONPATH=%TEMP%\\pptx-lib
    python soutenance\\outils\\generer_soutenance.py

Aucune donnée sensible : le générateur ne lit ni .env ni jeton.
"""
from __future__ import annotations

import os
from pathlib import Path

from lxml import etree
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

SOUT = Path(__file__).resolve().parents[1]
CAP = SOUT / "captures"
OUT = Path(os.environ.get("SOUTENANCE_OUT", str(SOUT / "Soutenance_Football_QA.pptx")))

# ---- Palette ---------------------------------------------------------------
NAVY = RGBColor(0x0B, 0x12, 0x20)
NAVY_2 = RGBColor(0x11, 0x1A, 0x2E)
CARD = RGBColor(0x14, 0x1F, 0x36)
CARD_2 = RGBColor(0x18, 0x26, 0x42)
BORDER = RGBColor(0x2A, 0x3A, 0x5C)
GOLD = RGBColor(0xF2, 0xC1, 0x4E)
GOLD_D = RGBColor(0xB8, 0x8A, 0x22)
WHITE = RGBColor(0xF4, 0xF7, 0xFC)
MUTED = RGBColor(0xA8, 0xB4, 0xCA)
DIM = RGBColor(0x7C, 0x8A, 0xA5)
GREEN = RGBColor(0x34, 0xB2, 0x6A)
GREEN_L = RGBColor(0x1E, 0x4D, 0x3A)
RED = RGBColor(0xE0, 0x5C, 0x5C)
RED_D = RGBColor(0x5A, 0x25, 0x2C)
AMBER = RGBColor(0xE0, 0x94, 0x3A)
AMBER_D = RGBColor(0x4D, 0x37, 0x1D)
BLUE = RGBColor(0x58, 0x9B, 0xE8)
BLUE_D = RGBColor(0x1B, 0x30, 0x54)
PURPLE = RGBColor(0x9C, 0x7A, 0xE8)
PURPLE_D = RGBColor(0x2A, 0x22, 0x4D)

FONT = "Segoe UI"
FONT_LIGHT = "Segoe UI Light"
SW, SH = 13.333, 7.5
AUTHOR = "Abdoulkarim Mohamed"

prs = Presentation()
prs.slide_width = Inches(SW)
prs.slide_height = Inches(SH)
BLANK = prs.slide_layouts[6]

_slides_meta: list[dict] = []


# ---- Helpers ---------------------------------------------------------------
def slide_base(bg=NAVY):
    s = prs.slides.add_slide(BLANK)
    fill = s.background.fill
    fill.solid()
    fill.fore_color.rgb = bg
    return s


def set_alpha(shape, pct: int):
    """pct : opacité 0–100 (alpha)."""
    solid = shape.fill._xPr.find(qn("a:solidFill"))
    if solid is None:
        return
    srgb = solid.find(qn("a:srgbClr"))
    if srgb is None:
        return
    alpha = etree.SubElement(srgb, qn("a:alpha"))
    alpha.set("val", str(int(pct * 1000)))


def rect(slide, x, y, w, h, fill=None, line=None, line_w=0.75, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06):
    shp = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        try:
            shp.adjustments[0] = radius
        except Exception:
            pass
    if fill is None:
        shp.fill.background()
    else:
        shp.fill.solid()
        shp.fill.fore_color.rgb = fill
    if line is None:
        shp.line.fill.background()
    else:
        shp.line.color.rgb = line
        shp.line.width = Pt(line_w)
    shp.shadow.inherit = False
    if shp.has_text_frame:
        shp.text_frame.text = ""
    return shp


def box(slide, x, y, w, h, text="", size=12, color=WHITE, bold=False, italic=False,
        font=FONT, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, line_spacing=1.0,
        margins=(0.02, 0.02, 0.02, 0.02), space_after=0):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(margins[0])
    tf.margin_right = Inches(margins[1])
    tf.margin_top = Inches(margins[2])
    tf.margin_bottom = Inches(margins[3])
    tf.vertical_anchor = anchor
    p = tf.paragraphs[0]
    p.alignment = align
    p.line_spacing = line_spacing
    p.space_after = Pt(space_after)
    r = p.add_run()
    r.text = text
    r.font.name = font
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.italic = italic
    r.font.color.rgb = color
    return tb


def paragraph(slide, x, y, w, h, runs, size=12, color=WHITE, font=FONT, align=PP_ALIGN.LEFT,
              line_spacing=1.05, space_after=2, anchor=MSO_ANCHOR.TOP, margins=(0.02, 0.02, 0.02, 0.02)):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(margins[0])
    tf.margin_right = Inches(margins[1])
    tf.margin_top = Inches(margins[2])
    tf.margin_bottom = Inches(margins[3])
    tf.vertical_anchor = anchor
    first = True
    for para in runs:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.alignment = align
        p.line_spacing = line_spacing
        p.space_after = Pt(space_after)
        if isinstance(para, str):
            para = [(para, {})]
        for text, opt in para:
            r = p.add_run()
            r.text = text
            r.font.name = opt.get("font", font)
            r.font.size = Pt(opt.get("size", size))
            r.font.bold = opt.get("bold", False)
            r.font.italic = opt.get("italic", False)
            r.font.color.rgb = opt.get("color", color)
    return tb


def header(slide, kicker: str, title: str, no: int | None = None):
    rect(slide, 0.55, 0.46, 0.30, 0.045, fill=GOLD, shape=MSO_SHAPE.RECTANGLE)
    box(slide, 0.95, 0.34, 10.8, 0.28, kicker.upper(), size=9.5, color=GOLD, bold=True)
    box(slide, 0.55, 0.66, 11.9, 0.55, title, size=25 if len(title) <= 64 else 22, color=WHITE, bold=True)
    rect(slide, 0.55, 1.30, 12.23, 0.012, fill=BORDER, shape=MSO_SHAPE.RECTANGLE)
    rect(slide, 0.55, 7.03, 12.23, 0.008, fill=BORDER, shape=MSO_SHAPE.RECTANGLE)
    box(slide, 0.55, 7.10, 8.8, 0.22,
        f"Football QA — Soutenance de projet final  ·  {AUTHOR}",
        size=8.5, color=DIM)


def notes(slide, text: str):
    slide.notes_slide.notes_text_frame.text = text.strip()


def card(slide, x, y, w, h, fill=CARD, line=BORDER, radius=0.08, line_w=0.75):
    return rect(slide, x, y, w, h, fill=fill, line=line, line_w=line_w, radius=radius)


def pill(slide, x, y, w, h, text, fill=BLUE_D, color=BLUE, size=9, bold=True, line=None):
    rect(slide, x, y, w, h, fill=fill, line=line, radius=0.5)
    box(slide, x, y, w, h, text, size=size, color=color, bold=bold, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)


def metric(slide, x, y, w, h, value, label, accent=GOLD, value_size=27, fill=CARD):
    card(slide, x, y, w, h, fill=fill)
    rect(slide, x + 0.16, y + 0.17, 0.06, 0.34, fill=accent, shape=MSO_SHAPE.RECTANGLE)
    box(slide, x + 0.32, y + 0.11, w - 0.42, 0.50, value, size=value_size, color=WHITE, bold=True)
    box(slide, x + 0.32, y + 0.65, w - 0.42, h - 0.68, label, size=9.8, color=MUTED, line_spacing=0.98)


def picture_cover(slide, path, x, y, w, h, border=True, border_color=BORDER):
    path = Path(path)
    if border:
        rect(slide, x - 0.03, y - 0.03, w + 0.06, h + 0.06, fill=NAVY_2, line=border_color, line_w=0.75, radius=0.04)
    with Image.open(path) as im:
        iw, ih = im.size
    target = w / h
    src = iw / ih
    pic = slide.shapes.add_picture(str(path), Inches(x), Inches(y), Inches(w), Inches(h))
    if src > target:
        excess = 1 - target / src
        pic.crop_left = excess / 2
        pic.crop_right = excess / 2
    elif src < target:
        excess = 1 - src / target
        pic.crop_top = excess / 2
        pic.crop_bottom = excess / 2
    return pic


def picture_fit(slide, path, x, y, w, h):
    path = Path(path)
    with Image.open(path) as im:
        iw, ih = im.size
    src = iw / ih
    target = w / h
    if src > target:
        nw, nh = w, w / src
    else:
        nh, nw = h, h * src
    nx, ny = x + (w - nw) / 2, y + (h - nh) / 2
    return slide.shapes.add_picture(str(path), Inches(nx), Inches(ny), Inches(nw), Inches(nh))


def table(slide, x, y, col_widths, rows, row_h=0.44, header_h=0.38, font_size=9.8,
          header_size=9.2, header_fill=NAVY_2, header_color=GOLD, row_fill=CARD,
          alt_fill=RGBColor(0x11, 0x1B, 0x30), cell_colors=None, bold_first=False):
    xx = x
    for i, (cw, txt) in enumerate(zip(col_widths, rows[0])):
        rect(slide, xx, y, cw, header_h, fill=header_fill, line=BORDER, line_w=0.5, radius=0.02)
        box(slide, xx + 0.08, y, cw - 0.16, header_h, txt, size=header_size, color=header_color,
            bold=True, anchor=MSO_ANCHOR.MIDDLE)
        xx += cw
    yy = y + header_h
    for ri, row in enumerate(rows[1:]):
        xx = x
        fill = row_fill if ri % 2 == 0 else alt_fill
        for ci, (cw, txt) in enumerate(zip(col_widths, row)):
            rect(slide, xx, yy, cw, row_h, fill=fill, line=BORDER, line_w=0.4, radius=0.02)
            col = WHITE
            bold = bold_first and ci == 0
            if cell_colors:
                col = cell_colors(ri, ci, txt)
            box(slide, xx + 0.08, yy, cw - 0.16, row_h, txt, size=font_size, color=col, bold=bold,
                anchor=MSO_ANCHOR.MIDDLE, line_spacing=0.95)
            xx += cw
        yy += row_h
    return yy


def bullet_list(slide, x, y, w, h, items, size=11.5, color=WHITE, bullet_color=GOLD,
                line_spacing=1.05, space_after=5, marker="▸  "):
    runs = []
    for item in items:
        if isinstance(item, tuple):
            lead, rest = item
            runs.append([(marker, {"color": bullet_color, "bold": True, "size": size}),
                         (lead, {"bold": True, "color": WHITE, "size": size}),
                         (rest, {"color": color, "size": size})])
        else:
            runs.append([(marker, {"color": bullet_color, "bold": True, "size": size}),
                         (item, {"color": color, "size": size})])
    return paragraph(slide, x, y, w, h, runs, size=size, color=color, line_spacing=line_spacing,
                     space_after=space_after)


def register(slide, title, timing, notes_text):
    notes(slide, notes_text)
    _slides_meta.append({"title": title, "timing": timing})


# ---- Éléments réutilisables : vidéo, QR, preuves ---------------------------
def video_placeholder(slide, x, y, w, h, label, sublabel, filename, poster=None,
                      terminal_lines=None, accent=GOLD):
    """Cadre vidéo prêt à remplacer : poster (image) ou terminal, overlays et légende."""
    # cadre extérieur
    rect(slide, x - 0.04, y - 0.04, w + 0.08, h + 0.08, fill=NAVY_2, line=BORDER, line_w=0.75, radius=0.04)
    if terminal_lines:
        rect(slide, x, y, w, h, fill=RGBColor(0x06, 0x0C, 0x17), line=None, radius=0.03)
        box(slide, x + 0.20, y + 0.16, w - 0.4, 0.24, "TERMINAL — APERÇU", size=8.2, color=DIM, bold=True)
        box(slide, x + 0.20, y + 0.46, w - 0.4, h - 0.95, terminal_lines, size=8.2,
            color=RGBColor(0xC9, 0xE8, 0xD6), font="Consolas", line_spacing=1.05)
    elif poster:
        picture_cover(slide, poster, x, y, w, h, border=False)
        # voile sombre
        overlay = rect(slide, x, y, w, h, fill=RGBColor(0x07, 0x0D, 0x19), line=None, radius=0.03)
        set_alpha(overlay, 64)
    else:
        rect(slide, x, y, w, h, fill=RGBColor(0x07, 0x0D, 0x19), line=None, radius=0.03)

    # bouton play
    cx, cy = x + w / 2, y + h / 2 - 0.28
    d = 0.86
    circle = rect(slide, cx - d / 2, cy - d / 2, d, d, fill=GOLD, line=None, shape=MSO_SHAPE.OVAL)
    box(slide, cx - 0.16, cy - 0.25, 0.42, 0.50, "▶", size=20, color=NAVY, bold=True,
        align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

    # badge + panneau sombre lisible sous le bouton
    badge_w = 2.30
    pill(slide, cx - badge_w / 2, y + 0.18, badge_w, 0.30, "EMPLACEMENT VIDÉO", fill=RGBColor(0x2B, 0x22, 0x0F),
         color=accent, size=8.2, line=GOLD_D)
    panel_y = cy + 0.36
    panel = rect(slide, x + 0.30, panel_y, w - 0.60, (y + h - 0.10) - panel_y,
                 fill=RGBColor(0x07, 0x0D, 0x19), line=None, radius=0.06)
    set_alpha(panel, 82)
    box(slide, x + 0.25, cy + 0.48, w - 0.5, 0.34, label, size=11.2, color=WHITE, bold=True,
        align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    box(slide, x + 0.25, cy + 0.83, w - 0.5, 0.28, sublabel, size=8.8, color=MUTED,
        align=PP_ALIGN.CENTER)
    # pied de cadre : fichier attendu
    box(slide, x + 0.12, y + h - 0.34, w - 0.24, 0.24, f"À insérer : {filename}  ·  Insertion > Vidéo",
        size=7.8, color=DIM, italic=True, align=PP_ALIGN.CENTER)


def qr_placeholder(slide, x, y, size, caption="QR code — CV"):
    """Cadre blanc stylisé pour QR code (à remplacer par un vrai QR une fois le lien public fourni)."""
    rect(slide, x - 0.06, y - 0.06, size + 0.12, size + 0.12, fill=CARD, line=BORDER, line_w=0.75, radius=0.04)
    rect(slide, x, y, size, size, fill=WHITE, line=GOLD, line_w=1.2, radius=0.02)
    # motifs de coins façon QR (visuel d'emplacement, non scannable)
    c = size * 0.17
    for (ox, oy) in [(x + 0.13, y + 0.13), (x + size - c - 0.13, y + 0.13), (x + 0.13, y + size - c - 0.13)]:
        rect(slide, ox, oy, c, c, fill=NAVY, line=None, radius=0.0, shape=MSO_SHAPE.RECTANGLE)
        rect(slide, ox + c * 0.22, oy + c * 0.22, c * 0.56, c * 0.56, fill=WHITE, line=None, radius=0.0, shape=MSO_SHAPE.RECTANGLE)
        rect(slide, ox + c * 0.36, oy + c * 0.36, c * 0.28, c * 0.28, fill=NAVY, line=None, radius=0.0, shape=MSO_SHAPE.RECTANGLE)
    box(slide, x + 0.16, y + size / 2 - 0.30, size - 0.32, 0.30, "QR CODE", size=11, color=NAVY, bold=True,
        align=PP_ALIGN.CENTER)
    box(slide, x + 0.14, y + size / 2 + 0.02, size - 0.28, 0.42, "CV à insérer\n(lien public)", size=7.5, color=RGBColor(0x44, 0x55, 0x70),
        align=PP_ALIGN.CENTER, line_spacing=0.95)
    box(slide, x - 0.20, y + size + 0.16, size + 0.40, 0.28, caption, size=9.2, color=GOLD, bold=True, align=PP_ALIGN.CENTER)


# ===========================================================================
# 1. TITRE + PRÉSENTATION FUSIONNÉS
# ===========================================================================
s = slide_base()
rect(s, 0, 0, 0.20, 7.5, fill=GOLD, shape=MSO_SHAPE.RECTANGLE)
rect(s, 0.20, 0, 0.025, 7.5, fill=GOLD_D, shape=MSO_SHAPE.RECTANGLE)
for (cx, cy, d, col) in [(10.55, 3.75, 5.1, RGBColor(0x12, 0x1E, 0x36)),
                         (10.55, 3.75, 3.9, RGBColor(0x16, 0x25, 0x42)),
                         (10.55, 3.75, 2.7, RGBColor(0x1B, 0x2C, 0x50))]:
    rect(s, cx - d / 2, cy - d / 2, d, d, fill=col, line=None, shape=MSO_SHAPE.OVAL)
box(s, 0.95, 0.92, 8.2, 0.34, "PROJET FINAL  ·  FORMATION TESTEUR QA 2026", size=13, color=GOLD, bold=True)
box(s, 0.88, 1.38, 8.4, 1.35, "Football QA", size=76, color=WHITE, bold=True)
box(s, 0.95, 2.95, 7.7, 0.86, "Une campagne de test versionnée, automatisée et rejouable",
    size=25, color=MUTED, font=FONT_LIGHT, line_spacing=1.02)
rect(s, 0.95, 4.08, 3.9, 0.05, fill=GOLD, shape=MSO_SHAPE.RECTANGLE)
box(s, 0.95, 4.35, 8.0, 0.52, "Abdoulkarim Mohamed", size=31, color=WHITE, bold=True)
box(s, 0.95, 4.96, 8.0, 0.34, "Bachelier en informatique de gestion", size=15.5, color=GOLD)
box(s, 0.95, 6.82, 8.0, 0.26, "Soutenance 25 minutes + questions", size=10, color=DIM)

# QR code CV (emplacement réservé, à remplacer par un QR vers un lien public)
card(s, 8.95, 1.25, 3.72, 5.45, fill=NAVY_2, line=BORDER)
box(s, 9.20, 1.46, 3.2, 0.32, "Mon CV", size=15.5, color=GOLD, bold=True)
qr_placeholder(s, 9.57, 2.02, 2.48, caption="QR code CV — à insérer")
box(s, 9.18, 5.22, 3.26, 1.10,
    "CV : Abdoulkarim Mohamed\nBachelier en informatique de gestion\n\nRemplacer le cadre par le QR code d'un lien public.",
    size=8.9, color=MUTED, line_spacing=1.06)
register(s, "Titre + présentation", "0:00–1:15",
         """[0:00–1:15] Bonjour, je m'appelle Abdoulkarim Mohamed, bachelier en informatique de gestion. Je présente mon projet final de la formation Testeur QA 2026 : Football QA, une campagne de test complète sur une application web réelle. Vous avez sur la droite un QR code vers mon CV. Je vais vous présenter l'application, mon périmètre, mes preuves, puis une démonstration live.""")

# ===========================================================================
# 2. VIDÉO PLEIN ÉCRAN — DÉCOUVRIR L'APPLICATION
# ===========================================================================
s = slide_base()
video_placeholder(s, 0.35, 0.35, 12.63, 6.80,
                  "Découvrir Football QA",
                  "Parcours visiteur et authentifié, données réelles, favoris",
                  "videos/01-decouverte-app.mp4  (60–90 s)",
                  poster=CAP / "01-app-accueil.png")
register(s, "Découvrir l'application (vidéo plein écran)", "1:15–3:00",
         """[1:15–3:00] Je lance la vidéo de découverte de l'application : parcours visiteur puis authentifié, championnats, classements, fiche équipe, détail de match et favoris. J'explique les outils et la stack dans la slide suivante.""")

# ===========================================================================
# 3. L'APPLICATION ET LES OUTILS
# ===========================================================================
s = slide_base()
header(s, "01 · L'application", "Football QA : une application web réelle comme système sous test", no=3)
card(s, 0.55, 1.62, 6.10, 4.78)
box(s, 0.85, 1.82, 5.5, 0.32, "Ce que couvre l'application", size=15, color=GOLD, bold=True)
bullet_list(s, 0.85, 2.34, 5.50, 2.55, [
    ("Consultation football : ", "championnats, classements, calendrier, buteurs et passeurs."),
    ("Contenus : ", "actualités, presse, fiche équipe enrichie, détail de match avec confrontations."),
    ("Favoris : ", "ajout, consultation, suppression, cloisonnement entre comptes, persistance."),
    ("Parcours : ", "visiteur et authentifié, avec états de chargement et d'erreur."),
], size=10.6, space_after=8, line_spacing=1.04)
box(s, 0.85, 5.10, 5.5, 0.95,
    "Application volontairement non modifiée : les anomalies détectées sont la preuve de la démarche QA. Choix soumis au formateur et validé avant le début des travaux.",
    size=9.8, color=MUTED, line_spacing=1.04)

card(s, 6.88, 1.62, 5.90, 4.78)
box(s, 7.15, 1.82, 5.3, 0.32, "Stack", size=15, color=GOLD, bold=True)
for txt, x, y, w, fill, col in [
    ("React / Vite / Nginx", 7.15, 2.26, 1.95, BLUE_D, BLUE),
    ("FastAPI · Python 3.12", 9.20, 2.26, 2.05, GREEN_L, GREEN),
    ("PostgreSQL 16 · Alembic", 7.15, 2.70, 2.25, AMBER_D, AMBER),
    ("JWT Bearer", 9.50, 2.70, 1.25, NAVY_2, GOLD),
    ("Docker Compose · 3 conteneurs", 7.15, 3.14, 2.85, BLUE_D, BLUE),
    ("18 endpoints REST", 10.10, 3.14, 1.65, GREEN_L, GREEN),
]:
    pill(s, x, y, w, 0.34, txt, fill=fill, color=col, size=8.6, line=BORDER)
box(s, 7.15, 3.76, 5.3, 0.30, "Outils de test", size=13.5, color=GOLD, bold=True)
for txt, x, y, w, fill, col in [
    ("PyTest", 7.15, 4.18, 1.15, GREEN_L, GREEN),
    ("Playwright", 8.40, 4.18, 1.35, PURPLE_D, PURPLE),
    ("Postman / Newman", 9.85, 4.18, 1.80, BLUE_D, BLUE),
    ("Squash TM", 7.15, 4.62, 1.35, AMBER_D, AMBER),
    ("GitHub Actions", 8.60, 4.62, 1.65, BLUE_D, BLUE),
    ("Allure", 10.35, 4.62, 1.15, PURPLE_D, PURPLE),
]:
    pill(s, x, y, w, 0.34, txt, fill=fill, color=col, size=8.6, line=BORDER)
rect(s, 7.15, 5.22, 5.35, 0.64, fill=RGBColor(0x2B, 0x22, 0x0F), line=GOLD_D, radius=0.08)
box(s, 7.28, 5.22, 5.10, 0.64,
    "V2 / V3 en données réelles  ·  V1 en mode simulé  ·  budget 0 €  ·  aucun secret dans le dépôt",
    size=9.2, color=GOLD, bold=True, line_spacing=1.0, anchor=MSO_ANCHOR.MIDDLE)
register(s, "L'application et les outils", "3:00–4:00",
         """[3:00–4:00] Football QA est une application web réelle : React/Vite côté interface, FastAPI en Python 3.12, PostgreSQL 16, JWT et Docker Compose, 18 endpoints REST. Elle couvre les championnats, classements, calendrier, buteurs, actualités et presse, la fiche équipe, le détail de match et les favoris. Les outils de test sont PyTest, Playwright, Postman/Newman, Squash TM, GitHub Actions et Allure. Le choix a été validé par le formateur et l'application n'a volontairement pas été corrigée.""")

# ===========================================================================
# 4. PÉRIMÈTRE
# ===========================================================================
s = slide_base()
header(s, "02 · Périmètre", "Ce que je teste — et ce que je ne teste pas", no=4)
card(s, 0.55, 1.62, 6.05, 4.62)
rect(s, 0.55, 1.62, 6.05, 0.06, fill=GREEN, shape=MSO_SHAPE.RECTANGLE)
box(s, 0.85, 1.84, 5.45, 0.32, "Dans le périmètre", size=15, color=GREEN, bold=True)
bullet_list(s, 0.85, 2.32, 5.45, 3.65, [
    ("Authentification : ", "inscription, connexion, déconnexion, session, validation des entrées."),
    ("Football : ", "championnats, classement, calendrier, buteurs/passes, actualités, presse, fiche équipe, match, confrontations."),
    ("Favoris : ", "ajout, consultation, suppression, doublon, cloisonnement entre comptes, persistance."),
    ("Sécurité applicative : ", "JWT (absent, malformé, alg:none, signature), brute force, entrées invalides."),
    ("Interface : ", "parcours critique de bout en bout, états d'erreur, responsive 320–1920 px."),
    ("V3, CI/CD et non-régression : ", "prochains matchs, tableau de bord, fiche enrichie, pipeline, artefacts."),
], size=10.2, space_after=7, line_spacing=1.02, bullet_color=GREEN)

card(s, 6.83, 1.62, 5.95, 4.62)
rect(s, 6.83, 1.62, 5.95, 0.06, fill=AMBER, shape=MSO_SHAPE.RECTANGLE)
box(s, 7.10, 1.84, 5.4, 0.32, "Hors périmètre", size=15, color=AMBER, bold=True)
bullet_list(s, 7.10, 2.32, 5.4, 3.65, [
    ("Performance et charge : ", "aucun test de montée en charge, budget 0 €, pas d'environnement dédié."),
    ("Multi-navigateurs : ", "Chromium uniquement ; Firefox et WebKit sont planifiés."),
    ("Accessibilité normée : ", "pas d'audit WCAG AA, seulement des contrôles de structure (rôles, libellés)."),
    ("Sécurité offensive complète : ", "pas de pentest, pas d'audit RGPD ni d'infrastructure."),
    ("Intégration réelle V1 : ", "campagne manuelle V1 en mode simulé ; V2 et V3 en données réelles."),
], size=10.2, space_after=9, line_spacing=1.02, bullet_color=AMBER)

rect(s, 0.55, 6.40, 12.23, 0.48, fill=NAVY_2, line=BORDER, radius=0.08)
box(s, 0.80, 6.40, 11.75, 0.48,
    "Approche risk-based : 13 risques notés (probabilité × impact), 6 risques ≥ 6 couverts à 100 %  ·  59 cas manuels : 36 V1 + 14 V2 + 9 V3  ·  222 vérifications + 4 xfail",
    size=9.2, color=WHITE, bold=True, anchor=MSO_ANCHOR.MIDDLE)
register(s, "Périmètre", "3:00–5:00",
         """[3:00–5:00] Avant de tester, il faut choisir ce que l'on teste et ce que l'on ne teste pas. Dans le périmètre : l'authentification, tout le domaine football, les favoris, la sécurité applicative, l'interface, les parcours V3 et la CI/CD. Hors périmètre : la performance et la charge, les autres navigateurs, l'accessibilité normée WCAG, le pentest et le RGPD, et l'intégration réelle de la campagne manuelle V1 qui était en mode simulé. Ce découpage est assumé et écrit dans le plan de test. Il est piloté par les risques : 13 risques notés par probabilité × impact, dont 6 critiques couverts à 100 %.""")

# ===========================================================================
# 5. RISQUES PRIORITAIRES (version simple, sans matrice)
# ===========================================================================
s = slide_base()
header(s, "02 · Risques", "Risques prioritaires : criticité = probabilité × impact", no=5)
rows = [
    ["Risque", "P", "I", "Criticité", "Couverture"],
    ["R1 · Fuite de données entre comptes", "2", "3", "6", "TC-FAV-06 · API test_security + UI 2 contextes"],
    ["R2 · Régression du parcours favoris", "3", "2", "6", "TC-FAV-01→05 · Playwright favorites.spec.js"],
    ["R4 · Perte des favoris", "2", "3", "6", "TC-FAV-07 · redémarrage + volume PostgreSQL"],
    ["R5 · Force brute sur la connexion", "3", "2", "6", "TC-SEC-05 · ANO-004 en xfail strict"],
    ["R6 · Données invalides acceptées", "2", "3", "6", "TC-SEC-08/09 · ANO-001 & ANO-002 en xfail strict"],
    ["R11 · Quota / panne du fournisseur", "3", "2", "6", "TC-V3-01/02/07 · cache 900 s, reprise, repli, ANO-005"],
]
def risk_colors(ri, ci, txt):
    if ci == 0:
        return WHITE
    if ci in (1, 2):
        return MUTED
    if ci == 3:
        return GOLD
    return WHITE
table(s, 0.55, 1.68, [3.45, 0.50, 0.50, 1.05, 6.73], rows, row_h=0.52, header_h=0.40,
      font_size=9.8, header_size=9.2, cell_colors=risk_colors, bold_first=True)

rect(s, 0.55, 5.62, 12.23, 1.10, fill=NAVY_2, line=BORDER, radius=0.08)
box(s, 0.82, 5.74, 11.7, 0.26, "MÉTHODE", size=8.8, color=GOLD, bold=True)
box(s, 0.82, 6.02, 11.7, 0.58,
    "P et I notés de 1 à 3. 13 risques identifiés ; les 6 risques de criticité ≥ 6 sont couverts à 100 % par des tests manuels et automatisés. Les risques 3–5 sont automatisés ou exploratoires. Priorité : sécurité des données → parcours favoris → robustesse des entrées → fournisseur → exploitabilité → confort.",
    size=9.8, color=WHITE, line_spacing=1.05)
register(s, "Risques prioritaires", "5:00–6:30",
         """[5:00–6:30] Plutôt qu'une matrice complète, voici les six risques prioritaires. Chaque risque est noté par probabilité et impact, de 1 à 3 ; la criticité est le produit des deux. Les six risques critiques sont : fuite de données entre comptes, régression du parcours favoris, perte des favoris, force brute, données invalides acceptées et dépendance au fournisseur. Pour chacun, une couverture concrète : cas manuel, test automatisé et, le cas échéant, l'anomalie associée.""")

# ===========================================================================
# 6. TEST MANUEL — VIDÉO | RÉSULTATS
# ===========================================================================
s = slide_base()
header(s, "03 · Test manuel", "Test manuel : 59 cas, 54 conformes, 5 anomalies", no=6)
video_placeholder(s, 0.60, 1.72, 5.95, 4.55,
                  "Exemple de test manuel",
                  "Valeurs limites du mot de passe 7/8/9 ou ajout d'un favori",
                  "videos/02-test-manuel.mp4  (20–30 s)",
                  poster=CAP / "03-app-favoris.png")

card(s, 6.82, 1.62, 5.96, 4.78)
box(s, 7.08, 1.80, 5.4, 0.30, "Résultats du test manuel", size=14, color=GOLD, bold=True)
for i, (val, lab, col) in enumerate([("59", "cas exécutés", GOLD), ("54", "conformes · 91,5 %", GREEN), ("5", "anomalies · FAILURE", RED)]):
    x = 7.08 + i * 1.86
    card(s, x, 2.24, 1.74, 1.42, fill=NAVY_2)
    box(s, x + 0.14, 2.36, 1.46, 0.54, val, size=30, color=col, bold=True)
    box(s, x + 0.14, 2.98, 1.46, 0.46, lab, size=8.8, color=MUTED, line_spacing=0.95)
box(s, 7.08, 3.98, 5.45, 0.36, "Squash TM 15.0.3  ·  54 SUCCESS / 5 FAILURE", size=11.2, color=WHITE, bold=True)
box(s, 7.08, 4.40, 5.45, 0.30, "25 exigences · 59 cas · 59 exécutions", size=9.6, color=MUTED)
box(s, 6.82, 6.44, 5.96, 0.22, "Les 5 FAILURE Squash correspondent exactement aux 5 anomalies documentées.", size=8.4, color=DIM, italic=True)
register(s, "Test manuel — vidéo | résultats", "6:30–8:30",
         """[6:30–8:30] À gauche, un exemple de test manuel filmé. À droite, les résultats : 59 cas exécutés, 54 conformes soit 91,5 %, et 5 anomalies. Dans Squash TM, cela correspond à 54 SUCCESS et 5 FAILURE ; les cinq échecs correspondent exactement aux cinq anomalies documentées.""")

# ===========================================================================
# 7. TESTS API — DEUX FAMILLES, SANS VIDÉO
# ===========================================================================
s = slide_base()
header(s, "03 · Tests API", "Tests API : deux familles, deux objectifs", no=7)
card(s, 0.55, 1.62, 5.98, 4.62)
rect(s, 0.55, 1.62, 5.98, 0.06, fill=GREEN, shape=MSO_SHAPE.RECTANGLE)
box(s, 0.85, 1.86, 5.4, 0.34, "PyTest — contrat & sécurité", size=15.5, color=GREEN, bold=True)
box(s, 0.85, 2.38, 5.35, 0.52, "100 passants + 4 xfail", size=25, color=WHITE, bold=True)
box(s, 0.85, 2.96, 5.35, 0.28, "18 / 18 endpoints couverts", size=11.5, color=GREEN, bold=True)
bullet_list(s, 0.85, 3.48, 5.35, 2.35, [
    "JSON Schema sur toutes les réponses football et favoris",
    "16 cas pilotés par les données sur les favoris",
    "Sécurité JWT : absent, malformé, alg:none, signature falsifiée",
    "Scénario chaîné : ajouter → lister → supprimer",
], size=10.2, space_after=7, line_spacing=1.03, bullet_color=GREEN)

card(s, 6.78, 1.62, 6.00, 4.62)
rect(s, 6.78, 1.62, 6.00, 0.06, fill=BLUE, shape=MSO_SHAPE.RECTANGLE)
box(s, 7.08, 1.86, 5.4, 0.34, "Postman / Newman — collection chaînée", size=15.5, color=BLUE, bold=True)
box(s, 7.08, 2.38, 5.35, 0.52, "31 requêtes · 76 / 76 assertions", size=22, color=WHITE, bold=True)
box(s, 7.08, 2.96, 5.35, 0.28, "0 échec", size=11.5, color=BLUE, bold=True)
bullet_list(s, 7.08, 3.48, 5.35, 2.35, [
    "Scénario chaîné : inscription → connexion → favoris → suppression",
    "Exécutable en CLI avec Newman et en CI",
    "Rapport JUnit publié comme artefact",
], size=10.2, space_after=7, line_spacing=1.03, bullet_color=BLUE)

rect(s, 0.55, 6.42, 12.23, 0.40, fill=NAVY_2, line=BORDER, radius=0.08)
box(s, 0.80, 6.42, 11.7, 0.40,
    "4 défauts reproductibles en xfail strict (ANO-001, 002, 004, 005) — visibles dans Allure, sans bloquer la CI ; ANO-003 vérifiée manuellement.",
    size=9.2, color=WHITE, bold=True, anchor=MSO_ANCHOR.MIDDLE)
register(s, "Tests API — deux familles", "8:30–10:30",
         """[8:30–10:30] Les tests API se divisent en deux familles. D'un côté PyTest, pour le contrat et la sécurité : 100 tests passants plus 4 xfail, les 18 endpoints couverts, les schémas JSON Schema, les cas pilotés par les données et la sécurité JWT. De l'autre Postman et Newman pour la collection chaînée : 31 requêtes, 76 assertions sur 76, zéro échec, exécutable en CLI et en CI. Les quatre défauts reproductibles restent en xfail strict, visibles dans Allure sans bloquer la CI.""")

# ===========================================================================
# 8. AUTOMATISATION UI — VIDÉO | RÉSULTATS
# ===========================================================================
s = slide_base()
header(s, "04 · Automatisation UI", "Playwright + Page Object Model : 27 tests sur le parcours critique", no=8)
video_placeholder(s, 0.60, 1.72, 5.95, 4.55,
                  "Exécution Playwright",
                  "Parcours critique : accueil, championnats, favoris, match",
                  "videos/04-playwright.mp4  (20–30 s)",
                  poster=CAP / "02-app-championnats.png")

card(s, 6.82, 1.62, 5.96, 4.78)
box(s, 7.08, 1.80, 5.4, 0.30, "Résultats et structure", size=14, color=GOLD, bold=True)
for i, (val, lab, col) in enumerate([("27", "tests UI", PURPLE), ("6", "suites", BLUE), ("7", "Page Objects", GREEN), ("0", "waitForTimeout", GOLD)]):
    x = 7.08 + i * 1.40
    card(s, x, 2.20, 1.30, 0.98, fill=NAVY_2)
    box(s, x, 2.26, 1.30, 0.40, val, size=19, color=col, bold=True, align=PP_ALIGN.CENTER)
    box(s, x, 2.70, 1.30, 0.28, lab, size=7.8, color=MUTED, align=PP_ALIGN.CENTER)
box(s, 7.08, 3.48, 5.45, 0.60, "6 suites : auth, championships, favorites, match, news, smoke.",
    size=11.5, color=WHITE, bold=True, line_spacing=1.03)
box(s, 7.08, 4.25, 5.45, 0.60, "Parcours critique : ajouter, consulter et supprimer un favori.",
    size=10.2, color=MUTED)
box(s, 6.82, 6.44, 5.96, 0.22, "Chromium uniquement — limite assumée.", size=8.4, color=DIM, italic=True)
register(s, "Automatisation UI — vidéo | résultats", "10:30–12:30",
         """[10:30–12:30] À gauche, une exécution Playwright. À droite, les résultats : 27 tests UI, 6 suites, 7 Page Objects et aucun waitForTimeout. Les suites sont auth, championships, favorites, match, news et smoke. Le parcours critique ajouter, consulter et supprimer un favori est couvert de bout en bout. La limite assumée est Chromium uniquement.""")

# ===========================================================================
# 9. INTÉGRATION CONTINUE
# ===========================================================================
s = slide_base()
header(s, "05 · Intégration continue", "GitHub Actions : la procédure locale rejouée à chaque changement", no=9)
card(s, 0.55, 1.62, 6.35, 4.78)
box(s, 0.82, 1.80, 5.8, 0.3, "Pipeline QA CI — 2 jobs", size=14.5, color=GOLD, bold=True)
steps = [
    ("push main · pull_request · workflow_dispatch", NAVY_2, MUTED, 0.82, 2.28, 5.80, 0.38),
    ("Backend unit checks  —  19 tests  ·  Allure backend", GREEN_L, GREEN, 0.82, 2.84, 2.72, 0.66),
    ("API and UI checks", BLUE_D, BLUE, 3.72, 2.84, 2.90, 0.66),
    ("Docker Compose --wait  →  API 100 + 4 xfail  →  Newman 31 / 76  →  Playwright 27  →  Allure agrégé", CARD_2, WHITE, 0.82, 3.72, 5.80, 0.72),
    ("Artefacts : allure-report · playwright-report · postman-report · allure-results-backend · traces/vidéos si échec", CARD_2, MUTED, 0.82, 4.64, 5.80, 0.72),
    ("docker compose down --volumes  (toujours, même en échec)", NAVY_2, MUTED, 0.82, 5.56, 5.80, 0.42),
]
for txt, fill, col, x, y, w, h in steps:
    rect(s, x, y, w, h, fill=fill, line=BORDER, radius=0.10)
    box(s, x + 0.12, y, w - 0.24, h, txt, size=9.2, color=col, bold=col != MUTED, anchor=MSO_ANCHOR.MIDDLE, line_spacing=0.98)
box(s, 0.82, 6.08, 5.8, 0.20, "Secret FOOTBALL_API_TOKEN dans GitHub Secrets · aucun secret dans le dépôt", size=8.3, color=DIM, italic=True)

picture_cover(s, CAP / "06-github-actions-run-verte.png", 7.12, 1.72, 5.66, 3.90)
box(s, 7.12, 5.72, 5.66, 0.62,
    "Run #95 (24/12/2026) : Backend unit checks 23 s · API and UI checks 2 min 56 s · total 3 min 17 s · 4 artefacts publiés.",
    size=9.3, color=MUTED, line_spacing=1.05)
box(s, 7.12, 6.34, 5.66, 0.20, "Dernier run vert terminé dans l'historique GitHub Actions.", size=8.4, color=GREEN, bold=True)
register(s, "Intégration continue", "12:30–14:00",
         """[12:30–14:00] Le pipeline QA CI comporte deux jobs. Backend unit checks exécute les 19 tests unitaires et publie ses résultats Allure. API and UI checks démarre l'application avec Docker Compose en attendant les healthchecks, puis enchaîne la suite API, Newman et Playwright, agrège les résultats Allure et publie les artefacts : rapport Allure, Playwright, Postman, résultats backend, et traces ou vidéos en cas d'échec. La base est éphémère et les conteneurs sont détruits systématiquement. Le secret du fournisseur est dans GitHub Secrets, jamais dans le dépôt. Le dernier run terminé, le #95 du 24 décembre, est vert en 3 minutes 17.""")

# ===========================================================================
# 10. DÉMO LIVE
# ===========================================================================
s = slide_base()
header(s, "06 · Démonstration live", "Démo live : un test, l'anomalie ANO-001, puis le pipeline", no=10)
card(s, 0.55, 1.62, 6.65, 4.78)
box(s, 0.82, 1.80, 6.1, 0.28, "À l'écran — commandes prêtes", size=13, color=GOLD, bold=True)
commands = (
    "# 1 · Test ciblé (xfail strict)\n"
    "pytest tests/pytest/tests/test_favorites.py `\n"
    "  -k \"unknown_team_cannot_be_added_as_favorite\" -rx -q\n"
    "→ 1 xfailed · XFAIL ... ANO-001\n\n"
    "# 2 · Anomalie rejouée\n"
    "POST /api/favorites { team_id: 987654321,\n"
    "  league_code: \"PL\", team_name: \"Ghost FC\" }\n"
    "→ 201 Created   (attendu : 422)\n\n"
    "# 3 · Pipeline & rapports\n"
    "GitHub Actions → QA CI · Allure · Squash TM (54/5)"
)
rect(s, 0.82, 2.18, 6.10, 2.75, fill=RGBColor(0x06, 0x0C, 0x17), line=BORDER, radius=0.06)
box(s, 0.98, 2.28, 5.80, 2.55, commands, size=9.0, color=RGBColor(0xC9, 0xE8, 0xD6), font="Consolas", line_spacing=1.04)
rect(s, 0.82, 5.08, 2.95, 0.86, fill=GREEN_L, line=GREEN, radius=0.08)
box(s, 0.96, 5.16, 2.70, 0.22, "ATTENDU", size=8.2, color=GREEN, bold=True)
box(s, 0.96, 5.40, 2.70, 0.34, "422 — équipe inconnue refusée", size=9.8, color=WHITE, bold=True)
rect(s, 3.92, 5.08, 3.00, 0.86, fill=RED_D, line=RED, radius=0.08)
box(s, 4.06, 5.16, 2.75, 0.22, "OBTENU", size=8.2, color=RED, bold=True)
box(s, 4.06, 5.40, 2.75, 0.34, "201 — Ghost FC créé et affiché", size=9.8, color=WHITE, bold=True)
box(s, 0.82, 6.02, 6.10, 0.26, "Variante : lancer aussi le smoke Playwright (3 tests, ~6 s) pour montrer l'UI saine.", size=8.6, color=MUTED)

picture_cover(s, CAP / "04-app-anomalie-ano001.png", 7.45, 1.72, 5.33, 3.32)
box(s, 7.45, 5.13, 5.33, 0.28, "Preuve : tableau de bord « Mes favoris » avec Ghost FC", size=8.6, color=DIM, italic=True)
rect(s, 7.45, 5.56, 5.33, 0.84, fill=NAVY_2, line=BORDER, radius=0.08)
box(s, 7.60, 5.64, 5.05, 0.24, "PLAN B — CAPTURES DE SECOURS", size=8.4, color=GOLD, bold=True)
box(s, 7.60, 5.88, 5.05, 0.44,
    "Slides de secours 17 à 20 (A1–A4) · dossier soutenance/captures/ : Ghost FC, réponse API 201, pytest xfail, CI, Allure, Squash, bureau.",
    size=8.4, color=MUTED, line_spacing=1.0)
register(s, "Démo live", "14:00–17:30",
         """[14:00–17:30 — démo live] Étape 1 : je lance le test ciblé test_unknown_team_cannot_be_added_as_favorite. Résultat : 1 xfailed, motif ANO-001 — le test s'exécute et échoue de façon attendue. Optionnel : smoke Playwright, 3 tests en 6 secondes. Étape 2 : je rejoue l'anomalie via l'API — POST /api/favorites avec team_id 987654321 et team_name Ghost FC. Attendu 422, obtenu 201 Created. J'ouvre Mes favoris : la carte Ghost FC est bien affichée. Étape 3 : j'ouvre GitHub Actions pour montrer le pipeline en cours ou le dernier run vert, le rapport Allure avec 131 résultats, et Squash avec 54 SUCCESS / 5 FAILURE. Si un service ne répond pas, je passe aux slides de secours A1 à A4 sans perdre le fil.""")

# ===========================================================================
# 11. BILAN CHIFFRÉ
# ===========================================================================
s = slide_base()
header(s, "07 · Bilan", "Bilan de la campagne finale V3 : les chiffres et leurs preuves", no=11)
metrics = [
    ("59", "cas manuels exécutés\n36 V1 + 14 V2 + 9 V3", GOLD),
    ("91,5 %", "cas conformes\n54 / 59 · 5 anomalies", GREEN),
    ("222 + 4", "vérifications\n222 passantes + 4 xfail", BLUE),
    ("5", "anomalies documentées\n0 bloquante · 2 majeures · 3 moyennes", RED),
    ("25 / 25", "exigences tracées\nmatrice exigence → cas → anomalie", GOLD),
    ("18 / 18", "endpoints API couverts\n100 % · 6/6 risques ≥ 6", GREEN),
    ("54 / 5", "Squash TM\nSUCCESS / FAILURE · 59 exécutions", BLUE),
    ("131", "résultats Allure agrégés\n100 API + 4 xfail + 27 UI", PURPLE),
]
for i, (val, lab, col) in enumerate(metrics):
    x = 0.55 + (i % 4) * 3.10
    y = 1.68 + (i // 4) * 1.72
    metric(s, x, y, 2.95, 1.48, val, lab, accent=col, value_size=27)

card(s, 0.55, 5.28, 12.23, 1.42)
box(s, 0.82, 5.42, 11.7, 0.28, "Lecture et reproductibilité", size=12.5, color=GOLD, bold=True)
paragraph(s, 0.82, 5.76, 11.7, 0.84, [
    [("Chaque chiffre est vérifiable : ", {"bold": True, "color": WHITE, "size": 9.8}),
     ("docs/CAMPAIGN_REPORT.md, docs/TRACEABILITY.md, docs/ANOMALIES.md, artefact Allure du run vert, Squash TM CAMP-V3 et dossier captures/. ", {"color": MUTED, "size": 9.8}),
     ("Le rapport Allure agrégé contient 131 résultats (100 API + 4 xfail + 27 UI) ; les 59 cas manuels sont, eux, dans Squash TM.", {"color": MUTED, "size": 9.8})],
], line_spacing=1.02)
register(s, "Bilan de campagne", "17:30–18:45",
         """[17:30–18:45] Voici les chiffres clés, tous reliés à une preuve : 59 cas manuels, 91,5 % de conformité, 222 vérifications passantes plus 4 xfail, 5 anomalies dont 2 majeures, 25 exigences sur 25 tracées et 18 endpoints sur 18 couverts. Squash affiche 54 SUCCESS et 5 FAILURE. Le rapport Allure agrégé du run vert contient 131 résultats : 100 tests API passants, 4 xfail et 27 tests UI. Chaque chiffre est vérifiable dans CAMPAIGN_REPORT, TRACEABILITY, ANOMALIES et les artefacts.""")

# ===========================================================================
# 12. ANOMALIES
# ===========================================================================
s = slide_base()
header(s, "07 · Anomalies", "5 anomalies réelles, documentées et reproductibles — non corrigées", no=12)
rows = [
    ["ID", "Anomalie", "Gravité", "Priorité", "Impact", "Décision"],
    ["ANO-001", "Équipe inexistante acceptée en favori", "Majeure", "Haute", "Données incohérentes, liens morts", "Avant production"],
    ["ANO-002", "team_crest sans restriction de schéma", "Moyenne", "Moyenne", "Hygiène sécurité, pas d'XSS constatée", "Prochain cycle"],
    ["ANO-003", "/health mensonger base arrêtée", "Majeure", "Haute", "Panne non détectée par la supervision", "Avant production"],
    ["ANO-004", "Pas de limitation des tentatives de connexion", "Moyenne", "Haute", "Force brute facilitée", "Avant production"],
    ["ANO-005", "Équipe inconnue → 502 au lieu de 404 (réel)", "Moyenne", "Moyenne", "Contrat d'erreur incorrect", "Prochain cycle"],
]
def ano_colors(ri, ci, txt):
    if ci == 2:
        return RED if txt == "Majeure" else AMBER
    if ci == 3:
        return RED if txt == "Haute" else MUTED
    if ci == 0:
        return GOLD
    return WHITE
table(s, 0.55, 1.68, [1.10, 3.45, 1.05, 1.00, 3.33, 2.30], rows, row_h=0.50, header_h=0.38,
      font_size=9.4, header_size=9.0, cell_colors=ano_colors, bold_first=True)

card(s, 0.55, 5.08, 3.92, 1.68)
box(s, 0.78, 5.20, 3.5, 0.28, "Preuve reproductible", size=12, color=GOLD, bold=True)
box(s, 0.78, 5.53, 3.50, 1.12,
    "Chaque fiche ANO-xxx donne contexte, étapes, attendu, obtenu, preuve, impact, cause probable et correctif proposé (docs/ANOMALIES.md).",
    size=9.2, color=MUTED, line_spacing=1.03)
card(s, 4.62, 5.08, 3.92, 1.68)
box(s, 4.85, 5.20, 3.5, 0.28, "4 anomalies sur 5 automatisées", size=12, color=GREEN, bold=True)
box(s, 4.85, 5.53, 3.50, 1.12,
    "ANO-001, 002, 004 et 005 sont rejouées en xfail strict. ANO-003 est vérifiée manuellement en arrêtant la base. Le défaut reste visible dans Allure.",
    size=9.2, color=MUTED, line_spacing=1.03)
card(s, 8.70, 5.08, 4.08, 1.68)
box(s, 8.93, 5.20, 3.65, 0.28, "Décision assumée : ne pas corriger", size=12, color=GOLD, bold=True)
box(s, 8.93, 5.53, 3.65, 1.12,
    "Le livrable est la démarche QA. Corriger masquerait la preuve et sortirait du périmètre validé. Un xfail qui passe (XPASS) forcera la mise à jour si le code évolue.",
    size=9.2, color=MUTED, line_spacing=1.03)
register(s, "Anomalies", "18:45–20:00",
         """[18:45–20:00] Cinq anomalies ont été détectées, aucune bloquante : deux majeures, ANO-001 sur l'acceptation d'une équipe inexistante en favori et ANO-003 sur un endpoint de santé qui répond OK base arrêtée, et trois moyennes. Quatre sur cinq sont automatisées en xfail strict ; ANO-003 est vérifiée manuellement. Chaque fiche donne la reproduction, la preuve, l'impact et un correctif proposé. Pourquoi ne pas les corriger ? Parce que le livrable est la campagne QA sur une application non modifiée : corriger masquerait la preuve. Le xfail strict garantit que si un défaut est corrigé un jour, le test passe en XPASS et oblige à mettre à jour la campagne.""")

# ===========================================================================
# 13. LIMITES
# ===========================================================================
s = slide_base()
header(s, "08 · Prendre du recul", "Limites et risques résiduels : ce que la campagne ne prouve pas", no=13)
rows = [
    ["Limite / risque résiduel", "Conséquence", "Amélioration"],
    ["Chromium uniquement (1 / 3 navigateurs)", "Régressions Firefox / Safari non détectées", "Ajouter 2 projets Playwright en CI"],
    ["Aucun test de charge", "Capacité et tenue inconnues", "k6 ou Locust sur un environnement dédié"],
    ["Campagne V3 : 9 cas manuels", "Couverture manuelle partielle des parcours V3", "Sessions exploratoires V3 + erreurs réseau"],
    ["Dépendance au fournisseur réel", "Quota 10 req/min, 5xx transitoires", "Cache 900 s, reprise bornée, test de contrat"],
    ["Accessibilité non normée", "Conformité WCAG non prouvée", "axe-core + audit manuel"],
    ["ANO-001 & ANO-003 ouvertes", "Risque résiduel élevé avant production", "Corriger avant toute mise en production"],
]
def lim_colors(ri, ci, txt):
    if ci == 0:
        return WHITE
    if ci == 1:
        return MUTED
    return GREEN
table(s, 0.55, 1.68, [3.55, 3.95, 4.73], rows, row_h=0.52, header_h=0.40, font_size=9.8,
      header_size=9.4, cell_colors=lim_colors, bold_first=True)
rect(s, 0.55, 5.52, 12.23, 1.20, fill=RGBColor(0x2B, 0x22, 0x0F), line=GOLD_D, line_w=0.75, radius=0.08)
box(s, 0.82, 5.66, 11.7, 0.28, "Ce que je retiens", size=12.5, color=GOLD, bold=True)
box(s, 0.82, 5.98, 11.7, 0.62,
    "La couverture est suffisante pour le périmètre validé et les risques critiques, mais elle n'est pas exhaustive : mono-navigateur, pas de performance, peu de manuel sur la V3. Ces limites sont documentées, chiffrées et associées à un plan d'action — je préfère les annoncer plutôt que de laisser croire à une couverture totale.",
    size=10.2, color=WHITE, line_spacing=1.05)
register(s, "Limites & risques résiduels", "20:00–21:00",
         """[20:00–21:00] Je présente aussi ce que la campagne ne couvre pas. Chromium uniquement, donc pas de preuve Firefox ou Safari. Pas de test de charge. Neuf cas manuels seulement sur la V3, choix assumé car les risques critiques sont couverts par l'automatisation. Dépendance au fournisseur réel, avec son quota de 10 requêtes par minute. Accessibilité non auditée au sens WCAG. Enfin, deux anomalies majeures restent ouvertes : ANO-001 et ANO-003, à corriger avant toute mise en production. Ces limites sont documentées avec un plan d'action.""")

# ===========================================================================
# 14. RECOMMANDATIONS
# ===========================================================================
s = slide_base()
header(s, "08 · Recommandations", "Prioriser les corrections et industrialiser sans casser le budget 0 €", no=14)
recs = [
    ("P1 · Avant mise en production", RED, [
        ("ANO-003", " /health interroge la base et renvoie 503 en cas d'échec."),
        ("ANO-001", " valider l'existence de l'équipe avant d'insérer un favori."),
        ("ANO-004", " limiter les tentatives : 5 échecs / 15 min, journaliser."),
    ]),
    ("P2 · Prochain cycle", AMBER, [
        ("ANO-002", " restreindre team_crest aux schémas http/https."),
        ("ANO-005", " traduire les codes fournisseur (400/404 → 404, 429 → 503)."),
        ("Qualité", " ajouter Firefox et WebKit en CI ; publier Allure sur GitHub Pages."),
        ("Manuel", " compléter par des cas erreurs réseau (timeout, 500) et pagination."),
    ]),
    ("P3 · Industrialisation", BLUE, [
        ("Contrat", " test de contrat consommateur avec football-data.org (OpenAPI/Pact)."),
        ("Environnements", " recette éphémère par branche (Compose + runner)."),
        ("Accessibilité", " axe-core sur les pages principales."),
        ("Dette", " nettoyer l'historique Git initial et généraliser Conventional Commits."),
    ]),
]
for i, (title, col, items) in enumerate(recs):
    x = 0.55 + i * 4.15
    card(s, x, 1.66, 3.98, 4.02)
    rect(s, x, 1.66, 3.98, 0.06, fill=col, shape=MSO_SHAPE.RECTANGLE)
    box(s, x + 0.22, 1.86, 3.55, 0.32, title, size=12.2, color=col, bold=True)
    bullet_list(s, x + 0.22, 2.32, 3.55, 3.20, items, size=9.4, space_after=7, line_spacing=1.02, bullet_color=col)
rect(s, 0.55, 5.88, 12.23, 0.84, fill=NAVY_2, line=BORDER, radius=0.08)
box(s, 0.80, 5.98, 11.7, 0.24, "PRISE DE RECUL", size=8.8, color=GOLD, bold=True)
box(s, 0.80, 6.22, 11.7, 0.42,
    "Ce que je ferais différemment : plus de sessions exploratoires sur la V3, un test de charge dès la V2, et la CI mise en place avant la première campagne manuelle pour rejouer chaque correctif.",
    size=9.8, color=WHITE, line_spacing=1.0)
register(s, "Recommandations & recul", "21:00–22:00",
         """[21:00–22:00] Les recommandations sont priorisées. Priorité 1 avant production : corriger ANO-003, ANO-001 et ANO-004. Priorité 2 au prochain cycle : ANO-002, ANO-005, étendre la CI à Firefox et WebKit, publier Allure sur GitHub Pages et compléter les cas manuels sur les erreurs réseau. Priorité 3 : industrialiser avec un test de contrat consommateur, des environnements de recette éphémères, axe-core pour l'accessibilité et un nettoyage de l'historique Git. Avec le recul, je mettrais la CI en place plus tôt et je ferais davantage de sessions exploratoires sur la V3.""")

# ===========================================================================
# 15. POUR ALLER PLUS LOIN — FOOTBALL QA AGENTS (vidéo)
# ===========================================================================
s = slide_base()
header(s, "09 · Pour aller plus loin", "Football QA Agents : vérifier l'état du projet à la demande depuis Telegram", no=15)
card(s, 0.55, 1.62, 6.20, 5.20)
box(s, 0.82, 1.80, 5.6, 0.30, "Un complément personnel, déclenché à la demande", size=13, color=GOLD, bold=True)
bullet_list(s, 0.82, 2.24, 5.65, 2.55, [
    ("En complément de la campagne : ", "quand vous voulez vérifier l'état du projet, une commande Telegram explicite suffit."),
    ("Flux : ", "/changes → diff lisible + OpenAPI + plan → Synchroniser → /testchange."),
    ("Déterministe : ", "Gemini désactivé, aucun scheduler, texte libre refusé ; /testdevops exige /approve."),
    ("Isolation : ", "stack de test 8002 / 5175 / 5434, la base réelle n'est jamais écrite."),
    ("Bureau virtuel : ", "127.0.0.1:5180 en lecture seule (SSE) ; image live dans Telegram toutes les 2,5 s."),
], size=9.7, space_after=5, line_spacing=1.01)
for i, (val, lab) in enumerate([("242", "tests pytest"), ("OK", "ruff check"), ("8", "agents"), ("2,5 s", "image live")]):
    x = 0.82 + i * 1.44
    card(s, x, 5.02, 1.34, 0.84, fill=NAVY_2)
    box(s, x, 5.07, 1.34, 0.34, val, size=16.5, color=GOLD, bold=True, align=PP_ALIGN.CENTER)
    box(s, x, 5.43, 1.34, 0.24, lab, size=7.6, color=MUTED, align=PP_ALIGN.CENTER)
box(s, 0.82, 6.02, 5.65, 0.62,
    "Rapports Markdown, JSON et Allure 2 dans workspace/missions/<id>/ ; preuves conservées localement ; aucun secret n'est affiché.",
    size=8.7, color=MUTED, line_spacing=1.02)

video_placeholder(s, 7.00, 1.75, 5.78, 4.55,
                  "Démo Telegram + bureau virtuel",
                  "/changes → Synchroniser → /testchange, progression et bureau en direct",
                  "videos/05-agents-telegram.mp4  (≤ 2 min)",
                  poster=CAP / "10-agents-bureau-live.png")
register(s, "Pour aller plus loin — Football QA Agents", "22:00–24:00",
         """[22:00–24:00] Et pour aller plus loin, en complément de la campagne, j'ai développé un outil personnel : Football QA Agents. Concrètement, quand vous voulez vérifier l'état du projet, vous demandez /changes dans Telegram : il affiche les commits, les fichiers modifiés, un diff lisible et l'impact OpenAPI. Vous synchronisez la stack de test, puis /testchange rejoue uniquement ce qui a changé. C'est déclenché à la demande : aucun scheduler, aucune mission automatique, et Gemini est désactivé, donc tout est déterministe. L'outil compte 242 tests et ruff passe. Le bureau virtuel est servi en local en lecture seule, et pendant les commandes /test… Telegram reçoit une image live du bureau toutes les 2,5 secondes. Si le jury demande si c'est demandé par l'énoncé : non, c'est un complément personnel ajouté en plus de la campagne.""")

# ===========================================================================
# 16. CONCLUSION
# ===========================================================================
s = slide_base()
rect(s, 0, 0, 0.18, 7.5, fill=GOLD, shape=MSO_SHAPE.RECTANGLE)
header(s, "Conclusion", "Une démarche complète, traçable et rejouable", no=16)
conclusions = [
    ("01", "Du risque à la preuve", "13 risques notés, 6 critiques couverts à 100 %, 25/25 exigences tracées et 18/18 endpoints couverts."),
    ("02", "Des défauts réels, visibles et reproductibles", "5 anomalies documentées dont 2 majeures ; 4 rejouées en xfail strict dans une CI verte."),
    ("03", "Une base saine pour la suite", "59 cas manuels, 226 vérifications, Squash 54/5, Allure 131 résultats ; limites assumées et plan d'action priorisé."),
]
yy = 1.72
for num, title, desc in conclusions:
    card(s, 0.55, yy, 7.55, 1.18)
    box(s, 0.82, yy + 0.16, 0.60, 0.44, num, size=20, color=GOLD, bold=True)
    box(s, 1.50, yy + 0.14, 6.35, 0.32, title, size=14.5, color=WHITE, bold=True)
    box(s, 1.50, yy + 0.52, 6.35, 0.50, desc, size=10.4, color=MUTED, line_spacing=1.04)
    yy += 1.32
rect(s, 0.55, 5.86, 7.55, 0.94, fill=RGBColor(0x2B, 0x22, 0x0F), line=GOLD_D, radius=0.08)
box(s, 0.82, 5.96, 7.0, 0.34, "Merci — place aux questions", size=19, color=GOLD, bold=True)
box(s, 0.82, 6.34, 7.0, 0.30, "Slides de secours A1–A4 disponibles · captures prêtes en cas d'incident", size=9, color=MUTED)

card(s, 8.38, 1.72, 4.40, 5.08, fill=NAVY_2)
box(s, 8.62, 1.92, 3.9, 0.26, "LE LIVRABLE", size=9, color=GOLD, bold=True)
box(s, 8.62, 2.22, 3.9, 0.55, "Football QA", size=24, color=WHITE, bold=True)
box(s, 8.62, 2.84, 3.9, 0.78, "MomoTeen07/football-qa\nmain 6d55596\ntag v3.1.1-campagne-finale", size=9.6, color=MUTED, line_spacing=1.1)
rect(s, 8.62, 3.76, 3.9, 0.02, fill=BORDER, shape=MSO_SHAPE.RECTANGLE)
box(s, 8.62, 3.92, 3.9, 0.26, "POUR ALLER PLUS LOIN", size=9, color=GOLD, bold=True)
box(s, 8.62, 4.22, 3.9, 0.78, "MomoTeen07/football-qa-agents\nmain cc22bf3\n242 tests · ruff OK", size=9.6, color=MUTED, line_spacing=1.1)
box(s, 8.62, 5.16, 3.9, 0.96,
    "Abdoulkarim Mohamed\nBachelier en informatique de gestion\nBudget 0 € · aucun secret dans le dépôt",
    size=9.4, color=WHITE, line_spacing=1.25)
register(s, "Conclusion & questions", "24:00–25:00",
         """[24:00–25:00] Pour conclure : une démarche complète, du risque à la preuve, avec 25 exigences sur 25 tracées et 18 endpoints sur 18 couverts. Cinq anomalies réelles, documentées et reproductibles, dont quatre automatisées en xfail strict dans une CI verte. Les limites sont assumées et un plan d'action est priorisé. Et pour aller plus loin, Football QA Agents permet de vérifier l'état du projet à la demande depuis Telegram. Je vous remercie de votre attention et je suis prêt à répondre à vos questions.""")

# ===========================================================================
# SLIDES DE SECOURS A1–A4 (17 à 20)
# ===========================================================================
s = slide_base()
header(s, "Secours A1 · Démo live", "Captures de secours — application et anomalie ANO-001", no=17)
picture_cover(s, CAP / "03-app-favoris.png", 0.55, 1.70, 5.98, 3.85)
box(s, 0.55, 5.64, 5.98, 0.42, "Tableau de bord des favoris (compte de démonstration) — état sain.", size=9.2, color=MUTED)
picture_cover(s, CAP / "04-app-anomalie-ano001.png", 6.80, 1.70, 5.98, 3.85)
box(s, 6.80, 5.64, 5.98, 0.42, "Anomalie ANO-001 : Ghost FC accepté et affiché dans « Mes favoris ».", size=9.2, color=MUTED)
rect(s, 0.55, 6.12, 12.23, 0.60, fill=NAVY_2, line=BORDER, radius=0.08)
box(s, 0.80, 6.18, 11.7, 0.48,
    "Texte de secours : POST /api/favorites avec team_id 987654321 et team_name Ghost FC → HTTP 201 au lieu de 422. Voir 04-reponse-api-ano001.txt et 05-pytest-xfail.txt (1 xfailed, motif ANO-001).",
    size=9.4, color=WHITE, anchor=MSO_ANCHOR.MIDDLE)
notes(s, "Slide de secours A1 — à afficher si l'application ou l'API de démonstration ne répond pas. Les captures sont réelles : tableau de bord des favoris et carte Ghost FC créée via l'API.")

s = slide_base()
header(s, "Secours A2 · Démo live", "Captures de secours — CI et rapport Allure agrégé", no=18)
picture_fit(s, CAP / "06-github-actions-run-verte.png", 0.55, 1.70, 6.05, 4.20)
box(s, 0.55, 6.00, 6.05, 0.55, "GitHub Actions — run #95 vert (24/12/2026) : Backend unit checks 23 s, API and UI checks 2 min 56 s, 4 artefacts.", size=9.2, color=MUTED, line_spacing=1.03)
picture_fit(s, CAP / "08-allure-rapport.png", 6.80, 1.70, 5.98, 4.20)
box(s, 6.80, 6.00, 5.98, 0.55, "Allure — 131 résultats : 100 tests API passants + 4 xfail + 27 tests UI Chromium. Rapport du run vert.", size=9.2, color=MUTED, line_spacing=1.03)
notes(s, "Slide de secours A2 — CI et Allure. Vérifier avant la soutenance que les runs en attente ont avancé ; le run vert de référence est le #95 du 24/12/2026.")

s = slide_base()
header(s, "Secours A3 · Démo live", "Captures de secours — Squash TM et bureau virtuel des agents", no=19)
picture_fit(s, CAP / "07-squash-campagne.png", 0.55, 1.70, 6.15, 4.18)
box(s, 0.55, 5.98, 6.15, 0.55, "Squash TM 15.0.3 — CAMP-V3 : 25 exigences, 59 cas, 59 exécutions, 54 SUCCESS / 5 FAILURE, avancement 100 %.", size=9.2, color=MUTED, line_spacing=1.03)
picture_fit(s, CAP / "10-agents-bureau-live.png", 6.92, 1.70, 5.86, 4.18)
box(s, 6.92, 5.98, 5.86, 0.55, "Bureau virtuel 2D (127.0.0.1:5180, SSE, lecture seule) — 8 agents, événements en direct et résultat de la mission.", size=9.2, color=MUTED, line_spacing=1.03)
notes(s, "Slide de secours A3 — Squash TM et bureau virtuel de Football QA Agents. Si Telegram ou le réseau ne répond pas, montrer cette capture et raconter le flux /changes → Synchroniser → /testchange.")

s = slide_base()
header(s, "Secours A4 · Démo live", "Démo Football QA Agents : le flux Telegram si le live est indisponible", no=20)
flow = [
    ("1", "Sur le téléphone", "Ouvrir le bot Telegram autorisé, taper /changes.", "Diff lisible : commits, fichiers, extrait, diff OpenAPI, plan proposé."),
    ("2", "Bouton « Synchroniser la stack de test »", "Le bot reconstruit la stack Docker isolée 8002/5175/5434.", "Référence enregistrée (SHA + snapshot OpenAPI) après succès."),
    ("3", "Taper /testchange", "Mission ciblée API / UI sur les seuls changements en attente.", "Progression : étape 2/5, pourcentage, temps écoulé."),
    ("4", "Écran / bureau", "Image live du bureau remplacée toutes les 2,5 s pendant la mission.", "Rapport final : Markdown, JSON et Allure 2 dans workspace/missions/<id>/."),
]
for i, (num, title, detail, result) in enumerate(flow):
    x = 0.55 + (i % 2) * 6.16
    y = 1.66 + (i // 2) * 2.32
    card(s, x, y, 6.07, 2.06)
    box(s, x + 0.22, y + 0.18, 0.55, 0.45, num, size=21, color=GOLD, bold=True)
    box(s, x + 0.88, y + 0.15, 4.95, 0.32, title, size=12.5, color=WHITE, bold=True)
    box(s, x + 0.88, y + 0.55, 4.95, 0.62, detail, size=9.8, color=MUTED, line_spacing=1.04)
    rect(s, x + 0.88, y + 1.24, 4.95, 0.62, fill=NAVY_2, line=BORDER, radius=0.08)
    box(s, x + 0.98, y + 1.30, 4.75, 0.50, result, size=8.8, color=GREEN, line_spacing=1.0, anchor=MSO_ANCHOR.MIDDLE)
box(s, 0.55, 6.32, 12.23, 0.42,
    "État au moment de la préparation : la référence enregistrée est 7e76882 ; le revert #31 (4 fichiers, impact API+UI) est déjà détecté par /changes. Après Synchroniser, prévoir un petit changement temporaire + revert (via branche/PR, jamais de push direct sur main) ou restaurer l'état de référence pour une autre démo.",
    size=8.6, color=AMBER, line_spacing=1.02)
notes(s, "Slide de secours A4 — script de secours pour la démonstration des agents. Rappeler qu'aucun secret ne doit être montré, que les commandes sont explicites et qu'aucune mission ne part sans déclenchement.")

# ---------------------------------------------------------------------------
# Réordonnancement final : agents après la démo live ; anomalies avant bilan
# ---------------------------------------------------------------------------
ORDER = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 14, 11, 10, 12, 13, 15, 16, 17, 18, 19]
sldIdLst = prs.slides._sldIdLst
ids = list(sldIdLst)
for el in list(sldIdLst):
    sldIdLst.remove(el)
for idx in ORDER:
    sldIdLst.append(ids[idx])

# numérotation après réordonnancement (slides 3 à 20 ; titre et vidéo sans numéro)
for i, sl in enumerate(prs.slides, start=1):
    if i >= 3:
        box(sl, 11.9, 7.10, 0.88, 0.22, f"{i:02d}", size=8.5, color=GOLD, bold=True, align=PP_ALIGN.RIGHT)

prs.save(OUT)
print(f"OK -> {OUT}  ({len(prs.slides)} slides)")
print("Meta:", len(_slides_meta))
