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

OUT = ROOT / "Lab6_Report_Updated.docx"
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
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    run.font.size = Pt(14)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic

# Use requested typeface and size throughout, including built-in styles.
for style_name in ["Normal", "Title", "Subtitle", "Heading 1", "Heading 2", "Caption"]:
    style = doc.styles[style_name]
    style.font.name = "Times New Roman"
    style._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    style.font.size = Pt(14)
    style.font.color.rgb = None
    if style_name in ("Heading 1", "Heading 2"):
        style.font.bold = True
    style.paragraph_format.line_spacing = 1.5
    style.paragraph_format.space_after = Pt(6)

normal = doc.styles["Normal"]
normal.paragraph_format.line_spacing = 1.5
normal.paragraph_format.space_after = Pt(6)
normal.paragraph_format.first_line_indent = Cm(1.25)

def add_p(text="", align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold=False, first_indent=True, before=0, after=6):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.first_line_indent = Cm(1.25) if first_indent else Cm(0)
    if text:
        r = p.add_run(text)
        set_font(r, bold=bold)
    return p

def add_heading(text):
    p = doc.add_paragraph()
    p.paragraph_format.keep_with_next = True
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.5
    r = p.add_run(text)
    set_font(r, bold=True)
    return p

def add_hyperlink(p, label, url):
    part = p.part
    rid = part.relate_to(url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True)
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), rid)
    run = OxmlElement("w:r")
    props = OxmlElement("w:rPr")
    fonts = OxmlElement("w:rFonts")
    fonts.set(qn("w:ascii"), "Times New Roman")
    fonts.set(qn("w:hAnsi"), "Times New Roman")
    fonts.set(qn("w:eastAsia"), "Times New Roman")
    props.append(fonts)
    size = OxmlElement("w:sz")
    size.set(qn("w:val"), "28")
    props.append(size)
    color = OxmlElement("w:color")
    color.set(qn("w:val"), "0563C1")
    props.append(color)
    run.append(props)
    t = OxmlElement("w:t")
    t.text = label
    run.append(t)
    hyperlink.append(run)
    p._p.append(hyperlink)

def add_page_number(paragraph):
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.first_line_indent = Cm(0)
    run = paragraph.add_run()
    set_font(run)
    fld = OxmlElement("w:fldSimple")
    fld.set(qn("w:instr"), "PAGE")
    paragraph._p.append(fld)

# Header/footer: omit visible number on the academic title page.
add_page_number(section.footer.paragraphs[0])
section.first_page_footer.paragraphs[0].text = ""

# Academic title page, matching the supplied university report example.
add_p("МІНІСТЕРСТВО ОСВІТИ І НАУКИ УКРАЇНИ", WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_indent=False, after=2)
add_p("Луцький національний технічний університет", WD_ALIGN_PARAGRAPH.CENTER, first_indent=False, after=2)
add_p("Кафедра інженерії програмного забезпечення", WD_ALIGN_PARAGRAPH.CENTER, first_indent=False, after=0)

p = add_p("ЗВІТ", WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_indent=False, before=58, after=4)
add_p("з лабораторної роботи № 6", WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_indent=False, after=2)
add_p("з дисципліни «Кросплатформне програмування»", WD_ALIGN_PARAGRAPH.CENTER, first_indent=False, after=24)
add_p("Тема: «Створення інтерфейсу авторизації у Flutter»", WD_ALIGN_PARAGRAPH.CENTER, first_indent=False, after=0)

p = add_p("", WD_ALIGN_PARAGRAPH.RIGHT, first_indent=False, before=76, after=2)
set_font(p.add_run("Виконав: студент гр. ІПЗз-31"))
p = add_p("", WD_ALIGN_PARAGRAPH.RIGHT, first_indent=False, after=2)
set_font(p.add_run("Пелип Д. І."))

p = add_p("", WD_ALIGN_PARAGRAPH.CENTER, first_indent=False, before=150, after=0)
set_font(p.add_run("Луцьк — 2026"))

doc.add_page_break()

# Report body.
add_heading("Мета та завдання роботи")
add_p("Мета роботи — закріпити навички побудови мобільного інтерфейсу у Flutter, створивши екрани авторизації, реєстрації та відновлення паролю й організувавши переходи між ними.")
add_p("Завдання роботи — реалізувати форму входу з переходами до створення облікового запису та відновлення паролю; додати перевірку введених полів і демонстраційні повідомлення після надсилання форм.")

add_heading("Структура застосунку")
table = doc.add_table(rows=1, cols=2)
table.alignment = WD_TABLE_ALIGNMENT.CENTER
table.style = "Table Grid"
table.autofit = False
table.columns[0].width = Cm(3.2)
table.columns[1].width = Cm(12.3)
headers = ["Екран", "Елементи та поведінка"]
for cell, value in zip(table.rows[0].cells, headers):
    cell.text = value
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    for p in cell.paragraphs:
        p.paragraph_format.first_line_indent = Cm(0)
        p.paragraph_format.line_spacing = 1.5
        for r in p.runs: set_font(r, bold=True)
for label, desc in [
("Авторизація", "Поля логіна та пароля, перемикач видимості пароля, кнопка входу, перехід до реєстрації та відновлення."),
("Реєстрація", "Поля імені користувача, логіна й пароля, перевірка мінімальної довжини пароля та кнопка реєстрації."),
("Відновлення", "Поле логіна або email, кнопка надсилання запиту та повернення до входу.")
]:
    cells = table.add_row().cells
    cells[0].text = label
    cells[1].text = desc
    for cell in cells:
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        for p in cell.paragraphs:
            p.paragraph_format.first_line_indent = Cm(0)
            p.paragraph_format.line_spacing = 1.5
            p.paragraph_format.space_after = Pt(2)
            for r in p.runs: set_font(r)

add_heading("Реалізація")
add_p("Точка входу програми розташована у файлі lib/main_lab6.dart. Для екранів авторизації, реєстрації та відновлення створено окремі віджети зі станом. Спільну структуру сторінок формує віджет _AuthPage: він розміщує логотип, заголовок, короткий опис і вміст форми.")
add_p("Інтерфейс побудовано з віджетів Scaffold, SafeArea, SingleChildScrollView, Form, TextFormField, ElevatedButton, OutlinedButton і TextButton. Переходи між сторінками виконуються за допомогою Navigator та MaterialPageRoute. Контролери текстових полів звільняються у методі dispose().")
add_p("Перевірка форм не дозволяє надсилати порожні обов’язкові поля. Під час реєстрації пароль має містити щонайменше шість символів. Перемикач на екрані авторизації показує або приховує пароль.")
add_p("Після успішної локальної перевірки форми застосунок виводить діалогове підтвердження. Серверну авторизацію не підключено: вхід, реєстрація та відновлення паролю реалізовані як демонстраційна взаємодія.")
add_heading("Запуск застосунку")
add_p("Застосунок запускається з кореневої папки Flutter-проєкту командою:")
p = add_p("flutter run -t lib/main_lab6.dart", WD_ALIGN_PARAGRAPH.LEFT, first_indent=False, before=0, after=10)
for r in p.runs:
    set_font(r)
    r.font.name = "Consolas"
    r._element.rPr.rFonts.set(qn("w:eastAsia"), "Consolas")
add_p("Для збирання release APK можна виконати команду flutter build apk --release -t lib/main_lab6.dart. Готовий APK зберігається за шляхом build/app/outputs/flutter-apk/app-release.apk.")
add_heading("Посилання на результат")
p = add_p("Демонстрація у Appetize: ", WD_ALIGN_PARAGRAPH.LEFT, first_indent=False, after=6)
add_hyperlink(p, "відкрити застосунок", "https://appetize.io/app/b_ujj276trsqcv527mu5epjpzqqe")
p = add_p("Репозиторій проєкту: ", WD_ALIGN_PARAGRAPH.LEFT, first_indent=False, after=6)
add_hyperlink(p, "labs_cross_platf на GitHub", "https://github.com/DPelyp/labs_cross_platf")
# Screenshots on separate pages with native captions.
figures = [
("Екран авторизації", "Стартова сторінка з полями логіна та пароля, дією входу й переходами до суміжних форм.", ROOT / "assets" / "lab6_login.png"),
("Екран реєстрації", "Форма створення облікового запису з полями імені користувача, логіна та пароля.", ROOT / "assets" / "lab6_signup.png"),
("Екран відновлення паролю", "Форма для введення логіна або адреси електронної пошти та надсилання запиту.", ROOT / "assets" / "lab6_recovery.png")
]
for i, (title, desc, image_path) in enumerate(figures, 1):
    doc.add_page_break()
    p = add_p(title, WD_ALIGN_PARAGRAPH.CENTER, bold=True, first_indent=False, after=4)
    p.paragraph_format.keep_with_next = True
    p = add_p(desc, WD_ALIGN_PARAGRAPH.CENTER, first_indent=False, after=8)
    p.paragraph_format.keep_with_next = True
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.space_after = Pt(5)
    p.add_run().add_picture(str(image_path), height=Cm(18.5))
    p = add_p(f"Рисунок {i} — {title.lower()}", WD_ALIGN_PARAGRAPH.CENTER, first_indent=False, after=0)
    p.paragraph_format.keep_with_next = False

# Keep the conclusion as the final report section, after the screenshots.
doc.add_page_break()
add_heading("Висновок")
add_p("У ході лабораторної роботи створено мобільний Flutter-застосунок із трьома пов’язаними екранами: авторизації, реєстрації та відновлення паролю. Реалізовано перевірку обов’язкових полів, перевірку довжини пароля під час реєстрації, перемикання видимості пароля та навігацію між формами.")
add_p("Під час виконання закріплено використання базових віджетів Flutter, керування станом форм і контролерами введення. Застосунок можна запустити окремою точкою входу lib/main_lab6.dart.")

# Ensure all table text is 14pt Times New Roman; keep document metadata neutral.
doc.core_properties.title = "Звіт до лабораторної роботи № 6"
doc.core_properties.subject = "Створення інтерфейсу авторизації у Flutter"
doc.core_properties.author = "Пелип Дмитро"
doc.save(OUT)
print(OUT)
print(f"bytes={OUT.stat().st_size}")
