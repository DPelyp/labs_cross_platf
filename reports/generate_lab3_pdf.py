from pathlib import Path
import sys
ROOT=Path(__file__).parent
sys.path.insert(0,str(ROOT/".pydeps"))
from PIL import Image,ImageDraw,ImageFont

OUT=ROOT/"Lab3_Report.pdf"
W,H=1240,1754
LEFT,RIGHT=177,88
WIDTH=W-LEFT-RIGHT
REG="C:/Windows/Fonts/times.ttf"
BOLD="C:/Windows/Fonts/timesbd.ttf"
def font(size=28,bold=False): return ImageFont.truetype(BOLD if bold else REG,size)
def new_page():
    im=Image.new("RGB",(W,H),"white")
    return im,ImageDraw.Draw(im)
def wrap(d,text,ft,maxw):
    words=text.split(); lines=[]; line=""
    for word in words:
        test=word if not line else line+" "+word
        if d.textbbox((0,0),test,font=ft)[2] <= maxw: line=test
        else:
            if line: lines.append(line)
            line=word
    if line: lines.append(line)
    return lines
def block(d,text,x,y,maxw,ft,gap=12,align="left",fill="black"):
    for line in wrap(d,text,ft,maxw):
        tw=d.textbbox((0,0),line,font=ft)[2]
        xx=x if align=="left" else x+(maxw-tw)//2 if align=="center" else x+maxw-tw
        d.text((xx,y),line,font=ft,fill=fill)
        y+=ft.size+gap
    return y
def center(d,text,y,ft):
    box=d.textbbox((0,0),text,font=ft)
    d.text(((W-(box[2]-box[0]))//2,y),text,font=ft,fill="black")
def footer(d,n):
    yy=H-105
    d.line((LEFT,yy,W-RIGHT,yy),fill="#999999",width=2)
    d.text((LEFT,yy+16),"Лабораторна робота №3",font=font(20),fill="#555555")

points=[]
x=-5.0
while x<=5.0:
    if x!=0.0: points.append((f"{x:.2f}",f"{16/(x*x):.4f}"))
    x+=0.25
minimum=min(float(y) for _,y in points)
maximum=max(float(y) for _,y in points)
pages=[]

# Academic title page.
im,d=new_page()
center(d,"МІНІСТЕРСТВО ОСВІТИ І НАУКИ УКРАЇНИ",105,font(29,True))
center(d,"Луцький національний технічний університет",147,font(28))
center(d,"Кафедра інженерії програмного забезпечення",187,font(28))
center(d,"ЗВІТ",390,font(32,True))
center(d,"з лабораторної роботи № 3",435,font(29,True))
center(d,"з дисципліни «Кросплатформне програмування»",475,font(28))
block(d,"Тема: «Класи та табулювання функції мовою Dart»",LEFT,555,WIDTH,font(28),gap=12,align="center")
for i,line in enumerate(("Виконав: студент гр. ІПЗз-31","Пелип Д. І.")):
    tw=d.textbbox((0,0),line,font=font(28))[2]
    d.text((W-RIGHT-tw,890+i*44),line,font=font(28),fill="black")
center(d,"Луцьк — 2026",1585,font(28))
pages.append(im)

# Objective and variant.
im,d=new_page(); y=100
y=block(d,"Мета роботи",LEFT,y,WIDTH,font(30,True),gap=10)+12
y=block(d,"Реалізувати табулювання функції в окремому класі мовою Dart, використати цикл while, налаштування об’єкта та знайти мінімальне й максимальне значення.",LEFT,y,WIDTH,font(28),gap=12)+20
y=block(d,"Індивідуальне завдання, варіант 9",LEFT,y,WIDTH,font(30,True),gap=10)+12
rows=[
("Параметр","Значення"),
("Функція","y = 16 / x²"),
("Цикл табулювання","while"),
("Діапазон","[−5, 5], включно"),
("Крок","0,25, задається в конструкторі"),
("Додаткове завдання 1","Знайти мінімум і максимум"),
("Додаткове завдання 2","Д303"),
("Зміна меж","setRange(from, to)")
]
rowh=54; col=330
for i,(a,b) in enumerate(rows):
    yy=y+i*rowh
    d.rectangle((LEFT,yy,W-RIGHT,yy+rowh),fill="#E8EBF2" if i==0 else ("#F8F9FB" if i%2 else "white"),outline="#777777",width=1)
    d.line((LEFT+col,yy,LEFT+col,yy+rowh),fill="#777777",width=1)
    d.text((LEFT+10,yy+11),a,font=font(24,i==0),fill="black")
    block(d,b,LEFT+col+10,yy+11,WIDTH-col-20,font(24,i==0),gap=6)
footer(d,2); pages.append(im)

# Implementation, D303, and run steps.
im,d=new_page(); y=105
y=block(d,"Хід виконання",LEFT,y,WIDTH,font(31,True),gap=10)+15
paras=[
"Клас Calc у файлі calc3.dart інкапсулює налаштування та обчислення функції. Файл lab3.dart є точкою входу програми.",
"Крок 0,25 передається конструктору. За умовою Д303 діапазон за замовчуванням дорівнює [−5, 5], а метод setRange(from, to) дає змогу змінити включні межі. Метод setVerbose вмикає або вимикає виведення проміжних значень.",
"Метод runCalc() проходить аргументи циклом while. Значення x збільшується на крок після кожної ітерації. Функція y = 16 / x² не визначена при x = 0, тому цю точку пропускають.",
"У діапазоні є 41 позиція: від −5 до 5 включно з кроком 0,25. Після пропуску x = 0 обчислюються 40 значень. Програма оновлює мінімум, максимум і лічильник для кожного визначеного значення.",
"Мінімум 0,6400 досягається при x = −5 та x = 5. Максимум 256,0000 отримано при x = −0,25 та x = 0,25."
]
for p in paras: y=block(d,p,LEFT,y,WIDTH,font(25),gap=9)+14
y=block(d,"Запуск",LEFT,y,WIDTH,font(30,True),gap=10)+8
y=block(d,"dart run lab3.dart",LEFT,y,WIDTH,font(27,True),gap=10)+15
block(d,"Репозиторій: github.com/DPelyp/labs_cross_platf",LEFT,y,WIDTH,font(23),gap=10)
footer(d,3); pages.append(im)

def output_page(page_no,title,values,with_skip=False,with_stats=False):
    im,d=new_page()
    center(d,title,105,font(30,True))
    center(d,"Табулювання y = 16 / x²",150,font(27))
    top=225; rowh=51; col=WIDTH//2
    rows=[("x","y")]+values
    for i,(a,b) in enumerate(rows):
        yy=top+i*rowh
        d.rectangle((LEFT,yy,W-RIGHT,yy+rowh),fill="#E8EBF2" if i==0 else ("#F8F9FB" if i%2 else "white"),outline="#777777",width=1)
        d.line((LEFT+col,yy,LEFT+col,yy+rowh),fill="#777777",width=1)
        for x0,val in ((LEFT,a),(LEFT+col,b)):
            tw=d.textbbox((0,0),val,font=font(25,i==0))[2]
            d.text((x0+(col-tw)//2+8,yy+8),val,font=font(25,i==0),fill="black")
    y=top+len(rows)*rowh+14
    if with_skip:
        y=block(d,"x = 0,00: функція не визначена, точку пропущено.",LEFT,y,WIDTH,font(24),gap=8)
    if with_stats:
        y+=8
        for line in (f"Кількість обчислених значень: {len(points)}",f"Мінімальне значення функції: {minimum:.4f}",f"Максимальне значення функції: {maximum:.4f}"):
            y=block(d,line,LEFT,y,WIDTH,font(25,True),gap=5)
    footer(d,page_no); pages.append(im)

output_page(4,"Приклад виводу: x від −5 до −0,25",points[:20],with_skip=True)
output_page(5,"Продовження виводу: x від 0,25 до 5",points[20:],with_stats=True)

# Final conclusion.
im,d=new_page(); y=130
y=block(d,"Висновок",LEFT,y,WIDTH,font(31,True),gap=12)+22
y=block(d,"У лабораторній роботі реалізовано клас Calc для табулювання функції y = 16 / x² циклом while на включному діапазоні [−5, 5] із кроком 0,25. Умову Д303 виконано: крок задається конструктору, межі можна змінити методом setRange(from, to), а проміжний вивід керується методом setVerbose.",LEFT,y,WIDTH,font(28),gap=12)+24
block(d,"Точку x = 0, у якій функція не визначена, пропущено. Обчислено 40 значень; мінімум становить 0,6400, максимум — 256,0000. Під час роботи закріплено створення класів, використання циклу while, перевірку параметрів та пошук екстремумів.",LEFT,y,WIDTH,font(28),gap=12)
footer(d,6); pages.append(im)

pages[0].save(OUT,"PDF",resolution=150,save_all=True,append_images=pages[1:])
print(OUT,"pages=",len(pages),"values=",len(points),"min=",f"{minimum:.4f}","max=",f"{maximum:.4f}","bytes=",OUT.stat().st_size)
