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

OUT = ROOT / "Lab3_Report.docx"
GITHUB = "https://github.com/DPelyp/labs_cross_platf"

all_points=[]
x=-5.0
while x <= 5.0:
    if x != 0.0:
        all_points.append((f"{x:.2f}",f"{16/(x*x):.4f}"))
    x += 0.25
minimum=min(float(y) for _,y in all_points)
maximum=max(float(y) for _,y in all_points)

doc=Document()
section=doc.sections[0]
section.page_width=Cm(21)
section.page_height=Cm(29.7)
section.top_margin=Cm(2)
section.bottom_margin=Cm(2)
section.left_margin=Cm(3)
section.right_margin=Cm(1.5)
section.different_first_page_header_footer=True

def set_font(run,bold=None):
    run.font.name="Times New Roman"
    run._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"),"Times New Roman")
    run.font.size=Pt(14)
    if bold is not None: run.bold=bold

for name in ["Normal","Title","Subtitle","Heading 1","Heading 2","Caption"]:
    style=doc.styles[name]
    style.font.name="Times New Roman"
    style._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"),"Times New Roman")
    style.font.size=Pt(14)
    if name in ("Heading 1","Heading 2"): style.font.bold=True
    style.paragraph_format.line_spacing=1.5
    style.paragraph_format.space_after=Pt(6)
doc.styles["Normal"].paragraph_format.first_line_indent=Cm(1.25)

def para(text="",align=WD_ALIGN_PARAGRAPH.JUSTIFY,bold=False,indent=True,before=0,after=6,spacing=1.5):
    p=doc.add_paragraph()
    p.alignment=align
    p.paragraph_format.line_spacing=spacing
    p.paragraph_format.space_before=Pt(before)
    p.paragraph_format.space_after=Pt(after)
    p.paragraph_format.first_line_indent=Cm(1.25) if indent else Cm(0)
    if text: set_font(p.add_run(text),bold)
    return p

def heading(text):
    p=para(text,WD_ALIGN_PARAGRAPH.LEFT,True,False,8,5)
    p.paragraph_format.keep_with_next=True
    return p

def hyperlink(p,label,url):
    rid=p.part.relate_to(url,"http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",is_external=True)
    link=OxmlElement("w:hyperlink"); link.set(qn("r:id"),rid)
    r=OxmlElement("w:r"); rp=OxmlElement("w:rPr")
    rf=OxmlElement("w:rFonts")
    for key in ("ascii","hAnsi","eastAsia"): rf.set(qn("w:"+key),"Times New Roman")
    rp.append(rf)
    sz=OxmlElement("w:sz"); sz.set(qn("w:val"),"28"); rp.append(sz)
    color=OxmlElement("w:color"); color.set(qn("w:val"),"0563C1"); rp.append(color)
    r.append(rp); t=OxmlElement("w:t"); t.text=label; r.append(t); link.append(r); p._p.append(link)

def page_num(p):
    p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent=Cm(0)
    r=p.add_run(); set_font(r)
    field=OxmlElement("w:fldSimple"); field.set(qn("w:instr"),"PAGE"); p._p.append(field)

# Page numbering intentionally omitted per report formatting request.
section.first_page_footer.paragraphs[0].text=""

# Academic title page.
para("МІНІСТЕРСТВО ОСВІТИ І НАУКИ УКРАЇНИ",WD_ALIGN_PARAGRAPH.CENTER,True,False,after=2)
para("Луцький національний технічний університет",WD_ALIGN_PARAGRAPH.CENTER,indent=False,after=2)
para("Кафедра інженерії програмного забезпечення",WD_ALIGN_PARAGRAPH.CENTER,indent=False,after=0)
para("ЗВІТ",WD_ALIGN_PARAGRAPH.CENTER,True,False,58,4)
para("з лабораторної роботи № 3",WD_ALIGN_PARAGRAPH.CENTER,True,False,after=2)
para("з дисципліни «Кросплатформне програмування»",WD_ALIGN_PARAGRAPH.CENTER,indent=False,after=24)
para("Тема: «Класи та табулювання функції мовою Dart»",WD_ALIGN_PARAGRAPH.CENTER,indent=False,after=0)
para("Виконав: студент гр. ІПЗз-31",WD_ALIGN_PARAGRAPH.RIGHT,indent=False,before=76,after=2)
para("Пелип Д. І.",WD_ALIGN_PARAGRAPH.RIGHT,indent=False,after=2)
para("Луцьк — 2026",WD_ALIGN_PARAGRAPH.CENTER,indent=False,before=150,after=0)
doc.add_page_break()

# Assignment and implementation.
heading("Мета роботи")
para("Реалізувати табулювання функції в окремому класі, застосувати цикл while, налаштування об’єкта та знайти мінімальне й максимальне значення функції.")

heading("Індивідуальне завдання, варіант 9")
table=doc.add_table(rows=1,cols=2)
table.alignment=WD_TABLE_ALIGNMENT.CENTER
table.style="Table Grid"
table.autofit=False
table.columns[0].width=Cm(5)
table.columns[1].width=Cm(10.5)
for cell,value in zip(table.rows[0].cells,("Параметр","Значення")):
    cell.text=value
    for p in cell.paragraphs:
        p.paragraph_format.first_line_indent=Cm(0); p.paragraph_format.line_spacing=1.0; p.paragraph_format.space_after=Pt(0)
        for r in p.runs: set_font(r,True)
for label,value in [
    ("Функція","y = 16 / x²"),
    ("Цикл табулювання","while"),
    ("Діапазон","[−5, 5], включно"),
    ("Крок","0,25, задається в конструкторі"),
    ("Додаткове завдання 1","Знайти мінімум і максимум"),
    ("Додаткове завдання 2","Д303"),
    ("Налаштування меж","setRange(from, to)"),
]:
    cells=table.add_row().cells
    cells[0].text,cells[1].text=label,value
    for cell in cells:
        cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
        for p in cell.paragraphs:
            p.paragraph_format.first_line_indent=Cm(0); p.paragraph_format.line_spacing=1.0; p.paragraph_format.space_after=Pt(0)
            for r in p.runs: set_font(r)

heading("Реалізація")
para("Клас Calc зберігає параметри табулювання та інкапсулює обчислення функції. Точка входу розміщена у файлі lab3.dart, а реалізація класу — у calc3.dart. Крок 0,25 передається конструктору Calc.")
para("За умовою Д303 діапазон за замовчуванням дорівнює [−5, 5]. Метод setRange(from, to) дозволяє змінити включні межі. Метод setVerbose керує виведенням проміжних результатів.")
para("Метод runCalc() проходить значення аргументу циклом while. Функція y = 16 / x² не визначена при x = 0, тому цю точку пропущено. Із 41 позиції діапазону обчислюються 40 значень.")
para("На краях діапазону мінімальне значення становить 0,6400 при x = −5 і x = 5. Максимум 256,0000 отримано при x = −0,25 та x = 0,25.")

heading("Запуск")
para("З кореневої папки проєкту виконати команду:")
p=para("dart run lab3.dart",WD_ALIGN_PARAGRAPH.LEFT,indent=False,after=3)
for r in p.runs:
    r.font.name="Consolas"
    r._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"),"Consolas")
p=para("Репозиторій проєкту: ",WD_ALIGN_PARAGRAPH.LEFT,indent=False,after=0)
hyperlink(p,"labs_cross_platf на GitHub",GITHUB)

def output_table(title,values):
    doc.add_page_break()
    heading(title)
    t=doc.add_table(rows=1,cols=2)
    t.alignment=WD_TABLE_ALIGNMENT.CENTER
    t.style="Table Grid"
    t.autofit=False
    t.columns[0].width=Cm(7)
    t.columns[1].width=Cm(8.5)
    for cell,value in zip(t.rows[0].cells,("x","y")):
        cell.text=value
        for p in cell.paragraphs:
            p.alignment=WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.first_line_indent=Cm(0); p.paragraph_format.line_spacing=1.0; p.paragraph_format.space_after=Pt(0)
            for r in p.runs: set_font(r,True)
    for x,y in values:
        cells=t.add_row().cells
        cells[0].text=x; cells[1].text=y
        for cell in cells:
            for p in cell.paragraphs:
                p.alignment=WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.first_line_indent=Cm(0); p.paragraph_format.line_spacing=1.0; p.paragraph_format.space_after=Pt(0)
                for r in p.runs: set_font(r)
    return t

# Complete sample output, split into two readable pages.
output_table("Приклад виводу програми: x від −5 до −0,25",all_points[:20])
para("x = 0,00: функція не визначена, точку пропущено.",WD_ALIGN_PARAGRAPH.LEFT,indent=False,before=5,after=0)

output_table("Продовження таблиці: x від 0,25 до 5",all_points[20:])
para("Кількість обчислених значень: 40",WD_ALIGN_PARAGRAPH.LEFT,True,False,before=6,after=1)
para(f"Мінімальне значення функції: {minimum:.4f}",WD_ALIGN_PARAGRAPH.LEFT,True,False,after=1)
para(f"Максимальне значення функції: {maximum:.4f}",WD_ALIGN_PARAGRAPH.LEFT,True,False,after=0)

# Single final conclusion.
doc.add_page_break()
heading("Висновок")
para("У лабораторній роботі реалізовано клас Calc для табулювання функції y = 16 / x² циклом while на включному діапазоні [−5, 5] із кроком 0,25. Умову Д303 виконано: крок задається конструктору, межі можна змінити методом setRange(from, to), а проміжний вивід керується методом setVerbose.")
para("Точку x = 0, у якій функція не визначена, пропущено. Обчислено 40 значень; мінімум дорівнює 0,6400, максимум — 256,0000. Під час роботи закріплено створення класів, використання циклу while, перевірку вхідних параметрів і пошук екстремумів.")

doc.core_properties.title="Звіт до лабораторної роботи № 3"
doc.core_properties.subject="Класи та табулювання функції мовою Dart"
doc.core_properties.author="Пелип Дмитро"
doc.save(OUT)
print(OUT)
print("values=",len(all_points),"min=",f"{minimum:.4f}","max=",f"{maximum:.4f}","bytes=",OUT.stat().st_size)
