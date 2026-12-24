from pathlib import Path
import sys

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT / ".pydeps"))
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT, WD_ROW_HEIGHT_RULE
from docx.shared import Cm, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

OUT = ROOT / "Lab4_Report.docx"
GITHUB = "https://github.com/DPelyp/labs_cross_platf"

changes = [
    ("1", "Кольорову схему змінено на зелену, Colors.green."),
    ("2", "Увімкнено Material 3."),
    ("3", "Задано персоналізований заголовок ІПЗз-31: Dmytro's first Flutter App."),
    ("4", "Заголовок AppBar вирівняно по центру."),
    ("5", "Для AppBar використано колір primaryContainer."),
    ("6", "Для фону сторінки використано колір surface поточної теми."),
    ("7", "Лічильник показано перед поясненням і виділено великим напівжирним шрифтом."),
    ("8", "Метод _incrementCounter збільшує значення на 2 за натискання."),
    ("9", "Додано розширену кнопку з іконкою Icons.person і написом «Додати 2»."),
    ("10", "Для кнопки встановлено зелений основний колір теми."),
]

doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21), Cm(29.7)
sec.top_margin, sec.bottom_margin = Cm(2), Cm(2)
sec.left_margin, sec.right_margin = Cm(3), Cm(1.5)
sec.different_first_page_header_footer = True

def font(run, bold=None):
    run.font.name = "Times New Roman"
    run._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), "Times New Roman")
    run.font.size = Pt(14)
    if bold is not None: run.bold = bold

for name in ["Normal", "Title", "Subtitle", "Heading 1", "Heading 2", "Caption"]:
    st = doc.styles[name]
    st.font.name = "Times New Roman"
    st._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), "Times New Roman")
    st.font.size = Pt(14)
    if name in ("Heading 1", "Heading 2"): st.font.bold = True
    st.paragraph_format.line_spacing = 1.5
    st.paragraph_format.space_after = Pt(6)
doc.styles["Normal"].paragraph_format.first_line_indent = Cm(1.25)

def para(text="", align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold=False, indent=True, before=0, after=6, spacing=1.5):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.line_spacing = spacing
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.first_line_indent = Cm(1.25) if indent else Cm(0)
    if text: font(p.add_run(text), bold)
    return p

def heading(text):
    p = para(text, WD_ALIGN_PARAGRAPH.LEFT, True, False, 8, 5)
    p.paragraph_format.keep_with_next = True
    return p

def hyperlink(p, label, url):
    rid = p.part.relate_to(url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True)
    link = OxmlElement("w:hyperlink"); link.set(qn("r:id"), rid)
    r = OxmlElement("w:r"); rp = OxmlElement("w:rPr")
    rf = OxmlElement("w:rFonts")
    for key in ("ascii", "hAnsi", "eastAsia"): rf.set(qn("w:" + key), "Times New Roman")
    rp.append(rf)
    size = OxmlElement("w:sz"); size.set(qn("w:val"), "28"); rp.append(size)
    color = OxmlElement("w:color"); color.set(qn("w:val"), "0563C1"); rp.append(color)
    r.append(rp); t = OxmlElement("w:t"); t.text = label; r.append(t); link.append(r); p._p.append(link)

# Academic title page.
para("МІНІСТЕРСТВО ОСВІТИ І НАУКИ УКРАЇНИ", WD_ALIGN_PARAGRAPH.CENTER, True, False, after=2)
para("Луцький національний технічний університет", WD_ALIGN_PARAGRAPH.CENTER, indent=False, after=2)
para("Кафедра інженерії програмного забезпечення", WD_ALIGN_PARAGRAPH.CENTER, indent=False, after=0)
para("ЗВІТ", WD_ALIGN_PARAGRAPH.CENTER, True, False, before=58, after=4)
para("з лабораторної роботи № 4", WD_ALIGN_PARAGRAPH.CENTER, True, False, after=2)
para("з дисципліни «Кросплатформне програмування»", WD_ALIGN_PARAGRAPH.CENTER, indent=False, after=24)
para("Тема: «Дослідження основних концепцій SDK Flutter»", WD_ALIGN_PARAGRAPH.CENTER, indent=False)
para("Виконав: студент гр. ІПЗз-31", WD_ALIGN_PARAGRAPH.RIGHT, indent=False, before=76, after=2)
para("Пелип Д. І.", WD_ALIGN_PARAGRAPH.RIGHT, indent=False, after=2)
para("Луцьк — 2026", WD_ALIGN_PARAGRAPH.CENTER, indent=False, before=150, after=0)
doc.add_page_break()

heading("Мета роботи")
para("Створити простий desktop-застосунок на Flutter і внести до нього десять довільних змін, пронумерувавши кожну та пояснивши її коментарем у коді.")

heading("Індивідуальне завдання, варіант 9")
table = doc.add_table(rows=1, cols=2)
table.alignment = WD_TABLE_ALIGNMENT.CENTER
table.style = "Table Grid"
table.autofit = False
table.columns[0].width = Cm(5)
table.columns[1].width = Cm(10.5)
for cell, val in zip(table.rows[0].cells, ("Параметр", "Значення")):
    cell.text = val
    for p in cell.paragraphs:
        p.paragraph_format.first_line_indent = Cm(0); p.paragraph_format.line_spacing = 1; p.paragraph_format.space_after = Pt(0)
        for r in p.runs: font(r, True)
for label, val in [
    ("Цільова платформа", "Windows desktop"),
    ("Колір теми", "Зелений, Colors.green"),
    ("Крок лічильника", "+2 за натискання"),
    ("Іконка кнопки", "Icons.person"),
    ("Файл точки входу", "lib/main_lab4.dart"),
]:
    cells = table.add_row().cells
    cells[0].text, cells[1].text = label, val
    for cell in cells:
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        for p in cell.paragraphs:
            p.paragraph_format.first_line_indent = Cm(0); p.paragraph_format.line_spacing = 1; p.paragraph_format.space_after = Pt(1)
            for r in p.runs: font(r)

heading("Опис внесених змін")
ct = doc.add_table(rows=1, cols=2)
ct.alignment = WD_TABLE_ALIGNMENT.CENTER
ct.style = "Table Grid"
ct.autofit = False
ct.columns[0].width = Cm(1.2)
ct.columns[1].width = Cm(14.3)
for cell, val in zip(ct.rows[0].cells, ("№", "Зміна")):
    cell.text = val
    for p in cell.paragraphs:
        p.paragraph_format.first_line_indent = Cm(0); p.paragraph_format.line_spacing = 1; p.paragraph_format.space_after = Pt(0)
        for r in p.runs: font(r, True)
for n, description in changes:
    cells = ct.add_row().cells
    cells[0].text, cells[1].text = n, description
    for cell in cells:
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        for p in cell.paragraphs:
            p.paragraph_format.first_line_indent = Cm(0); p.paragraph_format.line_spacing = 1.0; p.paragraph_format.space_after = Pt(0)
            for r in p.runs: font(r)

heading("Хід виконання")
para("Застосунок реалізовано у файлі lib/main_lab4.dart. Кореневий віджет MyApp створює MaterialApp із темою Material 3 та передає сторінці заголовок. Стан лічильника зберігається у StatefulWidget, а оновлення виконується через setState.")
para("Усі десять змін позначено коментарями // 1 … // 10 безпосередньо у файлі. Зміни охоплюють зелену тему, AppBar, фон, порядок і розмір елементів, логіку лічильника та окремий зелений колір кнопки.")

heading("Запуск і результат")
para("Для запуску desktop-версії з кореня проєкту виконай команду:")
p = para("flutter run -d windows -t lib/main_lab4.dart", WD_ALIGN_PARAGRAPH.LEFT, indent=False, after=3)
for r in p.runs:
    r.font.name = "Consolas"
    r._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), "Consolas")
para("На екрані відображаються зелена кольорова схема, персоналізований заголовок, лічильник і пояснювальний текст. Розширена зелена кнопка «Додати 2» з іконкою людини збільшує лічильник на два.")
p = para("Посилання на GitHub: ", WD_ALIGN_PARAGRAPH.LEFT, indent=False, after=0)
hyperlink(p, GITHUB, GITHUB)

heading("Приклад виконання")
para("Після запуску лічильник має початкове значення 0. Натискання кнопки «Додати 2» викликає _incrementCounter(), який додає 2 до стану віджета.")
for line in [
    "Початкове значення: 0",
    "Натискання кнопки «Додати 2»",
    "Значення після натискання: 2",
    "Повторне натискання кнопки «Додати 2»",
    "Значення після другого натискання: 4",
]:
    p = para(line, WD_ALIGN_PARAGRAPH.LEFT, indent=False, after=2, spacing=1.0)
    for r in p.runs:
        r.font.name = "Consolas"
        r._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), "Consolas")

# Screenshot placeholders for the two observed app states.
def screenshot_placeholder(title, description, caption, filename):
    doc.add_page_break()
    heading(title)
    para(description, WD_ALIGN_PARAGRAPH.JUSTIFY, indent=True, after=12)

    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    table.columns[0].width = Cm(15.5)
    table.style = "Table Grid"
    row = table.rows[0]
    row.height = Cm(14.5)
    row.height_rule = WD_ROW_HEIGHT_RULE.EXACTLY
    cell = row.cells[0]
    cell.width = Cm(15.5)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    cell.text = f"МІСЦЕ ДЛЯ СКРІНШОТА\\n\\nВстав сюди зображення з Appetize\\n\\nРекомендоване ім’я файла: {filename}"
    for p in cell.paragraphs:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.first_line_indent = Cm(0)
        p.paragraph_format.line_spacing = 1.2
        for run in p.runs:
            font(run)
            run.font.color.rgb = RGBColor(110, 120, 110)

    p = para(caption, WD_ALIGN_PARAGRAPH.CENTER, indent=False, before=5, after=0)
    for run in p.runs:
        run.italic = True

screenshot_placeholder(
    "Скріншот 1 — початковий стан",
    "Після відкриття застосунку лічильник має значення 0. На екрані видно зелену верхню панель, персоналізований заголовок та кнопку «Додати 2».",
    "Рисунок 1 — Початковий екран застосунку з лічильником 0",
    "lab4_counter_0.png",
)
screenshot_placeholder(
    "Скріншот 2 — результат роботи лічильника",
    "Після двох натискань кнопки «Додати 2» значення лічильника змінюється з 0 на 4. Знімок підтверджує крок збільшення +2.",
    "Рисунок 2 — Екран застосунку після двох натискань, лічильник 4",
    "lab4_counter_4.png",
)

# QR code for the repository link.
doc.add_page_break()
heading("QR-код репозиторію")
para("Відскануйте QR-код камерою телефона, щоб відкрити GitHub-репозиторій із кодом лабораторних робіт.", WD_ALIGN_PARAGRAPH.CENTER, indent=False)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.first_line_indent = Cm(0)
p.add_run().add_picture(str(ROOT / "assets" / "lab4_github_qr.png"), width=Cm(7.5))
p = para(GITHUB, WD_ALIGN_PARAGRAPH.CENTER, indent=False)
hyperlink(p, GITHUB, GITHUB)

# One conclusion, at the end.
doc.add_page_break()
heading("Висновок")
para("У лабораторній роботі створено desktop-застосунок Flutter та внесено десять пронумерованих змін, кожну з яких пояснено коментарем у коді. Жовту палітру замінено зеленою, а лічильник збільшується на 2 після кожного натискання. Приклад підтверджує зміну значення з 0 на 2 і далі на 4. Застосунок запускається окремою точкою входу lib/main_lab4.dart.")
doc.core_properties.title = "Звіт до лабораторної роботи № 4"
doc.core_properties.subject = "Дослідження основних концепцій SDK Flutter"
doc.core_properties.author = "Пелип Дмитро"
doc.save(OUT)
print(OUT, "bytes=", OUT.stat().st_size)
