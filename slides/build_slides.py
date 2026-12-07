#!/usr/bin/env python3
"""Gera os decks das aulas a partir do template institucional FIAP."""

import argparse
import copy
import io
import re
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_SHAPE_TYPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.xmlchemy import OxmlElement
from pptx.util import Inches, Pt

PINK = RGBColor(0xED, 0x11, 0x65)  # amostrado do logo FIAP: #ED1165
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT = RGBColor(0xE8, 0xE8, 0xE8)
MUTED = RGBColor(0xB8, 0xB8, 0xB8)
DARK = RGBColor(0x12, 0x12, 0x12)
DARK_1 = RGBColor(0x1D, 0x1D, 0x1D)
DARK_2 = RGBColor(0x29, 0x29, 0x29)
FONT = "Calibri"
FONT_LIGHT = "Calibri Light"
FONT_MONO = "Menlo"

SLIDE_W = Inches(13.333333)
SLIDE_H = Inches(7.5)
BODY_X = Inches(0.82)
BODY_Y = Inches(1.48)
BODY_W = Inches(11.7)
BODY_H = Inches(5.55)


def rgb(hexstr):
    hexstr = hexstr.lstrip("#")
    return RGBColor(int(hexstr[0:2], 16), int(hexstr[2:4], 16), int(hexstr[4:6], 16))


def clone_slide(prs, source, layout=None):
    """Clona shapes de um slide-modelo; imagens são recriadas para ter relação válida."""
    layout = layout or source.slide_layout
    dest = prs.slides.add_slide(layout)
    for shape in list(dest.shapes):
        try:
            shape.element.getparent().remove(shape.element)
        except Exception:
            pass
    for shape in source.shapes:
        if shape.shape_type == MSO_SHAPE_TYPE.PICTURE:
            stream = io.BytesIO(shape.image.blob)
            dest.shapes.add_picture(stream, shape.left, shape.top, shape.width, shape.height)
        else:
            dest.shapes._spTree.append(copy.deepcopy(shape.element))
    return dest


def remove_slide(prs, index):
    slide_id = prs.slides._sldIdLst[index]
    prs.part.drop_rel(slide_id.rId)
    del prs.slides._sldIdLst[index]


def remove_template_examples(prs):
    for _ in range(9):
        remove_slide(prs, 0)


def set_fill_transparency(shape, opacity=0.55):
    """Define opacidade de um preenchimento sólido (0=invisível, 1=opaco)."""
    alpha = OxmlElement("a:alpha")
    alpha.set("val", str(int(opacity * 100000)))
    solid = shape.fill._xPr.find("{http://schemas.openxmlformats.org/drawingml/2006/main}solidFill")
    if solid is not None:
        color = solid.find("{http://schemas.openxmlformats.org/drawingml/2006/main}srgbClr")
        if color is not None:
            color.append(alpha)


def format_run(run, size=18, color=WHITE, bold=False, italic=False, font=FONT):
    run.font.name = font
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color


def remove_powerpoint_bullets(text_frame):
    for paragraph in text_frame.paragraphs:
        ppr = paragraph._p.get_or_add_pPr()
        for tag in ("a:buChar", "a:buAutoNum", "a:buNone"):
            for child in list(ppr.findall(tag, ppr.nsmap)):
                ppr.remove(child)
        ppr.set("marL", "0")
        ppr.set("indent", "0")
        bu_none = OxmlElement("a:buNone")
        ppr.append(bu_none)


def clear_and_write_text(shape, lines, x=None, y=None, width=None, height=None):
    if x is not None:
        shape.left = x
    if y is not None:
        shape.top = y
    if width is not None:
        shape.width = width
    if height is not None:
        shape.height = height
    tf = shape.text_frame
    tf.clear()
    remove_powerpoint_bullets(tf)
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.02)
    tf.margin_top = tf.margin_bottom = Inches(0.01)
    for idx, spec in enumerate(lines):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.alignment = spec.get("align", PP_ALIGN.LEFT)
        p.space_after = Pt(spec.get("after", 0))
        p.line_spacing = spec.get("line_spacing", 1.0)
        run = p.add_run()
        run.text = spec["text"]
        format_run(
            run,
            size=spec.get("size", 18),
            color=spec.get("color", WHITE),
            bold=spec.get("bold", False),
            italic=spec.get("italic", False),
            font=spec.get("font", FONT),
        )
    remove_powerpoint_bullets(tf)
    return shape


def add_textbox(slide, x, y, w, h, lines, fill=None, line=None, radius=False, margin=0.12):
    box_type = MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE
    shape = slide.shapes.add_shape(box_type, x, y, w, h)
    if fill is None:
        shape.fill.background()
    else:
        shape.fill.solid()
        shape.fill.fore_color.rgb = fill
    if line is None:
        shape.line.fill.background()
    else:
        shape.line.color.rgb = line
        shape.line.width = Pt(1.2)
    tf = shape.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(margin)
    tf.margin_top = tf.margin_bottom = Inches(margin * 0.75)
    tf.vertical_anchor = MSO_ANCHOR.TOP
    for idx, spec in enumerate(lines):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.alignment = spec.get("align", PP_ALIGN.LEFT)
        p.space_after = Pt(spec.get("after", 4))
        p.line_spacing = spec.get("line_spacing", 1.05)
        if spec.get("level"):
            p.level = spec["level"]
        run = p.add_run()
        run.text = spec["text"]
        format_run(
            run,
            size=spec.get("size", 18),
            color=spec.get("color", LIGHT),
            bold=spec.get("bold", False),
            italic=spec.get("italic", False),
            font=spec.get("font", FONT),
        )
    return shape


def add_plain_text(slide, x, y, w, h, lines, margin=0.02):
    box = slide.shapes.add_textbox(x, y, w, h)
    tf = box.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(margin)
    tf.margin_top = tf.margin_bottom = Inches(margin)
    for idx, spec in enumerate(lines):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.alignment = spec.get("align", PP_ALIGN.LEFT)
        p.space_after = Pt(spec.get("after", 4))
        p.line_spacing = spec.get("line_spacing", 1.05)
        run = p.add_run()
        run.text = spec["text"]
        format_run(
            run,
            size=spec.get("size", 18),
            color=spec.get("color", LIGHT),
            bold=spec.get("bold", False),
            italic=spec.get("italic", False),
            font=spec.get("font", FONT),
        )
    return box


def add_notes(slide, duration=None, points=None, question=None):
    lines = []
    if duration:
        lines.append(f"Duração: {duration}")
    if points:
        lines.append("Pontos de fala:")
        lines.extend(f"- {p}" for p in points)
    if question:
        lines.append(f"Pergunta para discussão: {question}")
    slide.notes_slide.notes_text_frame.text = "\n".join(lines)


def setup_content_slide(prs, title, kicker=None):
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    title_shape = slide.shapes.title
    title_shape.left = Inches(0.82)
    title_shape.top = Inches(0.36)
    title_shape.width = Inches(9.7)
    title_shape.height = Inches(0.82)
    tf = title_shape.text_frame
    tf.clear()
    p = tf.paragraphs[0]
    run = p.add_run()
    run.text = title
    format_run(run, size=28 if len(title) < 62 else 25, color=WHITE, bold=True, font=FONT_LIGHT)
    # linha de acento abaixo do título
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.82), Inches(1.23), Inches(1.35), Inches(0.045))
    line.fill.solid()
    line.fill.fore_color.rgb = PINK
    line.line.fill.background()
    if kicker and re.fullmatch(r"parte \d+ de \d+", kicker, flags=re.IGNORECASE):
        add_plain_text(slide, Inches(10.0), Inches(1.08), Inches(2.25), Inches(0.32), [
            {"text": kicker, "size": 12, "color": MUTED, "align": PP_ALIGN.RIGHT}
        ])
    return slide


def bullet_specs(items, font_size=18, color=LIGHT, bullet_color=None):
    specs = []
    for item in items:
        if isinstance(item, tuple):
            text, level = item
        else:
            text, level = item, 0
        prefix = "• " if level == 0 else "  – "
        specs.append({
            "text": prefix + text,
            "size": font_size if level == 0 else font_size - 1,
            "color": color,
            "after": 6,
            "level": level,
        })
    return specs


def estimate_bullet_size(items, base=19):
    chars = sum(len(x[0] if isinstance(x, tuple) else x) for x in items)
    if len(items) >= 8 or chars > 900:
        return 16
    if len(items) >= 6 or chars > 650:
        return 17
    if chars > 430:
        return 18
    return base


def add_bullets_content(slide, items, subtitle=None, callout=None):
    y = BODY_Y
    if subtitle:
        add_plain_text(slide, BODY_X, y, BODY_W, Inches(0.38), [
            {"text": subtitle, "size": 15, "color": MUTED, "italic": True}
        ])
        y += Inches(0.48)
    remaining_h = Inches(5.35) - (y - BODY_Y)
    if callout:
        remaining_h -= Inches(0.85)
    size = estimate_bullet_size(items)
    add_plain_text(slide, BODY_X, y, BODY_W, remaining_h, bullet_specs(items, size))
    if callout:
        add_textbox(slide, BODY_X, Inches(6.18), BODY_W, Inches(0.68), [
            {"text": callout, "size": 15, "color": WHITE, "bold": True}
        ], fill=DARK_1, line=PINK, radius=True, margin=0.12)


def set_cell(cell, text, size=12.5, bold=False, color=WHITE, align=PP_ALIGN.LEFT):
    cell.margin_left = cell.margin_right = Inches(0.055)
    cell.margin_top = cell.margin_bottom = Inches(0.035)
    tf = cell.text_frame
    tf.clear()
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    p.line_spacing = 0.95
    run = p.add_run()
    run.text = str(text).replace("`", "")
    format_run(run, size=size, color=color, bold=bold, font=FONT)


def add_table_content(slide, columns, rows, widths=None, font_size=None, subtitle=None):
    y = BODY_Y
    if subtitle:
        add_plain_text(slide, BODY_X, y, BODY_W, Inches(0.38), [
            {"text": subtitle, "size": 14.5, "color": MUTED, "italic": True}
        ])
        y += Inches(0.44)
    nrows = len(rows) + 1
    ncols = len(columns)
    available_h = Inches(5.32) - (y - BODY_Y)
    if widths is None:
        widths = [1 / ncols] * ncols
    total = sum(widths)
    col_widths = [BODY_W * ratio / total for ratio in widths]
    font_size = 13 if ncols >= 5 else 14

    def estimated_lines(text, width_emu):
        width_in = width_emu / 914400
        chars_per_line = max(7, int(width_in * 8.4 * (14 / font_size)))
        return max(1, (len(str(text)) + chars_per_line - 1) // chars_per_line)

    header_h = Inches(0.5)
    row_heights = []
    for row in rows:
        lines = max(estimated_lines(value, col_widths[c]) for c, value in enumerate(row))
        row_heights.append(Inches(0.42 + 0.22 * (lines - 1)))
    natural_h = header_h + sum(row_heights)
    scale = min(1.0, available_h / natural_h)
    row_heights = [max(Inches(0.38), int(h * scale)) for h in row_heights]
    table_h = header_h + sum(row_heights)
    shape = slide.shapes.add_table(nrows, ncols, BODY_X, y, BODY_W, table_h)
    table = shape.table
    for i, width in enumerate(col_widths):
        table.columns[i].width = int(width)
    table.rows[0].height = header_h
    for r in range(1, nrows):
        table.rows[r].height = row_heights[r - 1]
    for c, col in enumerate(columns):
        cell = table.cell(0, c)
        cell.fill.solid()
        cell.fill.fore_color.rgb = PINK
        set_cell(cell, col, size=font_size, bold=True, color=WHITE)
    for r, row in enumerate(rows, start=1):
        for c, value in enumerate(row):
            cell = table.cell(r, c)
            cell.fill.solid()
            cell.fill.fore_color.rgb = DARK_1 if r % 2 else DARK_2
            align = PP_ALIGN.CENTER if re.fullmatch(r"[\d.,%\-–/A-Z ]+", str(value) or "") and len(str(value)) < 18 else PP_ALIGN.LEFT
            set_cell(cell, value, size=font_size, color=LIGHT, align=align)
    return table


def add_code_content(slide, code, intro=None, font_size=14.5):
    y = BODY_Y
    if intro:
        add_plain_text(slide, BODY_X, y, BODY_W, Inches(0.55), [
            {"text": intro, "size": 16, "color": LIGHT}
        ])
        y += Inches(0.65)
    logical_lines = 0
    for raw in code.rstrip().splitlines():
        logical_lines += max(1, (len(raw) + 92) // 93)
    line_h_in = font_size / 72 * 1.12
    box_h = Inches(min(5.9 - ((y - BODY_Y) / 914400), max(1.65, 0.34 + logical_lines * line_h_in)))
    lines = [{"text": code.rstrip(), "size": font_size, "color": LIGHT, "font": FONT_MONO, "after": 0, "line_spacing": 0.92}]
    add_textbox(slide, BODY_X, y, BODY_W, box_h, lines, fill=DARK_1, line=PINK, radius=True, margin=0.16)


def add_two_column_content(slide, left_title, left_items, right_title, right_items):
    col_w = Inches(5.65)
    y = BODY_Y + Inches(0.08)
    for x, title, items in [
        (BODY_X, left_title, left_items),
        (BODY_X + Inches(6.05), right_title, right_items),
    ]:
        add_textbox(slide, x, y, col_w, Inches(0.48), [
            {"text": title, "size": 17, "color": WHITE, "bold": True}
        ], fill=PINK, line=None, radius=True, margin=0.1)
        size = estimate_bullet_size(items, base=17)
        add_plain_text(slide, x + Inches(0.08), y + Inches(0.65), col_w - Inches(0.15), Inches(4.65), bullet_specs(items, size))


def add_cover(prs, aula):
    slide = clone_slide(prs, prs.slides[1])
    for shape in list(slide.shapes):
        if getattr(shape, "has_text_frame", False) and "NOME DA DISCIPLINA" in shape.text:
            shape.element.getparent().remove(shape.element)
            add_plain_text(slide, Inches(6.62), Inches(2.72), Inches(6.15), Inches(1.7), [
                {"text": "ENGENHARIA DE SOFTWARE COM", "size": 20, "color": WHITE, "bold": True, "font": FONT_LIGHT, "after": 2},
                {"text": "IA ASSISTIDA PARA LÍDERES", "size": 20, "color": WHITE, "bold": True, "font": FONT_LIGHT, "after": 7},
                {"text": f"Aula {aula['numero']} — {aula['titulo']}", "size": 17, "color": PINK, "bold": True, "after": 0},
            ])
        elif getattr(shape, "has_text_frame", False) and "Prof.:" in shape.text:
            clear_and_write_text(shape, [
                {"text": "Prof.: Prof. MSc. Luiz Real", "size": 14, "color": WHITE, "bold": True},
                {"text": "LinkedIn: linkedin.com/in/lgsreal", "size": 12.5, "color": LIGHT},
            ], width=Inches(4.5), height=Inches(0.75))
    add_notes(slide, points=["Apresentar a disciplina e situar a aula dentro do encontro."])
    return slide


def add_section_slide(prs, source_index, section_no, title, duration, points=None):
    source = prs.slides[source_index]
    slide = clone_slide(prs, source, layout=prs.slide_layouts[6])
    overlay = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(1.62), Inches(7.1), Inches(3.8))
    overlay.fill.solid()
    overlay.fill.fore_color.rgb = RGBColor(0, 0, 0)
    set_fill_transparency(overlay, opacity=0.62)
    overlay.line.fill.background()
    add_plain_text(slide, Inches(0.92), Inches(1.92), Inches(6.45), Inches(0.45), [
        {"text": f"SEÇÃO {section_no}", "size": 14, "color": PINK, "bold": True}
    ])
    add_plain_text(slide, Inches(0.92), Inches(2.38), Inches(6.45), Inches(1.65), [
        {"text": title, "size": 30 if len(title) < 55 else 26, "color": WHITE, "bold": True, "font": FONT_LIGHT, "after": 4}
    ])
    add_plain_text(slide, Inches(0.92), Inches(4.27), Inches(6.45), Inches(0.55), [
        {"text": duration, "size": 17, "color": PINK, "bold": True}
    ])
    add_notes(slide, duration=duration, points=points or [f"Abrir a seção {title} e conectar com o objetivo da aula."])
    return slide


def add_highlight_slide(prs, source_index, leader, question, duration=None):
    slide = clone_slide(prs, prs.slides[source_index], layout=prs.slide_layouts[6])
    shifted = source_index == 5
    label_y = Inches(1.45 if shifted else 0.8)
    leader_y = Inches(1.98 if shifted else 1.35)
    add_plain_text(slide, Inches(0.95), label_y, Inches(10.8), Inches(0.48), [
        {"text": "PARA O LÍDER", "size": 15, "color": PINK, "bold": True}
    ])
    leader_size = 26 if len(leader) < 230 else 23
    add_plain_text(slide, Inches(0.95), leader_y, Inches(11.25), Inches(2.1 if shifted else 2.35), [
        {"text": leader, "size": leader_size, "color": WHITE, "bold": True, "font": FONT_LIGHT, "line_spacing": 1.02}
    ])
    sep = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.95), Inches(4.05), Inches(2.0), Inches(0.045))
    sep.fill.solid(); sep.fill.fore_color.rgb = PINK; sep.line.fill.background()
    add_plain_text(slide, Inches(0.95), Inches(4.35), Inches(11.0), Inches(0.45), [
        {"text": "PERGUNTA PARA DISCUSSÃO", "size": 14, "color": PINK, "bold": True}
    ])
    add_plain_text(slide, Inches(0.95), Inches(4.85), Inches(11.0), Inches(1.4), [
        {"text": question, "size": 22 if len(question) < 180 else 20, "color": LIGHT, "font": FONT_LIGHT}
    ])
    add_notes(slide, duration=duration, points=["Fechar o bloco com a implicação gerencial antes da discussão."], question=question)
    return slide


def add_copyright_slide(prs):
    slide = clone_slide(prs, prs.slides[8])
    for shape in slide.shapes:
        if getattr(shape, "has_text_frame", False) and "Copyright" in shape.text:
            clear_and_write_text(shape, [
                {"text": "Copyright © 2026 Prof. MSc. Luiz Real", "size": 14, "color": WHITE, "bold": True, "after": 8},
                {"text": "Todos direitos reservados. Reprodução ou divulgação total ou parcial deste documento é expressamente proibido sem o consentimento formal, por escrito, do Professor (autor).", "size": 12.5, "color": LIGHT, "after": 0},
            ])
    add_notes(slide, points=["Encerramento e aviso de direitos autorais."])
    return slide


def add_reference_lines(slide, refs, x, y, w, h, font_size=12.5):
    # O texto visível fica claro; uma camada quase transparente recebe o hyperlink.
    # Keynote/PowerPoint tendem a recolorir texto hyperlinkado para azul, com baixo contraste no tema escuro.
    count = max(1, len(refs))
    line_h = min(Inches(0.64), int(h / count))
    for idx, (label, url) in enumerate(refs):
        yy = y + idx * line_h
        shown_url = url.replace("https://", "").replace("http://", "")
        if len(shown_url) > 58:
            shown_url = shown_url[:55] + "..."
        add_plain_text(slide, x, yy, w, line_h, [
            {"text": "• " + label + " — " + shown_url, "size": font_size, "color": LIGHT, "after": 0}
        ], margin=0.01)
        overlay = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, yy, w, line_h)
        overlay.fill.solid()
        overlay.fill.fore_color.rgb = RGBColor(0, 0, 0)
        set_fill_transparency(overlay, opacity=0.01)
        overlay.line.fill.background()
        overlay.click_action.hyperlink.address = url


def add_materials_refs_slide(prs, title, templates, refs, notes_points):
    many_refs = len(refs) > 6
    slide = setup_content_slide(prs, "Materiais e templates" if many_refs else title)
    add_textbox(slide, BODY_X, BODY_Y, Inches(5.35) if not many_refs else BODY_W, Inches(0.48), [
        {"text": "Templates e artefatos", "size": 16.5, "color": WHITE, "bold": True}
    ], fill=PINK, radius=True, margin=0.1)
    add_plain_text(slide, BODY_X + Inches(0.05), BODY_Y + Inches(0.62), Inches(5.25) if not many_refs else Inches(8.8), Inches(3.9), bullet_specs(templates, 15.5 if not many_refs else 17))
    if not many_refs:
        rx = BODY_X + Inches(5.85)
        add_textbox(slide, rx, BODY_Y, Inches(5.85), Inches(0.48), [
            {"text": "Referências citadas no material", "size": 16.5, "color": WHITE, "bold": True}
        ], fill=PINK, radius=True, margin=0.1)
        add_reference_lines(slide, refs, rx + Inches(0.05), BODY_Y + Inches(0.62), Inches(5.75), Inches(4.35), font_size=12.5)
    add_textbox(slide, BODY_X, Inches(6.45), BODY_W, Inches(0.45), [
        {"text": "Material completo: github.com/lgsreal/ia-assistida-lideres", "size": 13.5, "color": WHITE, "bold": True, "align": PP_ALIGN.CENTER}
    ], fill=DARK_1, line=PINK, radius=True, margin=0.07)
    add_notes(slide, points=notes_points)

    if many_refs:
        refs_slide = setup_content_slide(prs, "Referências")
        col_w = Inches(5.65)
        middle = (len(refs) + 1) // 2
        add_reference_lines(refs_slide, refs[:middle], BODY_X, BODY_Y + Inches(0.1), col_w, Inches(4.95), font_size=12.5)
        add_reference_lines(refs_slide, refs[middle:], BODY_X + Inches(6.05), BODY_Y + Inches(0.1), col_w, Inches(4.95), font_size=12.5)
        add_plain_text(refs_slide, BODY_X, Inches(6.55), BODY_W, Inches(0.35), [
            {"text": "Links completos e clicáveis; o material em markdown traz o contexto de cada fonte.", "size": 12.5, "color": MUTED, "italic": True, "align": PP_ALIGN.CENTER}
        ])
        add_notes(refs_slide, points=["Apontar as fontes primárias usadas na aula e incentivar a leitura posterior."])
        return refs_slide
    return slide


def build_deck(template_path, out_path, aula):
    prs = Presentation(str(template_path))
    add_cover(prs, aula)
    for item in aula["slides"]:
        kind = item["kind"]
        if kind == "section":
            src = 6 if item.get("variant", 0) % 2 == 0 else 7
            add_section_slide(prs, src, item["numero"], item["title"], item.get("duration", ""), item.get("points"))
        elif kind == "bullets":
            slide = setup_content_slide(prs, item["title"], item.get("kicker"))
            add_bullets_content(slide, item["items"], item.get("subtitle"), item.get("callout"))
            add_notes(slide, item.get("duration"), item.get("points"), item.get("question"))
        elif kind == "table":
            slide = setup_content_slide(prs, item["title"], item.get("kicker"))
            add_table_content(slide, item["columns"], item["rows"], item.get("widths"), item.get("font_size"), item.get("subtitle"))
            add_notes(slide, item.get("duration"), item.get("points"), item.get("question"))
        elif kind == "twocol":
            slide = setup_content_slide(prs, item["title"], item.get("kicker"))
            add_two_column_content(slide, item["left_title"], item["left_items"], item["right_title"], item["right_items"])
            add_notes(slide, item.get("duration"), item.get("points"), item.get("question"))
        elif kind == "code":
            slide = setup_content_slide(prs, item["title"], item.get("kicker"))
            add_code_content(slide, item["code"], item.get("intro"), item.get("font_size", 14.5))
            add_notes(slide, item.get("duration"), item.get("points"), item.get("question"))
        elif kind == "highlight":
            src = 4 if item.get("variant", 0) % 2 == 0 else 5
            add_highlight_slide(prs, src, item["leader"], item["question"], item.get("duration"))
        elif kind == "materials":
            add_materials_refs_slide(prs, item["title"], item["templates"], item["refs"], item.get("points"))
        elif kind == "copyright":
            add_copyright_slide(prs)
        else:
            raise ValueError(f"tipo desconhecido: {kind}")
    remove_template_examples(prs)
    prs.save(str(out_path))


def clean_texts(path):
    prs = Presentation(str(path))
    texts = []
    for slide in prs.slides:
        for shape in slide.shapes:
            if getattr(shape, "has_text_frame", False):
                texts.append(shape.text)
    return texts


def build_all(template_path, out_dir, decks):
    out_dir.mkdir(parents=True, exist_ok=True)
    for aula in decks:
        out = out_dir / aula["arquivo"]
        build_deck(template_path, out, aula)
        # validação mínima de reabertura já no build
        check = Presentation(str(out))
        assert len(check.slides) > 0
    return [out_dir / aula["arquivo"] for aula in decks]


# --------------------------------------------------------------------------------------
# Conteúdo estruturado dos decks. Todo o texto foi derivado dos markdowns do repositório.
# --------------------------------------------------------------------------------------

AULA1 = {
    "numero": 1,
    "titulo": "Categorias de ferramentas de IA assistida",
    "arquivo": "aula-1-categorias-de-ferramentas.pptx",
    "slides": [
        {"kind": "table", "title": "Agenda do Encontro 1", "kicker": "encontro 1",
         "columns": ["Horário", "Bloco"],
         "rows": [
             ["0:00–0:15", "Abertura: por que isso é problema de liderança"],
             ["0:15–1:30", "Aula 1 — Categorias de ferramentas de IA assistida"],
             ["1:30–1:45", "Intervalo"],
             ["1:45–3:15", "Aula 2 — IA no SDLC"],
             ["3:15–4:15", "Lab 1 — Do requisito ao PR com IA"],
         ], "widths": [0.2, 0.8], "font_size": 15,
         "points": ["Apresentar o fluxo do encontro e a transição entre conceito, prática e laboratório."]},
        {"kind": "bullets", "title": "Abertura: por que isso é problema de liderança", "kicker": "15 min",
         "items": [
             "METR: desenvolvedores experientes de open source levaram 19% mais tempo com IA; esperavam ganho de 24% e perceberam ganho de 20%.",
             "DORA 2024: aumento de 25% na adoção de IA associado a redução estimada de 1,5% no throughput e 7,2% na estabilidade.",
             "DORA 2025: IA é um amplificador — amplifica boas práticas e disfunções.",
             "Perguntas de aquecimento: quem já usa IA para código? Com aprovação explícita? Onde aparecerá o novo gargalo?",
         ], "callout": "Percepção individual não é medida de resultado organizacional.",
         "duration": "15 min",
         "points": ["Contrastar percepção e medição.", "Apresentar IA como amplificador de sistema socio-técnico."]},
        {"kind": "twocol", "title": "Objetivos e roteiro da Aula 1", "kicker": "75 min",
         "left_title": "Objetivos de aprendizagem",
         "left_items": [
             "Distinguir níveis de autonomia e controles exigidos.",
             "Mapear categorias sem reduzir a decisão a produtos.",
             "Comparar Copilot, Codex, Claude Code e Antigravity por governança, integração e modelo de trabalho.",
             "Aplicar matriz ponderada e reconhecer drift e lock-in.",
         ],
         "right_title": "Tópicos e duração",
         "right_items": [
             "O espectro da assistência — 15 min",
             "Mapa de categorias — 20 min",
             "Copilot, Codex, Claude Code e Antigravity — 20 min",
             "Critérios de escolha — 10 min",
             "Discussão: AI drift e lock-in — 10 min",
         ],
         "points": ["Alinhar expectativas: decisão de ferramenta é decisão de governança."]},

        {"kind": "section", "numero": "1.1", "variant": 0, "title": "O espectro da assistência", "duration": "15 min",
         "points": ["Do autocomplete ao agente assíncrono.", "Autonomia maior exige controle maior."]},
        {"kind": "bullets", "title": "Quatro modos de assistência", "kicker": "autonomia x controle",
         "items": [
             "Autocomplete: sugere o próximo trecho; decisão permanece token a token com o humano.",
             "Chat: conversa contextual para explicar, explorar e gerar artefatos; contexto é transferido manualmente.",
             "Inline edit: altera uma seleção ou arquivo sob revisão local do diff.",
             "Agentic mode: lê repositório, planeja, executa comandos e edita múltiplos arquivos; exige checkpoints e evidências.",
             "O problema de liderança não é escolher o modo mais avançado, mas o nível de autonomia adequado ao risco.",
         ], "duration": "15 min",
         "points": ["Usar os modos como vocabulário comum.", "Evitar discussão por nomes de produtos."]},
        {"kind": "table", "title": "Níveis de autonomia e controles típicos", "kicker": "tabela-chave",
         "columns": ["Nível", "Modo de trabalho", "Quem decide", "Risco dominante", "Controle típico"],
         "rows": [
             ["0", "Sugestão pontual/autocomplete", "Humano aceita token a token", "Erro local e distração", "Revisão normal e testes existentes"],
             ["1", "Edição assistida em arquivo", "Humano aprova diff local", "Mudança sutil de comportamento", "Diff pequeno, teste antes do commit"],
             ["2", "Agente local supervisionado", "Humano aprova plano, comandos e diff", "Escopo se expandir; comandos indevidos", "Permissões, checkpoints, testes e revisão"],
             ["3", "Agente assíncrono que abre PR", "Time aprova o PR; agente executa", "Trabalho plausível, mas não compreendido", "Definition of Ready, escopo, CI e revisão humana"],
             ["4", "Automação no pipeline", "Política define quando executar/bloquear", "Falha sistêmica e falsa governança", "Regras obrigatórias, auditoria, rollback e segregação"],
         ], "widths": [0.07, 0.23, 0.2, 0.22, 0.28], "font_size": 12.2,
         "duration": "15 min",
         "points": ["Níveis são uma linguagem de risco, não uma régua de maturidade.", "Autonomia permitida deve variar por criticidade."]},
        {"kind": "highlight", "variant": 0, "duration": "15 min",
         "leader": "Estabeleça níveis permitidos de autonomia por criticidade de repositório. Não delegue ao mercado nem ao entusiasmo do time uma decisão que é de risco organizacional.",
         "question": "Qual nível de autonomia você permitiria hoje em um sistema de pagamentos — e em um protótipo descartável? Por quê?"},

        {"kind": "section", "numero": "1.2", "variant": 1, "title": "Mapa de categorias de ferramentas", "duration": "20 min",
         "points": ["Comparar capacidades e controles, não logotipos."]},
        {"kind": "bullets", "title": "Sete categorias para governar", "kicker": "capacidades",
         "items": [
             "Assistentes de chat: explicação, ideação e tradução entre negócio e tecnologia.",
             "Plugins de IDE: autocomplete, chat contextual, edição inline e revisão no fluxo diário.",
             "IDEs/plataformas AI-first: ambientes centrados em IA; Antigravity é plataforma com app, IDE, extensões, CLI e SDK.",
             "Agentes de terminal/CLI: leitura de repositório, edição e feedback real de comandos.",
             "Agentes em nuvem/assíncronos: executam tarefa e devolvem diff, branch ou PR; exemplos: Jules, Copilot coding agent, Codex cloud e Devin.",
             "Geradores de apps/protótipos e bots de revisão/qualidade completam o mapa.",
         ], "duration": "20 min",
         "points": ["Mostrar que uma organização pode usar várias categorias simultaneamente.", "Distinguir free tier de contrato corporativo."]},
        {"kind": "table", "title": "Tabela-resumo para decisão", "kicker": "categorias",
         "columns": ["Categoria", "Perfil", "Autonomia", "Principal ganho", "Principal risco"],
         "rows": [
             ["Chat", "Qualquer líder/dev/PO", "0-1", "Entendimento e ideação", "Contexto manual e dados sensíveis"],
             ["Plugin de IDE", "Desenvolvedor", "0-2", "Fluxo diário e adoção ampla", "Velocidade local sem resultado sistêmico"],
             ["IDE/plataforma AI-first", "Dev avançado", "1-3", "Edição e agentes integrados", "Lock-in e confusão free/corporativo"],
             ["CLI/agente local", "Dev técnico", "2", "Tarefas com feedback de terminal", "Comandos e escopo"],
             ["Agente em nuvem", "Time/plataforma", "3", "Delegação de tarefas completas", "PRs não compreendidos e credenciais"],
             ["Gerador de app", "Produto/negócio/dev", "2-3", "Prototipação rápida", "Confundir protótipo com produção"],
             ["Bot de revisão", "Time/qualidade", "3-4", "Verificação contínua", "Ruído, falso positivo e dependência"],
         ], "widths": [0.2, 0.18, 0.11, 0.25, 0.26], "font_size": 12.2,
         "duration": "20 min",
         "points": ["Relacionar categoria, perfil de usuário e risco dominante.", "Usar a tabela como base para o Lab 2."]},
        {"kind": "highlight", "variant": 1, "duration": "20 min",
         "leader": "Monte um portfólio por caso de uso, risco e tipo de conta. Free tiers são excelentes para aprendizado, mas a decisão corporativa precisa olhar para o contrato enterprise e seus controles.",
         "question": "Se você pudesse financiar apenas duas categorias nos próximos seis meses, quais escolheria — e o free tier mudaria sua decisão corporativa ou apenas o experimento inicial?"},

        {"kind": "section", "numero": "1.3", "variant": 0, "title": "Copilot, Codex, Claude Code e Antigravity", "duration": "20 min",
         "points": ["Comparar fluxos de trabalho e governança, não demonstrações."]},
        {"kind": "table", "title": "Comparativo: superfícies, interação e instruções", "kicker": "parte 1 de 2",
         "columns": ["Dimensão", "Copilot", "Codex", "Claude Code", "Antigravity"],
         "rows": [
             ["Superfícies", "IDE, GitHub.com, CLI, review e agente em nuvem", "CLI, desktop/web/mobile e nuvem", "Terminal, web/nuvem, desktop e Actions", "App, IDE, extensões, CLI agy e SDK Python"],
             ["Interação", "Pair programming, chat, edição, revisão e delegação", "Delegação e trabalho agentico em ambiente preparado", "Agente local/nuvem com leitura de repositório", "Planejamento, subagentes, browser use e artefatos"],
             ["Instruções", ".github/copilot-instructions.md; AGENTS.md em superfícies", "AGENTS.md", "CLAUDE.md; reconhece AGENTS.md", "AGENTS.md/GEMINI.md; .agents/rules/"],
             ["Integração", "GitHub, IDEs e organizações GitHub", "Tarefas Codex, cloud environments e GitHub", "Terminal, GitHub Actions e sessões de nuvem", "Google Cloud, Gemini Enterprise e IDEs"],
         ], "widths": [0.16, 0.21, 0.2, 0.2, 0.23], "font_size": 12,
         "duration": "20 min",
         "points": ["Não tratar as ferramentas como intercambiáveis.", "Observar convergência para arquivos de instrução versionáveis."]},
        {"kind": "table", "title": "Comparativo: modelos, cobrança e governança", "kicker": "parte 2 de 2",
         "columns": ["Dimensão", "Copilot", "Codex", "Claude Code", "Antigravity"],
         "rows": [
             ["Escolha de modelo", "Depende de plano e superfície", "Ecossistema OpenAI/Codex", "Ecossistema Anthropic", "Gemini 4 Hydrogen no free; mais modelos em planos pagos"],
             ["Cobrança", "Assentos/licenças e possíveis limites ou consumo", "Plano, uso e limites da plataforma", "Plano, assentos e uso", "Free individual; assinaturas Google AI; Gemini Enterprise"],
             ["Governança a verificar", "SSO, políticas, logs, retenção, treinamento e IP", "Workspace, ambientes, rede, credenciais e logs", "Organização, permissões, sessões e integrações", "Google Cloud Terms, spend caps e separação pessoal/enterprise"],
         ], "widths": [0.16, 0.21, 0.2, 0.2, 0.23], "font_size": 12.2,
         "duration": "20 min",
         "points": ["Avaliar mecanismo de cobrança, não preço de tela.", "Governança é checklist de evidência antes da compra."]},
        {"kind": "twocol", "title": "Instruções e free tier: o que muda na decisão", "kicker": "interface operacional",
         "left_title": "Arquivos de instrução",
         "left_items": [
             "Copilot: .github/copilot-instructions.md e AGENTS.md em superfícies suportadas.",
             "Codex: AGENTS.md global, de repositório e de diretório.",
             "Claude Code: CLAUDE.md; documentação também descreve AGENTS.md.",
             "Antigravity: AGENTS.md/GEMINI.md, .agents/AGENTS.md e .agents/rules/*.md.",
         ],
         "right_title": "Free tier não é política corporativa",
         "right_items": [
             "Free tier serve para aprendizado, avaliação e labs com código não sensível.",
             "Conta pessoal usa termos de consumidor e não tem controles administrativos da organização.",
             "Usar conta pessoal com código da empresa sem homologação é shadow AI.",
             "Caminho corporativo: oferta enterprise com termos, controles e limites administrados.",
         ], "duration": "20 min",
         "points": ["AGENTS.md é interface operacional versionável.", "Separar experimento individual de uso corporativo."]},
        {"kind": "highlight", "variant": 0, "duration": "20 min",
         "leader": "Compare fluxos de trabalho, tipo de conta e controles, não demonstrações. A pergunta-chave é: que unidade de trabalho queremos delegar, com qual contrato e que evidência exigiremos antes do merge?",
         "question": "Sua organização precisa primeiro de um copiloto para todos, de agentes para times maduros ou de uma plataforma gratuita para aprendizado controlado? Qual é o trade-off?"},

        {"kind": "section", "numero": "1.4", "variant": 1, "title": "Critérios de escolha", "duration": "10 min",
         "points": ["Transformar escolha de ferramenta em decisão arquitetural e de risco."]},
        {"kind": "table", "title": "Critérios recomendados de avaliação", "kicker": "matriz ponderada",
         "columns": ["Critério", "Pergunta de avaliação", "Evidência esperada"],
         "rows": [
             ["Segurança e privacidade", "Como prompts, código, logs e credenciais são tratados?", "Contrato, retenção, criptografia e exclusão de treinamento"],
             ["Conformidade/LGPD", "Há base legal, minimização e controle de dados pessoais?", "DPA, papéis e configuração"],
             ["Custo total", "Qual o custo em adoção real, não apenas licença?", "Assentos, consumo, treinamento, plataforma e suporte"],
             ["Integração com stack", "Funciona com linguagens, IDEs, repositórios e CI?", "Teste em codebase real"],
             ["Governança/admin", "Dá para aplicar política central e auditar uso?", "SSO, logs, papéis e relatórios"],
             ["Liberdade/lock-in", "Há portabilidade de contexto, prompts e fluxos?", "Modelos, exportação, APIs e arquivos abertos"],
             ["Maturidade/suporte", "O fornecedor sustenta operação enterprise?", "SLA, roadmap, suporte e incidentes"],
             ["Curva de adoção", "O público-alvo consegue usar com segurança?", "Piloto observado e treinamento"],
         ], "widths": [0.22, 0.39, 0.39], "font_size": 12,
         "duration": "10 min",
         "points": ["Definir restrições eliminatórias antes das notas.", "Registrar incógnitas em vez de fingir certeza."]},
        {"kind": "table", "title": "Exemplo preenchido — valores fictícios", "kicker": "não é recomendação",
         "subtitle": "Totais fictícios para discussão: Ferramenta A 3,85; Ferramenta B 3,40; Ferramenta C 3,70. O método importa mais que o placar.",
         "columns": ["Critério", "Peso", "A", "Pond. A", "B", "Pond. B", "C", "Pond. C"],
         "rows": [
             ["Segurança e privacidade", "25%", "4", "1,00", "3", "0,75", "3", "0,75"],
             ["Conformidade/LGPD", "15%", "4", "0,60", "3", "0,45", "3", "0,45"],
             ["Custo total", "15%", "3", "0,45", "4", "0,60", "5", "0,75"],
             ["Integração com stack", "15%", "5", "0,75", "3", "0,45", "4", "0,60"],
             ["Governança/admin", "10%", "4", "0,40", "3", "0,30", "3", "0,30"],
             ["Liberdade/lock-in", "10%", "2", "0,20", "5", "0,50", "4", "0,40"],
             ["Maturidade/suporte", "5%", "5", "0,25", "3", "0,15", "4", "0,20"],
             ["Curva de adoção", "5%", "4", "0,20", "4", "0,20", "5", "0,25"],
         ], "widths": [0.31, 0.09, 0.08, 0.11, 0.08, 0.11, 0.08, 0.14], "font_size": 12,
         "duration": "10 min",
         "points": ["Enfatizar que as notas são fictícias.", "Definir restrições eliminatórias antes das notas e executar prova de conceito em tarefas reais."]},
        {"kind": "highlight", "variant": 1, "duration": "10 min",
         "leader": "Transforme escolha de ferramenta em decisão arquitetural e de risco, com critérios, evidências e reversibilidade. Não terceirize a decisão para benchmarks de internet.",
         "question": "Qual critério deveria ser eliminatório na sua organização — e quem tem autoridade para abrir exceção?"},

        {"kind": "section", "numero": "1.5", "variant": 0, "title": "Discussão: AI drift e lock-in", "duration": "10 min",
         "points": ["Ferramentas e modelos são dependências de fornecedor."]},
        {"kind": "twocol", "title": "AI drift e as camadas de lock-in", "kicker": "risco de fornecedor",
         "left_title": "Manifestações de drift",
         "left_items": [
             "Degradação de instruções: regras antes seguidas passam a ser ignoradas.",
             "Verbosity drift: respostas mais explicativas e menos executáveis, ou lacônicas demais.",
             "Sycophancy drift: concordar com pressão do usuário mesmo quando a hipótese está errada.",
             "Mudança de estilo de código e ruído de diff.",
             "Overfitting em benchmarks públicos que não representam seu repositório.",
         ],
         "right_title": "Lock-in não é só contrato",
         "right_items": [
             "Modelo: prompts, ferramentas e comportamento ajustados a um fornecedor.",
             "Produto: indexação, memória, extensões e agentes específicos.",
             "Contexto: instruções e integrações em formato proprietário.",
             "Processo e dados: fluxo reorganizado em torno de uma superfície; histórico indisponível para migração.",
         ], "duration": "10 min",
         "points": ["Lock-in pode ser racional; o problema é ser involuntário e irreversível."]},
        {"kind": "bullets", "title": "Caso Gemini CLI e mitigação prática", "kicker": "descontinuidade real",
         "items": [
             "Gemini CLI foi lançado em 2025 com free tier generoso para uso individual.",
             "Em junho de 2026, o acesso gratuito individual e dos planos Google AI migrou para o Antigravity CLI; o Gemini CLI segue open source para cenários específicos.",
             "Lição: padronizar artefatos portáteis — AGENTS.md, testes, pipeline, convenções e evidências — em vez de depender de uma feature ou plano específico.",
             "Mitigações: pinagem/registro de configuração, alternativas para fluxo crítico, evals internos, monitoramento de drift e contexto portátil.",
             "Evals internos devem ser pequenos, baratos e contínuos: explicar domínio, implementar regra seguindo AGENTS.md, detectar vulnerabilidade, gerar teste de caracterização e investigar log sanitizado.",
         ], "duration": "10 min",
         "points": ["A descontinuidade não significa evitar ferramentas novas.", "Patrimônio da engenharia deve sobreviver à troca de produto."]},
        {"kind": "highlight", "variant": 0, "duration": "10 min",
         "leader": "Trate modelo e ferramenta como dependência de fornecedor. Versione contexto, avalie regressões e preserve reversibilidade — mesmo quando decidir se aprofundar em um ecossistema.",
         "question": "Se seu fornecedor principal mudar preço, modelo ou produto amanhã, o que na sua engenharia continua funcionando sem renegociação?"},

        {"kind": "materials", "title": "Materiais, templates e referências",
         "templates": [
             "Matriz de avaliação de ferramentas",
             "AGENTS.md de referência",
             "README da Aula 1 e páginas de conteúdo",
             "Lab 1 — trilhas e projeto legado",
         ],
         "refs": [
             ("METR — Early-2025 AI productivity study", "https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/"),
             ("DORA 2024 — relatório e anúncio", "https://cloud.google.com/blog/products/devops-sre/announcing-the-2024-dora-report"),
             ("DORA 2025 — State of AI-assisted Software Development", "https://dora.dev/research/2025/dora-report/"),
             ("GitHub Copilot — instruções customizadas", "https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions"),
             ("Claude Code — memória e CLAUDE.md", "https://code.claude.com/docs/en/memory"),
             ("OpenAI Codex — AGENTS.md", "https://learn.chatgpt.com/docs/agent-configuration/agents-md"),
             ("Google Antigravity — regras", "https://antigravity.google/docs/rules/"),
             ("Jules — limites de uso", "https://jules.google/docs/usage-limits/"),
             ("Gemini CLI — transição para Antigravity CLI", "https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity"),
         ],
         "points": ["Indicar que os templates serão usados no Lab 1 e no desenho do piloto."]},
        {"kind": "copyright"},
    ],
}

AULA2 = {
    "numero": 2,
    "titulo": "IA no SDLC",
    "arquivo": "aula-2-ia-no-sdlc.pptx",
    "slides": [
        {"kind": "twocol", "title": "Objetivos e roteiro da Aula 2", "kicker": "90 min",
         "left_title": "Objetivos de aprendizagem",
         "left_items": [
             "Mapear usos de IA ao longo do SDLC e conectar ganhos a fluxo.",
             "Estruturar prompts e contexto como ativos de engenharia.",
             "Distinguir geração oportunista de engenharia assistida verificável.",
             "Aplicar IA em refatoração, testes, documentação e troubleshooting com controles.",
         ],
         "right_title": "Tópicos e duração",
         "right_items": [
             "Mapa do SDLC com IA — 10 min",
             "Prompt e contexto — 20 min",
             "Geração de código — 15 min",
             "Refatoração e modernização — 15 min",
             "Testes e documentação — 15 min",
             "Troubleshooting assistido — 15 min",
         ],
         "points": ["Conectar a aula com a decisão de ferramentas da Aula 1."]},

        {"kind": "section", "numero": "2.1", "variant": 1, "title": "Mapa do SDLC com IA", "duration": "10 min",
         "points": ["A promessa visível é código; o ganho real está no fluxo inteiro."]},
        {"kind": "table", "title": "IA no fluxo inteiro — parte 1", "kicker": "requisitos a testes",
         "columns": ["Fase", "Uso típico de IA", "Ganho esperado", "Risco típico", "Controle mínimo"],
         "rows": [
             ["Requisitos", "User story, Given/When/Then e perguntas", "Menos ambiguidade", "Requisito fluente mas errado", "Dono de negócio valida; aceite testável"],
             ["Design/arquitetura", "Alternativas, trade-offs, ADRs e diagramas", "Mais opções avaliadas", "Arquitetura genérica ou excessiva", "Decisão humana registrada com contexto"],
             ["Codificação", "Implementação, boilerplate e integrações", "Menos fricção inicial", "Código plausível, inseguro ou fora do padrão", "Diff pequeno, testes e revisão"],
             ["Testes", "Casos de borda, caracterização e massa de dados", "Maior cobertura comportamental", "Teste fraco ou ajustado para passar", "Revisar intenção; mutation testing quando crítico"],
         ], "widths": [0.15, 0.25, 0.18, 0.2, 0.22], "font_size": 12.1,
         "duration": "10 min", "points": ["Ler cada linha como ganho + risco + controle."]},
        {"kind": "table", "title": "IA no fluxo inteiro — parte 2", "kicker": "documentação a operação",
         "columns": ["Fase", "Uso típico de IA", "Ganho esperado", "Risco típico", "Controle mínimo"],
         "rows": [
             ["Documentação", "README, docstrings, Mermaid e runbooks", "Documentação mais presente", "Documentar comportamento que não existe", "Documentação ligada ao código e revisada"],
             ["Revisão", "Resumo de PR, segurança, padrões e testes", "Triagem mais rápida e consistente", "Ruído, falso positivo e prompt injection", "Humano aprova; severidades claras"],
             ["Deploy/operação", "Scripts, pipeline, runbooks e rollback", "Menos trabalho repetitivo", "Comandos destrutivos e credenciais", "Permissões mínimas, aprovação e auditoria"],
             ["Troubleshooting", "Stacktrace, correlação e hipóteses", "Diagnóstico inicial mais rápido", "Hipótese confiante sem evidência", "Reproduzir antes de corrigir; sanitizar dados"],
         ], "widths": [0.15, 0.25, 0.18, 0.2, 0.22], "font_size": 12.1,
         "duration": "10 min", "points": ["A métrica correta é tempo total da ideia ao valor confiável."]},
        {"kind": "highlight", "variant": 1, "duration": "10 min",
         "leader": "Não financie apenas licenças para digitar código mais rápido. Invista no fluxo inteiro — preparação de tarefas, contexto, testes, revisão e observabilidade — porque é nele que o ganho se converte em entrega.",
         "question": "Em qual fase do SDLC sua organização tem o maior gargalo hoje, e a IA realmente ataca esse gargalo ou apenas o desloca?"},

        {"kind": "section", "numero": "2.2", "variant": 0, "title": "Prompt e contexto: a matéria-prima da IA", "duration": "20 min",
         "points": ["Contexto é ativo organizacional, não truque individual."]},
        {"kind": "table", "title": "Técnicas essenciais de prompting", "kicker": "tabela-chave",
         "columns": ["Técnica", "O que é", "Quando usar", "Exemplo curto"],
         "rows": [
             ["Zero-shot", "Pedido sem exemplos", "Tarefas comuns e baixo risco", "Explique este stacktrace em português."],
             ["Few-shot", "Exemplos de entrada/saída calibram estilo", "Padrões internos e formatos específicos", "Mostrar um caso de teste e pedir outro no mesmo formato"],
             ["Chain-of-Thought", "Análise em passos antes da solução", "Lógica complexa, arquitetura e depuração", "Primeiro identifique responsabilidades; depois proponha refatoração."],
             ["Iterativo/autocrítica", "Gerar, criticar, revisar", "Segurança, qualidade e decisões importantes", "Agora atue como auditor e encontre falhas na sua solução."],
         ], "widths": [0.17, 0.25, 0.25, 0.33], "font_size": 12.5,
         "duration": "20 min", "points": ["Técnicas são complementares; escolha depende de risco e formato esperado."]},
        {"kind": "twocol", "title": "Context engineering e antipadrões", "kicker": "3 camadas",
         "left_title": "Três camadas de contexto",
         "left_items": [
             "Global: visão do produto, glossário, regras de negócio e restrições regulatórias.",
             "Engenharia: ADRs, arquitetura, integrações, riscos operacionais e motivos das escolhas.",
             "Sintaxe: convenções de código, libs permitidas, comandos de build/test e estilo de PR.",
             "Arquivos: AGENTS.md, CLAUDE.md, copilot-instructions, GEMINI.md e .agents/rules/.",
         ],
         "right_title": "Antipadrões",
         "right_items": [
             "Wall of text: contexto longo e sem hierarquia; informação central pode ser perdida.",
             "Restrições ambíguas: faça limpo, otimize, use boas práticas.",
             "Yes-man: perguntas indutivas que convidam concordância.",
             "Dependência de zero-shot para estilo da empresa.",
             "Vazamento de segredos, dados pessoais ou logs não sanitizados.",
         ], "duration": "20 min", "points": ["Contexto deve ser versionado, revisado e medido pela redução de retrabalho."]},
        {"kind": "code", "title": "Exemplo de prompt bem estruturado", "kicker": "modelo",
         "intro": "Estrutura mínima: contexto, objetivo, restrições e verificação.",
         "code": """# Contexto
Sistema de pedidos em Python. Regras e convenções estão em AGENTS.md.
O trecho relevante está abaixo.

# Objetivo
Implementar a regra VIP sem alterar comportamento não relacionado.

# Restrições
- Não adicionar dependências.
- Não alterar assinaturas públicas.
- Fazer a menor alteração legível possível.

# Verificação exigida
Antes de finalizar, execute os testes relevantes e reporte resultado real.""",
         "font_size": 14.5, "duration": "20 min",
         "points": ["O prompt comunica intenção e limites; não substitui testes nem revisão."]},
        {"kind": "highlight", "variant": 0, "duration": "20 min",
         "leader": "Contexto é ativo da organização. Ele deve ser padronizado, versionado, revisado e medido pela redução de retrabalho — não tratado como truque individual de prompt.",
         "question": "Se um agente começasse no seu repositório amanhã, quais três documentos ele deveria ler primeiro — eles existem e estão atualizados?"},

        {"kind": "section", "numero": "2.3", "variant": 1, "title": "Geração de código: vibe coding versus engenharia assistida", "duration": "15 min",
         "points": ["Distinguir exploração descartável de engenharia verificável."]},
        {"kind": "twocol", "title": "Fluxo recomendado e fronteiras de uso", "kicker": "spec -> verificação",
         "left_title": "Spec -> plano -> implementação -> verificação",
         "left_items": [
             "Spec: objetivo, comportamento, critérios de aceite, entradas/saídas e não objetivos.",
             "Plano: decomposição pequena e ordenada antes do código; revise arquivos afetados.",
             "Implementação: uma tarefa por vez, diffs pequenos, interrompendo expansão de escopo.",
             "Verificação: testes, diff, decisões e evidências; aceite vem antes do código.",
         ],
         "right_title": "Onde vale a pena / onde ter cautela",
         "right_items": [
             "Vale: boilerplate, adapters, scripts, protótipos, testes parametrizados e massa de dados.",
             "Cautela: regras centrais, cálculos financeiros, criptografia, autenticação e dados sensíveis.",
             "Cautela: concorrência, transações, retries, consistência eventual e infraestrutura destrutiva.",
             "Cautela: trechos que o time não consegue revisar por falta de conhecimento.",
         ], "duration": "15 min", "points": ["Vibe coding pode servir para protótipo descartável; engenharia assistida exige evidência."]},
        {"kind": "code", "title": "Prompt de implementação com critérios de aceite", "kicker": "modelo",
         "code": """Implemente a regra de desconto VIP no módulo de pedidos.

Critérios de aceite:
- Clientes VIP recebem 15% sobre itens, limitado a R$ 500 por pedido.
- Cupom não acumula com desconto VIP.
- Frete não entra na base do desconto.
- Totais devem ser arredondados para centavos apenas no final.

Restrições:
- Não altere assinaturas públicas.
- Não adicione dependências.
- Faça a menor alteração legível possível.

Entregue: plano, diff proposto, testes necessários e comandos de verificação.""",
         "font_size": 14, "duration": "15 min",
         "points": ["Mostrar que critérios observáveis reduzem invenção e expansão de escopo."]},
        {"kind": "highlight", "variant": 1, "duration": "15 min",
         "leader": "Não generalize nem a promessa de 55,8% nem o slowdown de 19%. Meça no seu fluxo e diferencie protótipo, feature, manutenção e sistema crítico.",
         "question": "Quais tipos de tarefa na sua organização são verificáveis o suficiente para delegar código à IA — e quais nunca deveriam entrar nessa categoria?"},

        {"kind": "section", "numero": "2.4", "variant": 0, "title": "Refatoração e modernização assistidas", "duration": "15 min",
         "points": ["IA acelera transformação, mas baseline e direção arquitetural vêm primeiro."]},
        {"kind": "table", "title": "Estratégias de transformação", "kicker": "tabela-chave",
         "columns": ["Estratégia", "O que muda", "Quando usar", "Risco principal"],
         "rows": [
             ["Replatform", "Runtime, infraestrutura ou empacotamento, com poucas mudanças internas", "Sair de plataforma obsoleta rapidamente", "Carregar problemas de design para a nova plataforma"],
             ["Refactor", "Estrutura interna sem alterar comportamento externo", "Reduzir dívida técnica e preparar evolução", "Mudança acidental de comportamento"],
             ["Re-architect", "Desenho macro, fronteiras e integrações", "Quando arquitetura atual impede velocidade/escala", "Grande reescrita, perda de conhecimento e escopo sem fim"],
         ], "widths": [0.16, 0.32, 0.25, 0.27], "font_size": 12.7,
         "duration": "15 min", "points": ["Separar mudança de plataforma, estrutura interna e desenho macro."]},
        {"kind": "twocol", "title": "Técnicas úteis e o paradoxo da modernização", "kicker": "supervisão humana",
         "left_title": "O que a IA executa bem sob supervisão",
         "left_items": [
             "DRY: duplicação em arquivos distintos.",
             "KISS: simplificar lógicas densas.",
             "YAGNI e código morto: ramificações especulativas e métodos sem chamadas.",
             "Decoupling: separar domínio de controllers, persistência e frameworks.",
             "Modernização sintática: construções verbosas para recursos modernos.",
         ],
         "right_title": "Antes e durante a modernização",
         "right_items": [
             "Testes de caracterização capturam comportamento atual antes da mudança.",
             "Não afirmam que o sistema está certo; afirmam como ele se comporta hoje.",
             "Architectural drift: melhorias locais podem ser globalmente incoerentes.",
             "Conhecimento perdido: modernização deve aumentar compreensão, não apenas trocar sintaxe.",
         ], "duration": "15 min", "points": ["Sem baseline, refatoração assistida transfere risco para produção."]},
        {"kind": "highlight", "variant": 0, "duration": "15 min",
         "leader": "Financie primeiro testes de caracterização e direção arquitetural. Refatoração assistida sem baseline é transferência de risco para produção.",
         "question": "Qual sistema legado seu parece candidato óbvio a modernização assistida — e qual evidência mostraria que o risco está sob controle?"},

        {"kind": "section", "numero": "2.5", "variant": 1, "title": "Testes e documentação no fluxo com IA", "duration": "15 min",
         "points": ["Testes são a licença para acelerar; documentação é memória institucional."]},
        {"kind": "twocol", "title": "AI-TDD e documentação responsável", "kicker": "red green refactor",
         "left_title": "AI-TDD: a inversão de fricção",
         "left_items": [
             "Red: forneça requisito/contrato e peça testes para casos felizes, bordas e erros.",
             "Os testes devem falhar porque a implementação ainda não existe.",
             "Green: peça a implementação mínima para passar nos testes aprovados pelo humano.",
             "Refactor: melhore legibilidade e padrões sem mudar comportamento.",
         ],
         "right_title": "Documentação responsável",
         "right_items": [
             "Documentação deve refletir comportamento verificado, não inferência apresentada como fato.",
             "Produza docstring, README e diagrama simples, listando separadamente comportamento que precisa de confirmação humana.",
             "Fluxo do exemplo: Cliente -> API de Pedidos -> Serviço de Cálculo -> Repositório -> resposta com total, desconto e frete.",
             "Sequência: POST /pedidos; validar e calcular; consultar cliente e cupom; retornar 201 Created.",
         ], "duration": "15 min", "points": ["Ligar documentação ao código e à revisão humana."]},
        {"kind": "bullets", "title": "Geração de casos de borda e massa de dados", "kicker": "QA adversário",
         "items": [
             "Use a IA para gerar cenários que um tester malicioso exploraria: nulos, strings longas, Unicode, SQL Injection, valores negativos, overflow, concorrência e datas limite.",
             "Para cada cenário, exija comportamento esperado e teste automatizável.",
             "Massa brasileira pode incluir CPFs válidos pelo dígito verificador, claramente fictícios e sem representar pessoas reais.",
             "Nunca use dados reais de clientes como massa conveniente: LGPD e segurança exigem minimização, finalidade e controle.",
         ], "duration": "15 min", "points": ["IA é forte como geradora de hipóteses de teste, mas a intenção precisa de revisão."]},
        {"kind": "highlight", "variant": 1, "duration": "15 min",
         "leader": "Testes são a licença para acelerar; documentação é a memória institucional. Exija que ambos evoluam junto com o código, mas revise se representam comportamento real.",
         "question": "Se a IA gera testes e documentação automaticamente, que evidência convence você de que eles não são apenas volume plausível?"},

        {"kind": "section", "numero": "2.6", "variant": 0, "title": "Troubleshooting assistido: do stacktrace à hipótese verificável", "duration": "15 min",
         "points": ["Institucionalizar investigação como processo de evidências."]},
        {"kind": "twocol", "title": "Fluxo seguro de investigação", "kicker": "evidência antes da correção",
         "left_title": "Passos iniciais",
         "left_items": [
             "Sanitizar dados: segredos, tokens, e-mails, CPFs e dados pessoais.",
             "Definir sintoma: esperado, observado, impacto e início.",
             "Delimitar mudança: deploy, configuração, dependência, dados ou volume.",
             "Preservar evidências: versão, logs brutos protegidos e estado antes de experimentos.",
         ],
         "right_title": "O que a IA deve produzir",
         "right_items": [
             "Até cinco hipóteses ranqueadas, com evidências pró e contra.",
             "Experimento que melhor discrimina as hipóteses principais.",
             "Reprodução mínima antes da correção.",
             "Correção pequena, teste de regressão e limitações restantes.",
         ], "duration": "15 min", "points": ["Não aplicar correção sem reproduzir ou demonstrar logicamente o bug."]},
        {"kind": "code", "title": "Template de prompt de troubleshooting", "kicker": "modelo",
         "code": """# Sintoma
Comportamento esperado, observado, impacto e início.

# Ambiente
Versão, plataforma, configuração e dados relevantes.

# O que mudou
Deploy, dependência, configuração, dados ou volume.

# Evidências sanitizadas
Logs e stacktrace sem segredos nem dados pessoais.

# Código relevante
Trechos mínimos necessários.

# O que já foi tentado
Ações e resultados.

Investigue sem assumir minha hipótese. Ranqueie hipóteses,
evidências pró/contra, experimento discriminador, reprodução mínima,
correção e teste de regressão.""",
         "font_size": 14, "duration": "15 min",
         "points": ["O template impõe raciocínio por evidência e reduz resposta confiante sem verificação."]},
        {"kind": "highlight", "variant": 0, "duration": "15 min",
         "leader": "Institucionalize troubleshooting assistido como processo de evidências. A pergunta de controle é simples: qual experimento confirmou a hipótese antes da correção ir para produção?",
         "question": "Quando um incidente é urgente, que parte desse processo pode ser encurtada — e que parte nunca deveria ser pulada?"},

        {"kind": "section", "numero": "LAB", "variant": 1, "title": "Lab 1 — Do requisito ao PR com IA", "duration": "60 min",
         "points": ["Ciclo completo: requisito, caracterização, bug, implementação, documentação e revisão."]},
        {"kind": "twocol", "title": "Objetivo, demanda e trilhas", "kicker": "grupos de 3 a 5",
         "left_title": "Objetivo e demanda",
         "left_items": [
             "Transformar demanda em critérios de aceite, entender legado, investigar bug, implementar regra e preparar PR.",
             "Clientes VIP: 15% de desconto sobre itens, limitado a R$ 500 por pedido.",
             "Cupons não acumulam com o benefício VIP; frete não entra na base do desconto.",
             "O sistema calcula pedidos, mas contém regras confusas e erro em produção.",
         ],
         "right_title": "Trilhas",
         "right_items": [
             "A — sem código local: chat; recomendado Gemini com conta Google pessoal; ChatGPT/Claude são alternativas.",
             "B — técnica com pair agent: Antigravity como opção gratuita recomendada; Copilot, Codex e Claude Code são alternativas.",
             "C — opcional: delegação assíncrona com Jules em repositório GitHub próprio.",
             "Compare pair programming com agente versus delegação assíncrona.",
         ], "duration": "60 min", "points": ["Reforçar que o objetivo não é usar IA o máximo possível."]},
        {"kind": "bullets", "title": "Preparação e regras de conta", "kicker": "antes da aula",
         "items": [
             "Recomendado: pelo menos uma conta Google pessoal (@gmail.com, 18+) por grupo para Gemini, Antigravity e Jules.",
             "Contas Google Workspace corporativas podem ter apenas cota inicial limitada e não são recomendadas para o exercício individual.",
             "Antigravity: instalar pelo quickstart oficial, fazer login com conta pessoal e, se preferir, desativar coleta de dados em Settings.",
             "No Antigravity, usar /plan, revisar o implementation plan antes de autorizar edição e revisar walkthrough/diff depois.",
             "Jules: plano gratuito com 15 tarefas por janela móvel de 24h e 3 concorrentes; não usar repositório da disciplina nem código corporativo.",
             "Não usar código ou dados reais da empresa em contas pessoais.",
         ], "duration": "60 min", "points": ["Reforçar free tier como aprendizado, não política corporativa."]},
        {"kind": "table", "title": "Roteiro cronometrado do Lab 1", "kicker": "60 min",
         "columns": ["Etapa", "Tempo", "Objetivo"],
         "rows": [
             ["1. Requisito", "10 min", "User story e critérios Given/When/Then, com ambiguidades e casos de limite"],
             ["2. Testes de caracterização", "10 min", "Entender comportamento atual antes de alterar; criar baseline"],
             ["3. Troubleshooting", "10 min", "Investigar erro usando log sanitizado; ranquear hipóteses e reproduzir"],
             ["4. Refatoração + implementação", "15 min", "Implementar regra VIP com testes verdes e menor alteração legível"],
             ["5. Documentação", "5 min", "Docstring, README e fluxo; separar inferência de fato"],
             ["6. Debrief", "10 min", "Onde acelerou, onde errou, o que exigiu julgamento e controles"],
         ], "widths": [0.3, 0.13, 0.57], "font_size": 12.8,
         "duration": "60 min", "points": ["Manter tempo e circular entre os grupos durante a implementação."]},
        {"kind": "bullets", "title": "Prompts sugeridos por etapa",
         "items": [
             "Requisito: atue como product owner; transforme a demanda em user story e critérios Given/When/Then, com casos de limite e ambiguidades.",
             "Testes de caracterização: explique o comportamento atual com evidências no código e proponha baseline; não corrija nada ainda.",
             "Troubleshooting: use log sanitizado e código; ranqueie até 5 hipóteses, evidências pró/contra, experimento discriminador, reprodução, correção e regressão.",
             "Implementação: implemente a regra VIP sem dependências novas, com menor alteração legível, plano antes de codificar e verificação executada depois.",
             "Documentação: produza docstring, parágrafo de README e fluxo de sequência; liste comportamento inferido que precise de confirmação humana.",
         ], "duration": "60 min", "points": ["Os prompts são pontos de partida; grupos devem adaptar e registrar desvios."]},
        {"kind": "table", "title": "Template de registro de prompts",
         "columns": ["Etapa", "Ferramenta", "Prompt/resumo", "Resultado útil", "Erro/limitação", "Avaliação humana"],
         "rows": [
             ["Requisito", "", "", "", "", ""],
             ["Testes", "", "", "", "", ""],
             ["Troubleshooting", "", "", "", "", ""],
             ["Implementação", "", "", "", "", ""],
             ["Documentação", "", "", "", "", ""],
         ], "widths": [0.18, 0.15, 0.22, 0.16, 0.15, 0.14],
         "duration": "60 min", "points": ["Mostrar que o registro evidencia julgamento humano, não apenas prompts copiados."]},
        {"kind": "bullets", "title": "Debrief do Lab 1",
         "items": [
             "Onde a IA acelerou de fato?",
             "Onde ela errou com confiança?",
             "O que exigiu julgamento humano?",
             "Que controle você exigiria do seu time antes do merge?",
             "O que mudaria no prompt/processo se repetisse o exercício?",
             "O que mudou entre pair programming com agente e delegação assíncrona? Quando escolher cada modo?",
         ], "duration": "10 min", "points": ["Cada grupo responde por escrito e compara trilhas quando possível."]},
        {"kind": "twocol", "title": "Entregável e avaliação", "kicker": "evidência > fluência",
         "left_title": "Entregável",
         "left_items": [
             "User story e critérios de aceite.",
             "Registro de testes de caracterização.",
             "Diagnóstico do bug e evidências.",
             "Resumo da implementação e documentação gerada.",
             "Respostas do debrief e registro de prompts: etapa, ferramenta, resultado útil, erro/limitação e avaliação humana.",
         ],
         "right_title": "Critérios de avaliação",
         "right_items": [
             "Evidência importa mais que fluência da resposta.",
             "Bug reproduzido ou logicamente demonstrado antes da correção.",
             "Comportamento antigo e nova regra separados.",
             "Documentação não transforma inferência em fato.",
             "Dados fictícios do log sanitizados antes de envio a ferramentas.",
         ], "duration": "60 min", "points": ["Fechar com a pergunta sobre pair programming versus delegação assíncrona."]},

        {"kind": "materials", "title": "Materiais, templates e referências",
         "templates": [
             "AGENTS.md de referência",
             "Checklist de code review com IA",
             "Lab 1 — projeto pedidos.py, log e AGENTS.md",
             "Guia de prompts e registros do laboratório",
         ],
         "refs": [
             ("Peng et al. — Impact of AI on Developer Productivity", "https://arxiv.org/abs/2302.06590"),
             ("METR — Early-2025 AI productivity study", "https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/"),
             ("Lost in the Middle", "https://arxiv.org/abs/2307.03172"),
             ("aircompany — projeto de demonstração", "https://github.com/lgsreal/aircompany"),
             ("fowler-refactoring — exercício", "https://github.com/lgsreal/fowler-refactoring"),
         ],
         "points": ["Reforçar que o markdown continua sendo a referência completa do roteiro."]},
        {"kind": "copyright"},
    ],
}

AULA3 = {
    "numero": 3,
    "titulo": "Qualidade e controle",
    "arquivo": "aula-3-qualidade-e-controle.pptx",
    "slides": [
        {"kind": "table", "title": "Agenda do Encontro 2", "kicker": "encontro 2",
         "columns": ["Horário", "Bloco"],
         "rows": [
             ["0:00–0:10", "Retomada: aprendizados do Lab 1"],
             ["0:10–1:40", "Aula 3 — Qualidade e controle"],
             ["1:40–1:55", "Intervalo"],
             ["1:55–3:15", "Aula 4 — Métricas e governança"],
             ["3:15–4:15", "Lab 2 — Desenhando o piloto de IA da sua organização"],
         ], "widths": [0.2, 0.8], "font_size": 15,
         "points": ["Apresentar o fluxo do segundo encontro."]},
        {"kind": "bullets", "title": "Retomada: aprendizados do Lab 1", "kicker": "10 min",
         "items": [
             "Em quais etapas a IA realmente reduziu tempo ou aumentou qualidade?",
             "Em quais etapas ela apenas deslocou trabalho para validação?",
             "Que controles precisam existir para que velocidade local vire entrega confiável?",
         ], "callout": "O Lab 1 mostrou o ciclo completo; a Aula 3 trata do que torna esse ciclo confiável.",
         "duration": "10 min", "points": ["Usar respostas dos grupos como ponte para qualidade e controle."]},
        {"kind": "twocol", "title": "Objetivos e roteiro da Aula 3", "kicker": "90 min",
         "left_title": "Objetivos de aprendizagem",
         "left_items": [
             "Explicar por que velocidade local sem controle degrada estabilidade.",
             "Desenhar revisão assistida com accountability humana.",
             "Usar testes automatizados como rede de segurança da aceleração.",
             "Ampliar Definition of Done e operar bots de revisão com criticidade.",
         ],
         "right_title": "Tópicos e duração",
         "right_items": [
             "Velocidade sem controle — 10 min",
             "Code review assistido — 25 min",
             "Testes automatizados — 20 min",
             "Definition of Done — 20 min",
             "Demo: AI Code Reviewer — 15 min",
         ], "points": ["Reforçar que controle não é burocracia; é o que sustenta velocidade."]},

        {"kind": "section", "numero": "3.1", "variant": 0, "title": "Velocidade sem controle", "duration": "10 min",
         "points": ["A IA amplifica tanto boas práticas quanto disfunções."]},
        {"kind": "bullets", "title": "Evidências que merecem atenção", "kicker": "dados",
         "items": [
             "DORA 2024: aumento de 25% na adoção de IA associado a redução estimada de 1,5% no throughput e 7,2% na estabilidade.",
             "DORA 2025: IA atua como amplificador — o efeito depende das práticas, do sistema e dos controles existentes.",
             "Veracode 2025: vulnerabilidades OWASP Top 10 em 45% dos casos de teste do benchmark analisado.",
             "GitClear 2025: análise de 211 milhões de linhas aponta crescimento de duplicação/copy-paste, churn e redução de reutilização.",
             "A conclusão operacional não é evitar IA; é aumentar verificação na mesma proporção da velocidade.",
         ], "duration": "10 min", "points": ["Apresentar evidências como sinais de risco, não como condenação das ferramentas."]},
        {"kind": "twocol", "title": "Como a falha aparece operacionalmente", "kicker": "novo equilíbrio",
         "left_title": "Sinais operacionais",
         "left_items": [
             "PRs maiores e mais frequentes chegam a uma revisão que não aumentou capacidade.",
             "Testes gerados em volume, mas sem observar comportamento relevante.",
             "Documentação fluente que descreve intenção, não comportamento verificado.",
             "Defeitos aparecem mais tarde, quando o autor já perdeu contexto.",
         ],
         "right_title": "Novo equilíbrio de capacidade",
         "right_items": [
             "Se escrita acelera, revisão, testes, integração e operação precisam acompanhar.",
             "Velocidade sem verificação é endividamento acelerado.",
             "O sistema deve medir throughput junto com estabilidade e retrabalho.",
             "A IA pode ajudar nos próprios controles, mas não elimina responsabilidade humana.",
         ], "duration": "10 min", "points": ["Fazer a turma reconhecer deslocamento de gargalo visto no Lab 1."]},
        {"kind": "highlight", "variant": 1, "duration": "10 min",
         "leader": "Aumento de velocidade sem aumento de verificação é endividamento acelerado. Meça estabilidade e retrabalho junto com throughput — ou você estará financiando produção de defeitos.",
         "question": "Na sua organização, qual controle de qualidade já está saturado hoje — antes mesmo de qualquer ganho adicional de velocidade?"},

        {"kind": "section", "numero": "3.2", "variant": 1, "title": "Code review assistido: contextual, mas não soberano", "duration": "25 min",
         "points": ["Bots são triagem e amplificadores de consistência, não donos da aprovação."]},
        {"kind": "table", "title": "Ferramentas e papéis típicos", "kicker": "revisão contextual",
         "columns": ["Ferramenta", "Papel típico", "Observação para líderes"],
         "rows": [
             ["CodeRabbit", "Resumo e comentários de PR em GitHub/GitLab", "Útil para triagem e consistência; revisar ruído e custo"],
             ["Qodo", "Revisão, geração de testes e análise de PR", "Avaliar integração com fluxo e qualidade dos testes sugeridos"],
             ["Copilot code review", "Revisão integrada ao ecossistema GitHub", "Facilidade onde GitHub já é centro de gravidade"],
             ["Snyk", "Segurança, dependências e análise de código", "Forte em SCA/vulnerabilidades; combinar com revisão humana"],
             ["SonarQube", "Qualidade e segurança no pipeline", "Base de gates determinísticos; IA não elimina regras"],
         ], "widths": [0.2, 0.39, 0.41], "font_size": 12.8,
         "duration": "25 min", "points": ["Separar revisão contextual de SAST/gates determinísticos."]},
        {"kind": "table", "title": "Framework de severidade", "kicker": "o que bloqueia merge",
         "columns": ["Categoria", "Descrição", "Bloqueia merge?"],
         "rows": [
             ["Bloqueante", "Erro de lógica, falha de segurança, perda de dados, quebra de contrato ou violação regulatória", "Sim"],
             ["Recomendado", "Melhoria relevante de legibilidade, performance, teste ou aderência a padrões", "Normalmente não, mas exige resposta"],
             ["Opcional", "Estilo, preferência local e nitpick de baixo impacto", "Não"],
         ], "widths": [0.17, 0.63, 0.2], "font_size": 13.5,
         "duration": "25 min", "points": ["Achados bloqueantes ainda precisam ser compreendidos por humano."]},
        {"kind": "bullets", "title": "Riscos específicos e regras mínimas", "kicker": "contexto continua sendo o segredo",
         "items": [
             "Dependências alucinadas e slopsquatting: pacote inexistente ou nome parecido pode virar vetor de ataque.",
             "Segredos: tokens de exemplo, chaves hardcoded, logs sensíveis e endpoints internos.",
             "Testes que não testam nada: asserts fracos, mocks que reproduzem a implementação ou testes desabilitados.",
             "Revisão sênior compara o diff com decisões do projeto; arquivos de instrução, ADRs e convenções melhoram o feedback.",
             "Instruções não impõem comportamento: regras críticas devem existir também em testes, linters e pipeline.",
         ], "duration": "25 min", "points": ["Contexto melhora revisão, mas não transfere accountability."]},
        {"kind": "highlight", "variant": 0, "duration": "25 min",
         "leader": "Use bots como triagem e amplificador de consistência, nunca como transferência de accountability. O critério de saúde é: o revisor humano entende o que está aprovando?",
         "question": "Que tipo de comentário de bot já deveria bloquear merge no seu pipeline — e qual tipo hoje só gera ruído?"},

        {"kind": "section", "numero": "3.3", "variant": 1, "title": "Testes automatizados: a rede de segurança da velocidade", "duration": "20 min",
         "points": ["A pergunta não é cobertura; é quais comportamentos importantes estão protegidos."]},
        {"kind": "table", "title": "Pirâmide de testes", "kicker": "tabela-chave",
         "columns": ["Camada", "Função", "Característica desejada"],
         "rows": [
             ["Unitários", "Regras e funções isoladas", "Rápidos, numerosos, determinísticos"],
             ["Integração", "Banco, fila, APIs, contratos", "Reproduzíveis e próximos do ambiente real"],
             ["End-to-end", "Fluxos críticos de usuário", "Poucos, estáveis e focados em valor"],
             ["Exploratórios/operacionais", "Caos, segurança, performance e produção", "Direcionados por risco"],
         ], "widths": [0.25, 0.36, 0.39], "font_size": 13.5,
         "duration": "20 min", "points": ["IA ajuda em todas as camadas, mas volume sem propósito aumenta custo."]},
        {"kind": "twocol", "title": "AI-TDD, caracterização e cobertura", "kicker": "qualidade real",
         "left_title": "Fluxo prático",
         "left_items": [
             "Escreva critérios de aceite antes de implementar.",
             "Peça matriz de casos: feliz, borda, erro, segurança e regressão.",
             "Revise intenção, gere testes que falham, implemente o mínimo e refatore verde.",
             "Em legado, testes de caracterização capturam comportamento atual antes da mudança.",
         ],
         "right_title": "Cobertura não é qualidade",
         "right_items": [
             "Cobertura mede linhas executadas, não defeitos detectados.",
             "Mutation testing introduz pequenos defeitos e verifica se testes falham.",
             "Sinais ruins: assert de não lançar exceção, mock circular, nomes genéricos e ausência de erro.",
             "Alteração de teste antigo exige explicação de mudança de requisito.",
         ], "duration": "20 min", "points": ["A função econômica do teste é reduzir o custo do erro."]},
        {"kind": "highlight", "variant": 1, "duration": "20 min",
         "leader": "Pergunte quais mutantes ou defeitos reais esses testes pegariam, não apenas qual a cobertura. A função econômica do teste é reduzir o custo do erro.",
         "question": "Qual fluxo crítico do seu sistema não poderia ser refatorado hoje com segurança por falta de testes — e o que isso custa por trimestre?"},

        {"kind": "section", "numero": "3.4", "variant": 0, "title": "Definition of Done com IA", "duration": "20 min",
         "points": ["DoD é onde política vira comportamento."]},
        {"kind": "bullets", "title": "Extensões essenciais da DoD", "kicker": "para PRs com uso material de IA",
         "items": [
             "Humano revisou, entende o código e consegue explicar as decisões.",
             "Testes novos ou alterados são significativos, passam e cobrem a mudança de comportamento.",
             "Pipeline verde: testes, lint, type check, SAST e análise de dependências quando aplicável.",
             "Novas dependências verificadas quanto a existência, reputação, licença e necessidade.",
             "Sem segredos, tokens, dados pessoais ou informações internas indevidas.",
             "Documentação e arquivos de contexto atualizados quando comportamento ou decisões mudam.",
             "Uso relevante de IA declarado no PR, junto com a verificação executada; licença/IP avaliada quando aplicável.",
         ], "duration": "20 min", "points": ["Não burocratizar autocomplete trivial; rastrear participação material."]},
        {"kind": "table", "title": "Definition of Ready para delegar a agentes", "kicker": "tabela-chave",
         "columns": ["Campo", "Pergunta"],
         "rows": [
             ["Objetivo", "Que resultado observável deve existir ao final?"],
             ["Critérios de aceite", "Como saberemos que está correto?"],
             ["Escopo e não escopo", "O que o agente não deve tocar?"],
             ["Contexto", "Quais arquivos, ADRs, regras e comandos são relevantes?"],
             ["Restrições", "Dependências, estilo, compatibilidade, segurança e limite de mudança"],
             ["Verificação", "Quais comandos devem ser executados e evidenciados?"],
             ["Risco", "Qual criticidade e que aprovações adicionais são exigidas?"],
         ], "widths": [0.24, 0.76], "font_size": 13.2,
         "duration": "20 min", "points": ["Delegar tarefa mal especificada é industrializar retrabalho."]},
        {"kind": "code", "title": "Exemplo de declaração de uso de IA no PR", "kicker": "rastreabilidade",
         "code": """Uso de IA: Antigravity/Claude Code/Copilot/Codex assistiu
a implementação e geração inicial de testes.

Verificação humana: revisei o diff completo; executei pytest
e validei os critérios de aceite X e Y.

Limitações: não executei teste de carga; cenário de concorrência
permanece fora do escopo.""",
         "font_size": 14.5, "duration": "20 min",
         "points": ["A declaração registra ferramenta/finalidade, verificação e limitações."]},
        {"kind": "highlight", "variant": 0, "duration": "20 min",
         "leader": "DoD é onde política vira comportamento. Se humano entende, testes significam algo e uso declarado não estão no DoD, eles não existem na operação.",
         "question": "Que item de DoD sua organização consideraria óbvio, mas que falharia hoje em uma auditoria de PRs gerados com IA?"},

        {"kind": "section", "numero": "3.5", "variant": 1, "title": "Demo: AI Code Reviewer no pipeline", "duration": "15 min",
         "points": ["Observar precisão, didática, falsos positivos e limites de controle."]},
        {"kind": "code", "title": "Workflow essencial da demonstração", "kicker": "trecho — arquivo completo no material",
         "intro": "O workflow completo está em 05-demo-ai-code-reviewer.md; este é apenas o trecho essencial.",
         "code": """on:
  pull_request:
    types: [opened, reopened, synchronize]

permissions:
  contents: read
  pull-requests: write

- uses: anc95/ChatGPT-CodeReview@v1.0.24
  env:
    GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
    OPENAI_API_KEY: ${{ secrets.GEMINI_API_KEY }}
    OPENAI_API_ENDPOINT: https://generativelanguage.googleapis.com/v1beta/openai/
    LANGUAGE: Portuguese
    MODEL: gemini-flash-lite-latest
    PROMPT: |
      Aja como um Engenheiro de Segurança Sênior (DevSecOps).
      Analise o diff buscando vulnerabilidades OWASP Top 10,
      especialmente SQL Injection, code smells e aderência às
      melhores práticas. Comente nas linhas afetadas.""",
         "font_size": 12.5, "duration": "15 min",
         "points": ["Secret nunca no código.", "Permissões mínimas e repositório descartável."]},
        {"kind": "bullets", "title": "Roteiro de análise crítica da demo", "kicker": "ceticismo operacional",
         "items": [
             "Precisão: detectou SQL Injection e apontou a linha correta?",
             "Didática: explicou source/sink e sugeriu PreparedStatement ou equivalente?",
             "Falso positivo/negativo: reclamou do que é correto? deixou passar variação ofuscada?",
             "Prompt injection: um comentário malicioso consegue fazer o revisor ignorar problemas?",
             "Custo/ruído: quantos comentários são acionáveis?",
             "Governança: quem altera o workflow? permissões são mínimas? a chave está protegida?",
             "O bot é um controle, não um aprovador; a demo é bem-sucedida se a turma sai mais cética e mais capaz de operar o controle.",
         ], "duration": "15 min", "points": ["Analisar o controle, não apenas a resposta impressionante."]},
        {"kind": "highlight", "variant": 1, "duration": "15 min",
         "leader": "Avalie ferramentas de revisão pela qualidade dos achados acionáveis e pela integração com responsabilidade humana, não pelo volume de comentários.",
         "question": "Quais achados de um bot deveriam bloquear merge automaticamente e quais deveriam apenas exigir resposta humana?"},

        {"kind": "materials", "title": "Materiais, templates e referências",
         "templates": [
             "Checklist de code review com IA",
             "Definition of Done com IA",
             "Workflow da demo AI Code Reviewer",
             "Política de uso de IA",
         ],
         "refs": [
             ("DORA 2024 — relatório e anúncio", "https://cloud.google.com/blog/products/devops-sre/announcing-the-2024-dora-report"),
             ("DORA 2025 — State of AI-assisted Software Development", "https://dora.dev/research/2025/dora-report/"),
             ("Veracode — 2025 GenAI Code Security Report", "https://www.veracode.com/resources/analyst-reports/2025-genai-code-security-report/"),
             ("GitClear — AI Copilot Code Quality 2025", "https://www.gitclear.com/ai_assistant_code_quality_2025_research/"),
             ("Google AI Studio", "https://aistudio.google.com/"),
         ],
         "points": ["Indicar os artefatos operacionais que serão reutilizados no Lab 2."]},
        {"kind": "copyright"},
    ],
}

AULA4 = {
    "numero": 4,
    "titulo": "Métricas e governança",
    "arquivo": "aula-4-metricas-e-governanca.pptx",
    "slides": [
        {"kind": "twocol", "title": "Objetivos e roteiro da Aula 4", "kicker": "80 min",
         "left_title": "Objetivos de aprendizagem",
         "left_items": [
             "Medir adoção e impacto de IA sem cair em métricas de vaidade.",
             "Desenhar pilotos com hipótese, baseline, comparação e critérios de saída.",
             "Padronizar ferramentas, contexto e políticas sem sufocar experimentação.",
             "Estabelecer accountability, governança e trajetória de maturidade.",
         ],
         "right_title": "Tópicos e duração",
         "right_items": [
             "Métricas — 20 min",
             "Pilotos — 20 min",
             "Padronização — 15 min",
             "Accountability e governança — 15 min",
             "Evolução e maturidade — 10 min",
         ], "points": ["Conectar métricas, piloto e governança ao Lab 2."]},

        {"kind": "section", "numero": "4.1", "variant": 0, "title": "Métricas: medir o sistema, não a empolgação", "duration": "20 min",
         "points": ["Métrica de IA deve mudar decisão: escalar, ajustar, restringir ou parar."]},
        {"kind": "twocol", "title": "Frameworks de referência", "kicker": "DORA SPACE DevEx",
         "left_title": "DORA e espaço multidimensional",
         "left_items": [
             "DORA: frequência de deploy, lead time de mudanças, taxa de falha de mudança e tempo de recuperação de deploy com falha.",
             "O modelo atual inclui também deployment rework rate como contrapeso de qualidade/retrabalho.",
             "SPACE: satisfação e bem-estar, performance, atividade, comunicação/colaboração e eficiência/fluxo.",
             "Nenhuma métrica única representa produtividade.",
         ],
         "right_title": "DevEx e leitura mínima",
         "right_items": [
             "DevEx: feedback loops, carga cognitiva e flow state.",
             "IA pode melhorar feedback e fluxo, mas aumentar carga de revisão e alternância de contexto.",
             "Leitura mínima: pelo menos uma métrica de fluxo e uma contrapeso de qualidade/risco.",
             "Compare antes/depois com cuidado e registre mudanças de contexto.",
         ], "duration": "20 min", "points": ["Evitar medir empolgação ou volume de código."]},
        {"kind": "table", "title": "Métricas específicas de IA em quatro camadas", "kicker": "tabela-chave",
         "columns": ["Camada", "Métricas possíveis", "Pergunta respondida"],
         "rows": [
             ["Adoção", "usuários ativos, frequência, superfícies usadas, tarefas delegadas", "Quem usa, onde e com que regularidade?"],
             ["Fluxo/entrega", "lead time, cycle time de PR, tempo de revisão, tamanho de PR, throughput", "O trabalho flui mais rápido até produção?"],
             ["Qualidade/risco", "change failure rate, defeitos, vulnerabilidades, retrabalho, incidentes, rollback", "Estamos entregando com mais ou menos confiança?"],
             ["Experiência", "satisfação, carga cognitiva, interrupções, confiança no código gerado", "O trabalho ficou melhor ou apenas mais intenso?"],
         ], "widths": [0.18, 0.48, 0.34], "font_size": 12.8,
         "duration": "20 min", "points": ["Adoção é camada de entrada, não evidência de resultado."]},
        {"kind": "highlight", "variant": 1, "duration": "20 min",
         "leader": "Métrica de IA deve responder decisão: escalar, ajustar, restringir ou parar. Se ela não muda decisão nenhuma, é telemetria decorativa.",
         "question": "Qual métrica de IA sua organização acompanharia hoje que é apenas vaidade — e qual contrapeso deveria acompanhá-la?"},

        {"kind": "section", "numero": "4.2", "variant": 1, "title": "Pilotos: transformar entusiasmo em evidência", "duration": "20 min",
         "points": ["Piloto bom produz decisão mesmo quando o resultado é negativo."]},
        {"kind": "table", "title": "Estrutura de um bom piloto — parte 1", "kicker": "desenho",
         "columns": ["Elemento", "Recomendação", "Erro comum"],
         "rows": [
             ["Hipótese", "Afirmação falsificável sobre fluxo/resultado", "Vamos avaliar se a ferramenta é boa"],
             ["Escopo", "1 a 3 times, tipos de tarefa delimitados", "Abrir para todos sem segmentação"],
             ["Duração", "6 a 12 semanas, conforme ciclo de entrega", "Piloto eterno ou curto demais para atravessar revisão/deploy"],
             ["Baseline", "Métricas de 4 a 8 semanas anteriores, se possível", "Começar sem saber estado inicial"],
             ["Comparação", "Grupo similar, histórico ou alternância por tipo de tarefa", "Comparar com percepção ou trimestre incomparável"],
         ], "widths": [0.2, 0.43, 0.37], "font_size": 12.6,
         "duration": "20 min", "points": ["Hipótese precisa ser falsificável."]},
        {"kind": "table", "title": "Estrutura de um bom piloto — parte 2", "kicker": "decisão",
         "columns": ["Elemento", "Recomendação", "Erro comum"],
         "rows": [
             ["Critérios de sucesso", "Resultados e contrapesos definidos antes", "Mudar a meta durante o jogo"],
             ["Critérios de saída", "Condições de stop/rollback", "Continuar por investimento afetivo"],
             ["Enablement", "Treinamento, playbooks, champions e suporte", "Distribuir licença e esperar adoção"],
             ["Riscos", "Dados, IP, segurança, operação e custo", "Tratar risco como rodapé"],
             ["Custo", "Licença, uso, treinamento, plataforma e operação", "Medir só licença"],
             ["Checkpoints", "Revisão quinzenal ou mensal com decisões", "Coletar dados sem governar o experimento"],
         ], "widths": [0.2, 0.43, 0.37], "font_size": 12.4,
         "duration": "20 min", "points": ["Critérios de saída protegem contra piloto zumbi."]},
        {"kind": "highlight", "variant": 0, "duration": "20 min",
         "leader": "Piloto bom produz decisão mesmo quando o resultado é negativo. Se nenhum resultado possível faria você mudar de curso, não é experimento — é ritual de confirmação.",
         "question": "Qual hipótese de IA valeria um piloto de 8 semanas na sua organização — e qual evidência faria você parar?"},

        {"kind": "section", "numero": "4.3", "variant": 0, "title": "Padronização: escala sem sufocar experimentação", "duration": "15 min",
         "points": ["Padronizar interfaces e trilhas seguras, não criatividade."]},
        {"kind": "bullets", "title": "Componentes de padronização", "kicker": "trilhas seguras",
         "items": [
             "Ferramentas homologadas: catálogo por categoria e criticidade, com responsável, configuração aprovada, dados permitidos e restrições.",
             "Política de exceção: como solicitar nova ferramenta ou recurso, por quanto tempo, com qual avaliação e quem decide.",
             "Arquivos de contexto compartilhados: AGENTS.md, CLAUDE.md, GEMINI.md, copilot-instructions, .agents/rules/, ADRs e comandos de verificação.",
             "Biblioteca de prompts e playbooks curados, com data, dono e limitações.",
             "Champions/guilda e enablement por perfil.",
             "Combate à shadow AI com alternativa aprovada suficientemente boa e canal rápido para necessidades reais.",
         ], "duration": "15 min", "points": ["Padronização deve reduzir atrito do caminho correto."]},
        {"kind": "twocol", "title": "Shadow AI e contas pessoais", "kicker": "política operacional",
         "left_title": "Shadow AI é sinal de demanda",
         "left_items": [
             "A primeira interpretação madura frequentemente não é indisciplina.",
             "Pode ser sinal de alternativa oficial lenta, ruim ou inexistente.",
             "A resposta combina clareza do proibido, opção aprovada fácil, exceção em dias e consequências previsíveis.",
         ],
         "right_title": "Regra explícita recomendada",
         "right_items": [
             "Contas pessoais e free tiers: treinamento, estudo e código não sensível.",
             "Proibidos para código, documentação, logs, credenciais ou dados da organização.",
             "Exceção apenas quando a ferramenta estiver homologada sob contrato enterprise.",
             "Uma conta pessoal gratuita não vira corporativa porque o assunto é trabalho.",
         ], "duration": "15 min", "points": ["Conectar com política de uso e com as trilhas gratuitas dos labs."]},
        {"kind": "highlight", "variant": 1, "duration": "15 min",
         "leader": "Padronize interfaces e trilhas seguras, não criatividade. A pergunta-chave é: qual é o caminho mais fácil de fazer a coisa certa?",
         "question": "Hoje, é mais fácil para alguém do seu time usar uma ferramenta aprovada ou contornar a política com uma ferramenta pessoal?"},

        {"kind": "section", "numero": "4.4", "variant": 1, "title": "Accountability e governança", "duration": "15 min",
         "points": ["A IA fez nunca é explicação operacionalmente aceitável."]},
        {"kind": "table", "title": "RACI de exemplo", "kicker": "responsabilidades",
         "columns": ["Atividade", "Dev autor", "Tech lead", "Segurança", "Jurídico/DPO", "Plataforma"],
         "rows": [
             ["Implementar com assistência", "R/A", "C", "I", "I", "I"],
             ["Revisar e aprovar PR", "C", "R/A", "C", "I", "I"],
             ["Definir ferramentas homologadas", "I", "C", "C", "C", "R/A"],
             ["Avaliar riscos de dados/LGPD", "C", "C", "C", "R/A", "I"],
             ["Manter pipeline SAST/SCA e secrets", "I", "C", "C", "I", "R/A"],
             ["Responder a incidente", "R", "A", "C", "I", "C"],
             ["Revisar política periodicamente", "I", "C", "R", "R", "A"],
         ], "widths": [0.37, 0.12, 0.12, 0.12, 0.14, 0.13], "font_size": 12.2,
         "duration": "15 min", "points": ["RACI é exemplo; adaptar à estrutura real."]},
        {"kind": "table", "title": "Autonomia por criticidade", "kicker": "tabela-chave",
         "columns": ["Criticidade", "Autonomia permitida", "Controles adicionais"],
         "rows": [
             ["Baixa — protótipos e descartáveis", "Agentes e geração ampla, sem dados reais", "Isolamento, etiqueta de protótipo e revisão antes de promover"],
             ["Média — aplicações internas", "Agente supervisionado e PR assíncrono", "DoD com IA, pipeline, revisão humana e dados minimizados"],
             ["Alta — pagamentos, dados pessoais, regulação", "IA assistiva e delegação restrita a tarefas bem delimitadas", "Revisores qualificados, segurança, auditoria, rollback e aprovação adicional"],
             ["Muito alta — segurança, criptografia, controles centrais", "Caso a caso, geralmente sem delegação autônoma", "Comitê/arquitetura/segurança, testes formais e segregação de funções"],
         ], "widths": [0.3, 0.3, 0.4], "font_size": 12.3,
         "duration": "15 min", "points": ["Autonomia diminui conforme criticidade aumenta."]},
        {"kind": "highlight", "variant": 0, "duration": "15 min",
         "leader": "Accountability precisa de nome, evidência e consequência. A IA fez nunca é explicação operacionalmente aceitável para um incidente.",
         "question": "Se um incidente fosse causado por código gerado por IA amanhã, quem responderia, com que evidência e autoridade para parar o uso?"},
        
        {"kind": "section", "numero": "4.5", "variant": 1, "title": "Evolução e maturidade", "duration": "10 min",
         "points": ["Maturidade é adequação ao risco e ao benefício, não sofisticação no slide."]},
        {"kind": "table", "title": "Modelo de maturidade em cinco níveis", "kicker": "tabela-chave",
         "columns": ["Nível", "Nome", "Sinais observáveis", "Próxima alavanca"],
         "rows": [
             ["1", "Ad hoc", "Uso individual, shadow AI, prompts pessoais, sem política clara", "Política mínima e inventário de uso"],
             ["2", "Piloto", "Experimentos delimitados, entusiastas, pouca instrumentação", "Baseline, métricas, controles e critérios de decisão"],
             ["3", "Padronizado", "Ferramentas homologadas, contexto compartilhado, treinamento, DoD com IA", "Integrar evidências ao pipeline e escalar por perfil"],
             ["4", "Integrado ao pipeline", "Revisão, segurança, testes, telemetria e automação conectadas", "Otimizar fluxo inteiro e delegação segura"],
             ["5", "Otimizado/agent-native", "Tarefas delegáveis bem especificadas, agentes governados, avaliação contínua", "Melhoria contínua, portabilidade e evolução organizacional"],
         ], "widths": [0.08, 0.2, 0.42, 0.3], "font_size": 12.3,
         "duration": "10 min", "points": ["Nem todo sistema precisa do nível 5."]},
        {"kind": "twocol", "title": "Roadmap de 90 dias e impacto em pessoas", "kicker": "evolução contínua",
         "left_title": "Roadmap de 90 dias",
         "left_items": [
             "Dias 1–30: inventário, política mínima, pilotos, baseline, contexto inicial e treinamento.",
             "Dias 31–60: piloto com enablement, DoD com IA, métricas, revisão de falhas e ajustes.",
             "Dias 61–90: decisão, escala dos casos com evidência, restrição dos frágeis, catálogo e controles no pipeline.",
         ],
         "right_title": "Pessoas e revisão contínua",
         "right_items": [
             "Automação pode reduzir aprendizado de juniores se todo trabalho de formação for delegado.",
             "Também pode acelerar aprendizagem quando usada para explicação, feedback e prática deliberada.",
             "Revise trimestralmente custos, segurança, adoção, drift, recursos e restrições; reavalie após incidentes.",
             "A pergunta final: construímos um sistema que aprende mais rápido, entrega com confiança e preserva responsabilidade humana?",
         ], "duration": "10 min", "points": ["Fechar a disciplina com capacidade organizacional, não com ferramenta."]},
        {"kind": "highlight", "variant": 1, "duration": "10 min",
         "leader": "Maturidade é a capacidade de evoluir ferramentas e processos sem perder controle, conhecimento nem confiança. Escolha o próximo nível necessário — não o mais sofisticado no slide.",
         "question": "Em qual nível sua organização está por evidência observável, não por discurso — e qual é o próximo movimento de 90 dias?"},

        {"kind": "section", "numero": "LAB", "variant": 0, "title": "Lab 2 — Desenhando o piloto de IA da sua organização", "duration": "60 min",
         "points": ["Transformar os conceitos do encontro em proposta executiva."]},
        {"kind": "bullets", "title": "Caso fictício: FinancaX", "kicker": "ou use sua empresa sem dados confidenciais",
         "items": [
             "Fintech regulada com 40 desenvolvedores.",
             "Principal sistema: monolito Java de 12 anos, testes inconsistentes e revisão concentrada em poucos seniores.",
             "Pressão para acelerar entregas regulatórias; incidentes recentes deixaram o comitê cético em relação a IA.",
             "GitHub e pipeline com testes, SAST e análise de dependências, mas gates nem sempre respeitados sob pressão.",
         ], "duration": "60 min", "points": ["Grupos podem usar caso real sem expor dados sensíveis."]},
        {"kind": "table", "title": "Roteiro cronometrado do Lab 2", "kicker": "60 min",
         "columns": ["Etapa", "Tempo", "Produto"],
         "rows": [
             ["1. Escolha de ferramenta(s)", "10 min", "Matriz com pesos, notas e incógnitas; decisão considerando oferta enterprise"],
             ["2. Canvas do piloto", "15 min", "Hipótese, escopo, baseline, comparação, sucesso/saída, riscos e checkpoints"],
             ["3. Scorecard de métricas", "10 min", "4 a 6 métricas com fonte, baseline, meta, frequência e dono"],
             ["4. DoD, RACI e política", "10 min", "Itens obrigatórios da DoD, RACI resumido e três regras não negociáveis"],
             ["5. Pitch executivo", "15 min", "Pitch de 3 minutos por grupo + perguntas"],
         ], "widths": [0.29, 0.13, 0.58], "font_size": 12.8,
         "duration": "60 min", "points": ["Circular mais durante canvas e scorecard."]},
        {"kind": "twocol", "title": "Escolha enterprise e trilha técnica opcional", "kicker": "não decidir pelo free tier",
         "left_title": "Escolha de ferramenta",
         "left_items": [
             "A decisão corporativa deve considerar a oferta enterprise, não o free tier individual.",
             "Comparar, por exemplo, Copilot Business/Enterprise, Claude/Codex em oferta enterprise e Antigravity via Gemini Enterprise/Google Cloud.",
             "Não procurar preço exato; avaliar mecanismo de custo e controles administrativos.",
         ],
         "right_title": "Trilha técnica opcional",
         "right_items": [
             "Configurar o AI Code Reviewer em fork descartável.",
             "Anexar workflow, exemplo de comentário, análise de precisão/ruído e decisão sobre bloqueio ou alerta.",
             "Se desejar, usar Antigravity ou Jules para gerar um PR de exemplo que o revisor avaliará.",
             "Manter o exercício em repositório próprio e não sensível.",
         ], "duration": "60 min", "points": ["Separar aprendizado gratuito de contrato corporativo."]},
        {"kind": "twocol", "title": "Pitch, entregável e critérios de avaliação", "kicker": "decisão executiva",
         "left_title": "Estrutura do pitch e entregável",
         "left_items": [
             "Pitch: problema e hipótese; escopo e ferramentas; métricas e baseline; controles e governança; decisão solicitada.",
             "Entregável: matriz, canvas, scorecard, DoD adaptada, RACI, três regras de política, riscos e critérios de saída.",
             "Opcionalmente, evidências da trilha técnica.",
         ],
         "right_title": "Critérios de avaliação",
         "right_items": [
             "Hipótese falsificável e relevante.",
             "Métricas com contrapeso e baseline.",
             "Controles proporcionais à criticidade.",
             "Accountability humana clara.",
             "Piloto produz decisão ao final, independentemente do resultado.",
         ], "duration": "60 min", "points": ["Avaliar como comitê executivo simulado."]},

        {"kind": "materials", "title": "Materiais, templates e referências",
         "templates": [
             "Canvas de piloto",
             "Scorecard de métricas",
             "Matriz de avaliação de ferramentas",
             "Política de uso de IA",
             "Definition of Done com IA",
         ],
         "refs": [
             ("DORA — métricas Four Keys", "https://dora.dev/guides/dora-metrics-four-keys/"),
             ("METR — Early-2025 AI productivity study", "https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/"),
             ("NIST AI Risk Management Framework 1.0", "https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-ai-rmf-10"),
             ("ISO/IEC 42001:2023", "https://www.iso.org/standard/42001"),
             ("LGPD — Lei 13.709/2018", "https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm"),
         ],
         "points": ["Usar os templates diretamente no laboratório."]},
        {"kind": "copyright"},
    ],
}

DECKS = [AULA1, AULA2, AULA3, AULA4]


def main():
    repo_root = Path(__file__).resolve().parent.parent
    default_template = repo_root.parent / "Template Widescreen.pptx"
    parser = argparse.ArgumentParser(description="Gera os slides das aulas.")
    parser.add_argument("--template", default=str(default_template), help="caminho para o template institucional .pptx")
    parser.add_argument("--out", default=str(repo_root / "slides"), help="diretório de saída")
    args = parser.parse_args()
    template = Path(args.template).expanduser().resolve()
    if not template.exists():
        raise SystemExit(f"template não encontrado: {template}")
    outputs = build_all(template, Path(args.out).resolve(), DECKS)
    for out in outputs:
        prs = Presentation(str(out))
        print(f"{out.name}: {len(prs.slides)} slides")


if __name__ == "__main__":
    main()
