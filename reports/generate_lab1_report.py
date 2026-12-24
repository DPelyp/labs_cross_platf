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
import qrcode

OUT = ROOT / "Lab1_Report.docx"
APPETIZE_URL = "https://appetize.io/app/b_ujj276trsqcv527mu5epjpzqqe"
GITHUB_URL = "https://github.com/DPelyp/labs_cross_platf"
QR_PATH = ROOT / "assets" / "lab1_appetize_qr.png"

qr = qrcode.QRCode(version=None, error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=12, border=4)
qr.add_data(APPETIZE_URL)
qr.make(fit=True)
qr.make_image(fill_color="black", back_color="white").save(QR_PATH)

doc = Document()
section = doc.sections[0]
section.page_width = Cm(21)
section.page_height = Cm(29.7)
section.top_margin = Cm(2)
section.bottom_margin = Cm(2)
section.left_margin = Cm(3)
section.right_margin = Cm(1.5)
section.different_first_page_header_footer = True

def set_font(run, bold=None, italic=None):
    run.font.name = "Times New Roman"
    run._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), "Times New Roman")
    run.font.size = Pt(14)
    if bold is not None: run.bold = bold
    if italic is not None: run.italic = italic

for style_name in ["Normal", "Title", "Subtitle", "Heading 1", "Heading 2", "Caption"]:
    style = doc.styles[style_name]
    style.font.name = "Times New Roman"
    style._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), "Times New Roman")
    style.font.size = Pt(14)
    if style_name in ("Heading 1", "Heading 2"): style.font.bold = True
    style.paragraph_format.line_spacing = 1.5
    style.paragraph_format.space_after = Pt(6)
doc.styles["Normal"].paragraph_format.first_line_indent = Cm(1.25)

def add_p(text="", align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold=False, first_indent=True, before=0, after=6):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.first_line_indent = Cm(1.25) if first_indent else Cm(0)
    if text: set_font(p.add_run(text), bold=bold)
    return p

def add_heading(text):
    p = add_p(text, WD_ALIGN_PARAGRAPH.LEFT, bold=True, first_indent=False, before=8, after=6)
    p.paragraph_format.keep_with_next = True
    return p

def add_hyperlink(p, label, url):
    rid = p.part.relate_to(url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True)
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), rid)
    run = OxmlElement("w:r")
    props = OxmlElement("w:rPr")
    fonts = OxmlElement("w:rFonts")
    for key in ("ascii", "hAnsi", "eastAsia"): fonts.set(qn("w:" + key), "Times New Roman")
    props.append(fonts)
    size = OxmlElement("w:sz"); size.set(qn("w:val"), "28"); props.append(size)
    color = OxmlElement("w:color"); color.set(qn("w:val"), "0563C1"); props.append(color)
    run.append(props)
    t = OxmlElement("w:t"); t.text = label; run.append(t)
    hyperlink.append(run)
    p._p.append(hyperlink)

def set_page_number(p):
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Cm(0)
    r = p.add_run(); set_font(r)
    field = OxmlElement("w:fldSimple"); field.set(qn("w:instr"), "PAGE"); p._p.append(field)

set_page_number(section.footer.paragraphs[0])
section.first_page_footer.paragraphs[0].text = ""

# Academic title page matching the supplied sample.
add_p("МІНІСТЕРСТВО ОСВІТИ І НАУКИ УКРАЇНИ", WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_indent=False, after=2)
add_p("Луцький національний технічний університет", WD_ALIGN_PARAGRAPH.CENTER, first_indent=False, after=2)
add_p("Кафедра інженерії програмного забезпечення", WD_ALIGN_PARAGRAPH.CENTER, first_indent=False, after=0)

add_p("ЗВІТ", WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_indent=False, before=58, after=4)
add_p("з лабораторної роботи № 1", WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_indent=False, after=2)
add_p("з дисципліни «Кросплатформне програмування»", WD_ALIGN_PARAGRAPH.CENTER, first_indent=False, after=24)
add_p("Тема: «Підготовка середовища Flutter та створення першого застосунку»", WD_ALIGN_PARAGRAPH.CENTER, first_indent=False, after=0)

add_p("Виконав: студент гр. ІПЗз-31", WD_ALIGN_PARAGRAPH.RIGHT, first_indent=False, before=76, after=2)
add_p("Пелип Д. І.", WD_ALIGN_PARAGRAPH.RIGHT, first_indent=False, after=2)
add_p("Луцьк — 2026", WD_ALIGN_PARAGRAPH.CENTER, first_indent=False, before=150, after=0)
doc.add_page_break()

# Main report.
add_heading("Мета роботи")
add_p("Підготувати середовище розробки Flutter, створити простий мобільний застосунок, запустити його на Android-емуляторі та зібрати APK.")

add_heading("Індивідуальне завдання, варіант 9")
table = doc.add_table(rows=1, cols=2)
table.alignment = WD_TABLE_ALIGNMENT.CENTER
table.style = "Table Grid"
table.autofit = False
table.columns[0].width = Cm(5)
table.columns[1].width = Cm(10.5)
for cell, value in zip(table.rows[0].cells, ["Параметр", "Значення"]):
    cell.text = value
    for p in cell.paragraphs:
        p.paragraph_format.first_line_indent = Cm(0)
        p.paragraph_format.line_spacing = 1.5
        for run in p.runs: set_font(run, bold=True)
for label, value in [
    ("Колір теми", "Жовтий, Colors.yellow"),
    ("Крок лічильника", "+2 за одне натискання"),
    ("Іконка кнопки", "Icons.person"),
    ("Заголовок", "ІПЗз-31: Dmytro's first Flutter App"),
]:
    cells = table.add_row().cells
    cells[0].text, cells[1].text = label, value
    for cell in cells:
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        for p in cell.paragraphs:
            p.paragraph_format.first_line_indent = Cm(0)
            p.paragraph_format.line_spacing = 1.5
            p.paragraph_format.space_after = Pt(2)
            for run in p.runs: set_font(run)

add_heading("Хід виконання")
add_p("Для роботи створено окрему точку входу lib/main_lab1.dart. Кореневий віджет Lab1App запускає MaterialApp, задає назву застосунку та формує кольорову схему з жовтим початковим кольором.")
add_p("Екран Lab1HomePage побудований на основі Scaffold. У верхній панелі показано персоналізований заголовок. У центрі розміщено пояснювальний текст і значення лічильника, а внизу праворуч — FloatingActionButton з іконкою людини.")
add_p("Лічильник зберігається у стані віджета як ціле число. Метод _incrementCounter() викликає setState та додає до значення 2. Тому після одного натискання початкове значення 0 змінюється на 2.")
add_p("У реалізації використано MaterialApp, ThemeData, ColorScheme.fromSeed, StatefulWidget, setState, Scaffold, AppBar, Center, Column, Text і FloatingActionButton.")

add_heading("Запуск і збирання")
add_p("Запуск лабораторної роботи №1 на Android-емуляторі з кореня проєкту:")
p = add_p("flutter run -t lib/main_lab1.dart", WD_ALIGN_PARAGRAPH.LEFT, first_indent=False)
for run in p.runs:
    set_font(run)
    run.font.name = "Consolas"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "Consolas")
add_p("Release APK збирається командою flutter build apk --release -t lib/main_lab1.dart. Файл результату створюється за шляхом build/app/outputs/flutter-apk/app-release.apk.")
add_p("Застосунок також опубліковано для запуску в браузері через Appetize. QR-код для переходу наведено на окремій сторінці звіту.")

add_heading("Посилання на результат")
p = add_p("Демонстрація у Appetize: ", WD_ALIGN_PARAGRAPH.LEFT, first_indent=False)
add_hyperlink(p, "відкрити застосунок", APPETIZE_URL)
p = add_p("Репозиторій проєкту: ", WD_ALIGN_PARAGRAPH.LEFT, first_indent=False)
add_hyperlink(p, "labs_cross_platf на GitHub", GITHUB_URL)

# Screenshot of the running application.
doc.add_page_break()
add_p("Результат запуску застосунку", WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_indent=False, after=4)
p = add_p("Після одного натискання кнопки значення лічильника збільшилось з 0 до 2.", WD_ALIGN_PARAGRAPH.CENTER, first_indent=False, after=8)
p.paragraph_format.keep_with_next = True
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.first_line_indent = Cm(0)
p.paragraph_format.space_after = Pt(5)
p.add_run().add_picture(str(ROOT / "assets" / "lab1_counter.png"), height=Cm(18.5))
add_p("Рисунок 1 — Головний екран застосунку після одного натискання", WD_ALIGN_PARAGRAPH.CENTER, first_indent=False, after=0)

# QR code page.
doc.add_page_break()
add_p("QR-код для запуску застосунку", WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_indent=False, after=10)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.first_line_indent = Cm(0)
p.add_run().add_picture(str(QR_PATH), width=Cm(7.5))
add_p("Відскануйте код камерою телефона, щоб відкрити застосунок в Appetize.", WD_ALIGN_PARAGRAPH.CENTER, first_indent=False, after=8)
p = add_p(APPETIZE_URL, WD_ALIGN_PARAGRAPH.CENTER, first_indent=False, after=0)
add_hyperlink(p, APPETIZE_URL, APPETIZE_URL)

# The conclusion is the final section and appears once.
doc.add_page_break()
add_heading("Висновок")
add_p("Під час лабораторної роботи підготовлено Flutter-застосунок і запущено його на Android-емуляторі. Для варіанта 9 налаштовано жовту кольорову схему, персоналізований заголовок та кнопку з іконкою людини.")
add_p("Реалізовано лічильник, значення якого збільшується на 2 після кожного натискання. Запуск окремої точки входу lib/main_lab1.dart і збирання APK підтверджено; QR-код та посилання дають змогу відкрити вебдемонстрацію застосунку.")

doc.core_properties.title = "Звіт до лабораторної роботи № 1"
doc.core_properties.subject = "Підготовка середовища Flutter та створення першого застосунку"
doc.core_properties.author = "Пелип Дмитро"
doc.save(OUT)
print(OUT)
print("bytes=", OUT.stat().st_size)
print("qr=", QR_PATH)
