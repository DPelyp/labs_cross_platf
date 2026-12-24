from pathlib import Path
import sys

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT / ".pydeps"))
from PIL import Image, ImageDraw, ImageFont

OUT = ROOT / "Lab1_Report.pdf"
W, H = 1240, 1754
LEFT, RIGHT = 177, 88
WIDTH = W - LEFT - RIGHT
REG = "C:/Windows/Fonts/times.ttf"
BOLD = "C:/Windows/Fonts/timesbd.ttf"

def f(size=28, bold=False):
    return ImageFont.truetype(BOLD if bold else REG, size)

def new_page():
    im = Image.new("RGB", (W, H), "white")
    return im, ImageDraw.Draw(im)

def lines_for(draw, text, font, max_width):
    words = text.split()
    lines, line = [], ""
    for word in words:
        test = word if not line else line + " " + word
        if draw.textbbox((0, 0), test, font=font)[2] <= max_width:
            line = test
        else:
            if line: lines.append(line)
            line = word
    if line: lines.append(line)
    return lines

def block(draw, text, x, y, max_width, font, gap=12, align="left", fill="black"):
    for line in lines_for(draw, text, font, max_width):
        tw = draw.textbbox((0, 0), line, font=font)[2]
        xx = x if align == "left" else x + (max_width - tw) // 2 if align == "center" else x + max_width - tw
        draw.text((xx, y), line, font=font, fill=fill)
        y += font.size + gap
    return y

def center(draw, text, y, font, fill="black"):
    box = draw.textbbox((0, 0), text, font=font)
    draw.text(((W-(box[2]-box[0]))//2, y), text, font=font, fill=fill)
    return y + font.size

def footer(draw, n):
    yy = H - 105
    draw.line((LEFT, yy, W-RIGHT, yy), fill="#999999", width=2)
    draw.text((LEFT, yy+16), "Лабораторна робота №1", font=f(20), fill="#555555")
    label = f"Сторінка {n}"
    tw = draw.textbbox((0,0),label,font=f(20))[2]
    draw.text((W-RIGHT-tw, yy+16),label,font=f(20),fill="#555555")

pages=[]

# Academic title page.
im,d=new_page()
center(d,"МІНІСТЕРСТВО ОСВІТИ І НАУКИ УКРАЇНИ",105,f(29,True))
center(d,"Луцький національний технічний університет",147,f(28))
center(d,"Кафедра інженерії програмного забезпечення",187,f(28))
center(d,"ЗВІТ",390,f(32,True))
center(d,"з лабораторної роботи № 1",435,f(29,True))
center(d,"з дисципліни «Кросплатформне програмування»",475,f(28))
topic="Тема: «Підготовка середовища Flutter та створення першого застосунку»"
block(d,topic,LEFT,555,WIDTH,f(28),gap=12,align="center")
for i,line in enumerate(["Виконав: студент гр. ІПЗз-31","Пелип Д. І."]):
    tw=d.textbbox((0,0),line,font=f(28))[2]
    d.text((W-RIGHT-tw,890+i*44),line,font=f(28),fill="black")
center(d,"Луцьк — 2026",1585,f(28))
pages.append(im)

# Objective, variant, implementation.
im,d=new_page(); y=100
y=block(d,"Мета роботи",LEFT,y,WIDTH,f(30,True),gap=10)+14
y=block(d,"Підготувати середовище розробки Flutter, створити простий мобільний застосунок, запустити його на Android-емуляторі та зібрати APK.",LEFT,y,WIDTH,f(28),gap=12)+20
y=block(d,"Індивідуальне завдання, варіант 9",LEFT,y,WIDTH,f(30,True),gap=10)+14
rows=[
("Параметр","Значення"),
("Колір теми","Жовтий (Colors.yellow)"),
("Крок лічильника","+2 за одне натискання"),
("Іконка кнопки","Icons.person"),
("Заголовок","ІПЗз-31: Dmytro's first Flutter App")
]
rowh=58
col1=300
for ri,(a,b) in enumerate(rows):
    fill="#E8EBF2" if ri==0 else ("#F8F9FB" if ri%2==1 else "white")
    d.rectangle((LEFT,y,W-RIGHT,y+rowh),fill=fill,outline="#777777",width=1)
    d.line((LEFT+col1,y,LEFT+col1,y+rowh),fill="#777777",width=1)
    d.text((LEFT+12,y+13),a,font=f(26,ri==0),fill="black")
    d.text((LEFT+col1+12,y+13),b,font=f(26,ri==0),fill="black")
    y += rowh
y+=24
y=block(d,"Хід виконання",LEFT,y,WIDTH,f(30,True),gap=10)+10
paras=[
"Для роботи створено окрему точку входу lib/main_lab1.dart. Кореневий віджет Lab1App запускає MaterialApp, задає назву застосунку та формує кольорову схему з жовтим початковим кольором.",
"Екран Lab1HomePage побудований на основі Scaffold. У верхній панелі показано персоналізований заголовок. У центрі розміщено пояснювальний текст і лічильник, унизу праворуч — FloatingActionButton з іконкою людини.",
"Лічильник зберігається у стані віджета як ціле число. Метод _incrementCounter() викликає setState та додає до значення 2. Після одного натискання початкове значення 0 змінюється на 2.",
"У реалізації використано MaterialApp, ThemeData, ColorScheme.fromSeed, StatefulWidget, setState, Scaffold, AppBar, Center, Column, Text і FloatingActionButton."
]
for p in paras:
    y=block(d,p,LEFT,y,WIDTH,f(25),gap=9)+12
footer(d,2); pages.append(im)

# Run and links.
im,d=new_page(); y=120
y=block(d,"Запуск і збирання застосунку",LEFT,y,WIDTH,f(31,True),gap=12)+22
y=block(d,"Запуск лабораторної роботи №1 на Android-емуляторі з кореневої папки проєкту:",LEFT,y,WIDTH,f(28),gap=12)+10
y=block(d,"flutter run -t lib/main_lab1.dart",LEFT+25,y,WIDTH-25,f(28),gap=12)+25
y=block(d,"Release APK збирається командою:",LEFT,y,WIDTH,f(28),gap=12)+10
y=block(d,"flutter build apk --release -t lib/main_lab1.dart",LEFT+25,y,WIDTH-25,f(28),gap=12)+12
y=block(d,"Файл результату створюється за шляхом:",LEFT,y,WIDTH,f(28),gap=12)+8
y=block(d,"build/app/outputs/flutter-apk/app-release.apk",LEFT+25,y,WIDTH-25,f(27),gap=12)+25
y=block(d,"Результат",LEFT,y,WIDTH,f(30,True),gap=12)+12
y=block(d,"Після запуску відображаються персоналізований заголовок, пояснювальний текст, лічильник і кнопка з іконкою людини. Одне натискання збільшує значення на 2.",LEFT,y,WIDTH,f(28),gap=12)+30
y=block(d,"Демонстрація у Appetize",LEFT,y,WIDTH,f(30,True),gap=10)+8
y=block(d,"https://appetize.io/app/b_ujj276trsqcv527mu5epjpzqqe",LEFT,y,WIDTH,f(23),gap=10)+24
y=block(d,"Репозиторій GitHub",LEFT,y,WIDTH,f(30,True),gap=10)+8
block(d,"https://github.com/DPelyp/labs_cross_platf",LEFT,y,WIDTH,f(23),gap=10)
footer(d,3); pages.append(im)

# App screenshot.
im,d=new_page()
center(d,"Результат запуску застосунку",105,f(31,True))
block(d,"Після одного натискання кнопки лічильник збільшився з 0 до 2.",LEFT,158,WIDTH,f(26),gap=10,align="center")
shot=Image.open(ROOT/"assets"/"lab1_counter.png").convert("RGB")
maxh=1180
scale=min(630/shot.width,maxh/shot.height)
shot=shot.resize((round(shot.width*scale),round(shot.height*scale)),Image.Resampling.LANCZOS)
sx=(W-shot.width)//2; sy=260
im.paste(shot,(sx,sy))
d.rectangle((sx,sy,sx+shot.width-1,sy+shot.height-1),outline="#B8BEC9",width=2)
center(d,"Рисунок 1 — Головний екран після одного натискання",sy+shot.height+20,f(22))
footer(d,4); pages.append(im)

# QR code.
im,d=new_page()
center(d,"QR-код для запуску застосунку",130,f(31,True))
qr=Image.open(ROOT/"assets"/"lab1_appetize_qr.png").convert("RGB").resize((570,570),Image.Resampling.NEAREST)
qx=(W-570)//2; qy=390
im.paste(qr,(qx,qy))
block(d,"Відскануйте код камерою телефона, щоб відкрити застосунок в Appetize.",LEFT,1010,WIDTH,f(28),gap=12,align="center")
block(d,"https://appetize.io/app/b_ujj276trsqcv527mu5epjpzqqe",LEFT,1120,WIDTH,f(23),gap=10,align="center")
footer(d,5); pages.append(im)

# Conclusion at the very end.
im,d=new_page(); y=130
y=block(d,"Висновок",LEFT,y,WIDTH,f(31,True),gap=12)+22
y=block(d,"Під час лабораторної роботи підготовлено Flutter-застосунок і запущено його на Android-емуляторі. Для варіанта 9 налаштовано жовту кольорову схему, персоналізований заголовок та кнопку з іконкою людини.",LEFT,y,WIDTH,f(28),gap=12)+22
y=block(d,"Реалізовано лічильник, значення якого збільшується на 2 після кожного натискання. Після першого натискання на екрані відображається значення 2.",LEFT,y,WIDTH,f(28),gap=12)+22
block(d,"Закріплено використання базових віджетів Flutter, керування станом за допомогою setState, запуск окремої точки входу lib/main_lab1.dart і збирання APK. QR-код та посилання дають змогу відкрити вебдемонстрацію застосунку.",LEFT,y,WIDTH,f(28),gap=12)
footer(d,6); pages.append(im)

pages[0].save(OUT,"PDF",resolution=150,save_all=True,append_images=pages[1:])
print(OUT)
print("pages=",len(pages),"bytes=",OUT.stat().st_size)
