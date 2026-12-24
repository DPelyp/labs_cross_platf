from pathlib import Path
import sys
ROOT=Path(__file__).parent
sys.path.insert(0,str(ROOT/".pydeps"))
from PIL import Image,ImageDraw,ImageFont

OUT=ROOT/"Lab2_Report.pdf"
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
    d.text((LEFT,yy+16),"Лабораторна робота №2",font=font(20),fill="#555555")
    lab=f"Сторінка {n}"; tw=d.textbbox((0,0),lab,font=font(20))[2]
    d.text((W-RIGHT-tw,yy+16),lab,font=font(20),fill="#555555")

points=[]
for i in range(29):
    x=-1+0.25*i
    y=x*x+x-4
    points.append((f"{x:.2f}",f"{y:.4f}"))
total=sum(float(y) for _,y in points)
pages=[]

# Cover.
im,d=new_page()
center(d,"МІНІСТЕРСТВО ОСВІТИ І НАУКИ УКРАЇНИ",105,font(29,True))
center(d,"Луцький національний технічний університет",147,font(28))
center(d,"Кафедра інженерії програмного забезпечення",187,font(28))
center(d,"ЗВІТ",390,font(32,True))
center(d,"з лабораторної роботи № 2",435,font(29,True))
center(d,"з дисципліни «Кросплатформне програмування»",475,font(28))
block(d,"Тема: «Основи мови програмування Dart»",LEFT,555,WIDTH,font(28),gap=12,align="center")
for i,line in enumerate(["Виконав: студент гр. ІПЗз-31","Пелип Д. І."]):
    tw=d.textbbox((0,0),line,font=font(28))[2]
    d.text((W-RIGHT-tw,890+i*44),line,font=font(28),fill="black")
center(d,"Луцьк — 2026",1585,font(28))
pages.append(im)

# Goal, task, and implementation.
im,d=new_page(); y=100
y=block(d,"Мета роботи",LEFT,y,WIDTH,font(30,True),gap=10)+12
y=block(d,"Закріпити основи мови Dart: оголошення змінних, арифметичні обчислення, цикл for, форматований вивід і накопичення результату.",LEFT,y,WIDTH,font(28),gap=12)+20
y=block(d,"Індивідуальне завдання, варіант 9",LEFT,y,WIDTH,font(30,True),gap=10)+12
rows=[("Параметр","Значення"),("Функція","y = x² + x − 4"),("Діапазон аргументу","[−1, 6], включно"),("Крок табулювання","0,25"),("Цикл","for"),("Додаткове завдання","Сума значень функції")]
rowh=56; col=330
for i,(a,b) in enumerate(rows):
    yy=y+i*rowh
    d.rectangle((LEFT,yy,W-RIGHT,yy+rowh),fill="#E8EBF2" if i==0 else ("#F8F9FB" if i%2 else "white"),outline="#777777",width=1)
    d.line((LEFT+col,yy,LEFT+col,yy+rowh),fill="#777777",width=1)
    d.text((LEFT+10,yy+12),a,font=font(25,i==0),fill="black")
    block(d,b,LEFT+col+10,yy+12,WIDTH-col-20,font(25,i==0),gap=6)
y+=len(rows)*rowh+20
y=block(d,"Хід виконання",LEFT,y,WIDTH,font(30,True),gap=10)+8
paras=[
"Програму реалізовано у файлі lab2.dart. Початкове значення x дорівнює −1, кінцеве — 6, крок — 0,25. Цикл for перебирає аргументи, поки x не перевищить праву межу.",
"Для кожного x обчислюється y = x × x + x − 4. Пара значень виводиться з точністю до двох і чотирьох знаків після коми. Значення y додається до змінної sum.",
"Кількість точок: (6 − (−1)) / 0,25 + 1 = 29. На межах: y(−1) = −4, y(6) = 38."
]
for p in paras: y=block(d,p,LEFT,y,WIDTH,font(25),gap=8)+9
y=block(d,"Запуск: dart run lab2.dart",LEFT,y,WIDTH,font(25,True),gap=8)+12
block(d,"Репозиторій: github.com/DPelyp/labs_cross_platf",LEFT,y,WIDTH,font(23),gap=8)
footer(d,2); pages.append(im)

# Full output table.
im,d=new_page()
center(d,"Приклад виводу програми",105,font(31,True))
center(d,"Табулювання функції y = x² + x − 4",150,font(27))
top=225; rowh=42; c1=WIDTH//2
for i,(a,b) in enumerate([("x","y")]+points):
    yy=top+i*rowh
    d.rectangle((LEFT,yy,W-RIGHT,yy+rowh),fill="#E8EBF2" if i==0 else ("#F8F9FB" if i%2 else "white"),outline="#777777",width=1)
    d.line((LEFT+c1,yy,LEFT+c1,yy+rowh),fill="#777777",width=1)
    for x0,txt in ((LEFT,a),(LEFT+c1,b)):
        tw=d.textbbox((0,0),txt,font=font(24,i==0))[2]
        d.text((x0+(c1-tw)//2+8,yy+7),txt,font=font(24,i==0),fill="black")
y=top+(len(points)+1)*rowh+25
block(d,f"Сума значень функції: {total:.4f}",LEFT,y,WIDTH,font(28,True),gap=10)
footer(d,3); pages.append(im)

# Final conclusion.
im,d=new_page(); y=130
y=block(d,"Висновок",LEFT,y,WIDTH,font(31,True),gap=12)+22
y=block(d,"У лабораторній роботі створено Dart-програму для табулювання функції y = x² + x − 4 на відрізку [−1, 6] із кроком 0,25. Цикл for обчислює та виводить 29 значень функції.",LEFT,y,WIDTH,font(28),gap=12)+24
block(d,f"Додаткове завдання виконано: суму значень функції обчислено як {total:.4f}. Під час роботи закріплено використання змінних, арифметичних виразів, циклу for і форматованого виводу.",LEFT,y,WIDTH,font(28),gap=12)
footer(d,4); pages.append(im)

pages[0].save(OUT,"PDF",resolution=150,save_all=True,append_images=pages[1:])
print(OUT,"pages=",len(pages),"sum=",f"{total:.4f}","bytes=",OUT.stat().st_size)
