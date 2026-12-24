from pathlib import Path
import sys

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT / ".pydeps"))
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.shared import Cm, Pt
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

OUT = ROOT / "Lab2_Report.docx"
GITHUB = "https://github.com/DPelyp/labs_cross_platf"

points = []
for i in range(29):
    x = -1.0 + 0.25 * i
    y = x * x + x - 4
    points.append((f"{x:.2f}", f"{y:.4f}"))
total = sum(float(y) for _, y in points)

doc = Document()
section = doc.sections[0]
section.page_width = Cm(21)
section.page_height = Cm(29.7)
section.top_margin = Cm(2)
section.bottom_margin = Cm(2)
section.left_margin = Cm(3)
section.right_margin = Cm(1.5)
section.different_first_page_header_footer = True

def set_font(run, bold=None):
    run.font.name = "Times New Roman"
    run._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), "Times New Roman")
    run.font.size = Pt(14)
    if bold is not None:
        run.bold = bold

for style_name in ["Normal", "Title", "Subtitle", "Heading 1", "Heading 2", "Caption"]:
    style = doc.styles[style_name]
    style.font.name = "Times New Roman"
    style._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), "Times New Roman")
    style.font.size = Pt(14)
    if style_name in ("Heading 1", "Heading 2"):
        style.font.bold = True
    style.paragraph_format.line_spacing = 1.5
    style.paragraph_format.space_after = Pt(6)
doc.styles["Normal"].paragraph_format.first_line_indent = Cm(1.25)

def add_p(text="", align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold=False, indent=True, before=0, after=6, spacing=1.5):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.line_spacing = spacing
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.first_line_indent = Cm(1.25) if indent else Cm(0)
    if text:
        set_font(p.add_run(text), bold=bold)
    return p

def heading(text):
    p = add_p(text, WD_ALIGN_PARAGRAPH.LEFT, bold=True, indent=False, before=8, after=5)
    p.paragraph_format.keep_with_next = True
    return p

def hyperlink(p, label, url):
    rid = p.part.relate_to(url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True)
    link = OxmlElement("w:hyperlink")
    link.set(qn("r:id"), rid)
    r = OxmlElement("w:r")
    rp = OxmlElement("w:rPr")
    rf = OxmlElement("w:rFonts")
    for key in ("ascii", "hAnsi", "eastAsia"):
        rf.set(qn("w:" + key), "Times New Roman")
    rp.append(rf)
    sz = OxmlElement("w:sz"); sz.set(qn("w:val"), "28"); rp.append(sz)
    color = OxmlElement("w:color"); color.set(qn("w:val"), "0563C1"); rp.append(color)
    r.append(rp)
    t = OxmlElement("w:t"); t.text = label; r.append(t)
    link.append(r)
    p._p.append(link)

def page_number(p):
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Cm(0)
    r = p.add_run(); set_font(r)
    fld = OxmlElement("w:fldSimple"); fld.set(qn("w:instr"), "PAGE"); p._p.append(fld)

page_number(section.footer.paragraphs[0])
section.first_page_footer.paragraphs[0].text = ""

# Academic title page following the supplied sample.
add_p("МІНІСТЕРСТВО ОСВІТИ І НАУКИ УКРАЇНИ", WD_ALIGN_PARAGRAPH.CENTER, True, False, after=2)
add_p("Луцький національний технічний університет", WD_ALIGN_PARAGRAPH.CENTER, indent=False, after=2)
add_p("Кафедра інженерії програмного забезпечення", WD_ALIGN_PARAGRAPH.CENTER, indent=False, after=0)
add_p("ЗВІТ", WD_ALIGN_PARAGRAPH.CENTER, True, False, before=58, after=4)
add_p("з лабораторної роботи № 2", WD_ALIGN_PARAGRAPH.CENTER, True, False, after=2)
add_p("з дисципліни «Кросплатформне програмування»", WD_ALIGN_PARAGRAPH.CENTER, indent=False, after=24)
add_p("Тема: «Основи мови програмування Dart»", WD_ALIGN_PARAGRAPH.CENTER, indent=False, after=0)
add_p("Виконав: студент гр. ІПЗз-31", WD_ALIGN_PARAGRAPH.RIGHT, indent=False, before=76, after=2)
add_p("Пелип Д. І.", WD_ALIGN_PARAGRAPH.RIGHT, indent=False, after=2)
add_p("Луцьк — 2026", WD_ALIGN_PARAGRAPH.CENTER, indent=False, before=150, after=0)
doc.add_page_break()

# Report body.
heading("Мета роботи")
add_p("Закріпити основи мови Dart: оголошення змінних, арифметичні обчислення, цикл for, форматований вивід і накопичення результату.")

heading("Індивідуальне завдання, варіант 9")
table = doc.add_table(rows=1, cols=2)
table.alignment = WD_TABLE_ALIGNMENT.CENTER
table.style = "Table Grid"
table.autofit = False
table.columns[0].width = Cm(5)
table.columns[1].width = Cm(10.5)
for cell, value in zip(table.rows[0].cells, ("Параметр", "Значення")):
    cell.text = value
    for p in cell.paragraphs:
        p.paragraph_format.first_line_indent = Cm(0)
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.space_after = Pt(0)
        for r in p.runs: set_font(r, bold=True)
for label, value in [
    ("Функція", "y = x² + x − 4"),
    ("Діапазон аргументу", "[−1, 6], включно"),
    ("Крок табулювання", "0,25"),
    ("Цикл", "for"),
    ("Додаткове завдання", "Обчислити суму значень функції"),
]:
    cells = table.add_row().cells
    cells[0].text, cells[1].text = label, value
    for cell in cells:
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        for p in cell.paragraphs:
            p.paragraph_format.first_line_indent = Cm(0)
            p.paragraph_format.line_spacing = 1.0
            p.paragraph_format.space_after = Pt(0)
            for r in p.runs: set_font(r)

heading("Хід виконання")
add_p("Програму реалізовано у файлі lab2.dart. Початкове значення x дорівнює −1, кінцеве — 6, крок — 0,25. Цикл for перебирає аргументи, поки x не перевищить праву межу.")
add_p("Для кожного аргументу обчислюється y = x × x + x − 4. Значення x і y виводяться з точністю до двох і чотирьох знаків після коми відповідно. Після виведення y додається до змінної sum.")
add_p("Кількість точок табулювання становить (6 − (−1)) / 0,25 + 1 = 29. На кінцях діапазону: y(−1) = −4, y(6) = 38.")
add_p(f"За результатами обчислення сума всіх значень функції дорівнює {total:.4f}.")

heading("Запуск програми")
add_p("У терміналі з кореневої папки проєкту виконати команду:", after=2)
p = add_p("dart run lab2.dart", WD_ALIGN_PARAGRAPH.LEFT, indent=False, after=4)
for r in p.runs:
    r.font.name = "Consolas"
    r._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), "Consolas")
add_p("Точка входу програми — lab2.dart; Android-емулятор для цієї консольної роботи не потрібен.", after=2)
p = add_p("Репозиторій проєкту: ", WD_ALIGN_PARAGRAPH.LEFT, indent=False, after=0)
hyperlink(p, "labs_cross_platf на GitHub", GITHUB)

# Full console output table.
doc.add_page_break()
heading("Приклад виводу програми")
add_p("Програма обчислює 29 пар значень у межах від −1 до 6 включно:", indent=False, after=8)
out = doc.add_table(rows=1, cols=2)
out.alignment = WD_TABLE_ALIGNMENT.CENTER
out.style = "Table Grid"
out.autofit = False
out.columns[0].width = Cm(7)
out.columns[1].width = Cm(8.5)
for cell, value in zip(out.rows[0].cells, ("x", "y")):
    cell.text = value
    for p in cell.paragraphs:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.first_line_indent = Cm(0)
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.space_after = Pt(0)
        for r in p.runs: set_font(r, bold=True)
for x, y in points:
    cells = out.add_row().cells
    cells[0].text, cells[1].text = x, y
    for cell in cells:
        for p in cell.paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.first_line_indent = Cm(0)
            p.paragraph_format.line_spacing = 1.0
            p.paragraph_format.space_after = Pt(0)
            for r in p.runs: set_font(r)
p = add_p(f"Сума значень функції: {total:.4f}", WD_ALIGN_PARAGRAPH.LEFT, bold=True, indent=False, before=8, after=0)
p.paragraph_format.keep_with_next = False

# One conclusion, last section.
doc.add_page_break()
heading("Висновок")
add_p("У лабораторній роботі створено Dart-програму для табулювання функції y = x² + x − 4 на відрізку [−1, 6] із кроком 0,25. Цикл for обчислює та виводить 29 значень функції.")
add_p(f"Додаткове завдання виконано: суму отриманих значень обчислено як {total:.4f}. Під час роботи закріплено використання змінних, арифметичних виразів, циклу for і форматування виводу.")

doc.core_properties.title = "Звіт до лабораторної роботи № 2"
doc.core_properties.subject = "Основи мови програмування Dart"
doc.core_properties.author = "Пелип Дмитро"
doc.save(OUT)
print(OUT)
print("points=", len(points), "sum=", f"{total:.4f}", "bytes=", OUT.stat().st_size)
