from pathlib import Path
import sys
ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT / ".pydeps"))
from PIL import Image, ImageDraw, ImageFont

OUT = ROOT / "Lab4_Report.pdf"
W, H = 1240, 1754
LEFT, RIGHT = 177, 88
WIDTH = W - LEFT - RIGHT
REG, BOLD = "C:/Windows/Fonts/times.ttf", "C:/Windows/Fonts/timesbd.ttf"

def f(size=28, bold=False): return ImageFont.truetype(BOLD if bold else REG, size)
def new():
    im = Image.new("RGB", (W,H), "white")
    return im, ImageDraw.Draw(im)
def wrap(d, text, ft, maxw):
    lines, line = [], ""
    for word in text.split():
        test = word if not line else line + " " + word
        if d.textbbox((0,0), test, font=ft)[2] <= maxw: line = test
        else:
            if line: lines.append(line)
            line = word
    if line: lines.append(line)
    return lines
def block(d, text, x, y, maxw, ft, gap=12, align="left", bold=False):
    for line in wrap(d, text, ft, maxw):
        tw = d.textbbox((0,0), line, font=ft)[2]
        xx = x if align == "left" else x+(maxw-tw)//2 if align == "center" else x+maxw-tw
        d.text((xx,y), line, font=ft, fill="black")
        y += ft.size + gap
    return y
def center(d, text, y, ft):
    tw = d.textbbox((0,0), text, font=ft)[2]
    d.text(((W-tw)//2,y), text, font=ft, fill="black")

changes = [
"Кольорову схему змінено на зелену, Colors.green.",
"Увімкнено Material 3.",
"Задано персоналізований заголовок ІПЗз-31: Dmytro's first Flutter App.",
"Заголовок AppBar вирівняно по центру.",
"Для AppBar використано колір primaryContainer.",
"Для фону сторінки використано колір surface поточної теми.",
"Лічильник показано перед поясненням і виділено великим напівжирним шрифтом.",
"Метод _incrementCounter збільшує значення на 2 за натискання.",
"Додано розширену кнопку з Icons.person і написом «Додати 2».",
"Для кнопки встановлено зелений основний колір теми.",
]
pages=[]

# Title page matching the academic reference.
im,d=new()
center(d,"МІНІСТЕРСТВО ОСВІТИ І НАУКИ УКРАЇНИ",105,f(29,True))
center(d,"Луцький національний технічний університет",147,f(28))
center(d,"Кафедра інженерії програмного забезпечення",187,f(28))
center(d,"ЗВІТ",390,f(32,True))
center(d,"з лабораторної роботи № 4",435,f(29,True))
center(d,"з дисципліни «Кросплатформне програмування»",475,f(28))
block(d,"Тема: «Дослідження основних концепцій SDK Flutter»",LEFT,555,WIDTH,f(28),align="center")
for i,line in enumerate(("Виконав: студент гр. ІПЗз-31","Пелип Д. І.")):
    tw=d.textbbox((0,0),line,font=f(28))[2]
    d.text((W-RIGHT-tw,890+i*44),line,font=f(28),fill="black")
center(d,"Луцьк — 2026",1585,f(28))
pages.append(im)

# Assignment and changes 1–5.
im,d=new(); y=95
y=block(d,"Мета роботи",LEFT,y,WIDTH,f(30,True),gap=10)+8
y=block(d,"Створити простий desktop-застосунок на Flutter і внести десять довільних змін, пронумерувавши кожну та пояснивши її коментарем у коді.",LEFT,y,WIDTH,f(26),gap=10)+12
y=block(d,"Індивідуальне завдання, варіант 9",LEFT,y,WIDTH,f(30,True),gap=10)+8
rows=[("Параметр","Значення"),("Платформа","Windows desktop"),("Колір теми","Зелений, Colors.green"),("Лічильник","+2 за натискання"),("Іконка","Icons.person")]
rowh=52; col=300
for i,(a,b) in enumerate(rows):
    yy=y+i*rowh
    d.rectangle((LEFT,yy,W-RIGHT,yy+rowh),fill="#E8EBF2" if i==0 else ("#F8F9FB" if i%2 else "white"),outline="#777777",width=1)
    d.line((LEFT+col,yy,LEFT+col,yy+rowh),fill="#777777",width=1)
    d.text((LEFT+10,yy+10),a,font=f(23,i==0),fill="black")
    block(d,b,LEFT+col+10,yy+10,WIDTH-col-20,f(23,i==0),gap=4)
y += len(rows)*rowh + 24
y=block(d,"Десять змін у коді",LEFT,y,WIDTH,f(29,True),gap=10)+8
for n,desc in enumerate(changes[:5],1):
    y=block(d,f"{n}. {desc}",LEFT,y,WIDTH,f(24),gap=6)+9
pages.append(im)

# Changes 6–10, implementation and launch.
im,d=new(); y=100
y=block(d,"Десять змін у коді — продовження",LEFT,y,WIDTH,f(30,True),gap=10)+15
for n,desc in enumerate(changes[5:],6):
    y=block(d,f"{n}. {desc}",LEFT,y,WIDTH,f(25),gap=7)+13
y=block(d,"Хід виконання",LEFT,y,WIDTH,f(30,True),gap=10)+12
for text in [
"Застосунок реалізовано у файлі lib/main_lab4.dart. Кореневий віджет MyApp створює MaterialApp із темою Material 3 та передає сторінці заголовок.",
"Стан лічильника зберігається у StatefulWidget, а зміна значення виконується через setState. Усі десять змін позначено коментарями // 1 … // 10 безпосередньо у файлі.",
"Запуск desktop-версії з кореня проєкту: flutter run -d windows -t lib/main_lab4.dart",
"Після запуску відображаються зелена тема, персоналізований заголовок, значення лічильника й зелена кнопка «Додати 2» з іконкою людини.",
"Посилання на GitHub: https://github.com/DPelyp/labs_cross_platf",
]:
    y=block(d,text,LEFT,y,WIDTH,f(24),gap=7)+12
pages.append(im)

# Worked execution example.
im,d=new(); y=120
y=block(d,"Приклад виконання",LEFT,y,WIDTH,f(31,True),gap=14)+24
y=block(d,"Після запуску лічильник має початкове значення 0. Натискання кнопки «Додати 2» викликає _incrementCounter() і додає 2 до стану віджета.",LEFT,y,WIDTH,f(27),gap=12)+28
for line in [
    "Початкове значення: 0",
    "Натискання кнопки «Додати 2»",
    "Значення після натискання: 2",
    "Повторне натискання кнопки «Додати 2»",
    "Значення після другого натискання: 4",
]:
    y=block(d,line,LEFT+30,y,WIDTH-30,f(26),gap=10)+16
pages.append(im)

# Screenshot placeholder pages with descriptions for manual insertion.
screenshot_pages = [
    (
        "Скріншот 1 — початковий стан",
        "Після відкриття застосунку лічильник має значення 0. На екрані видно зелену верхню панель, персоналізований заголовок та кнопку «Додати 2».",
        "Рисунок 1 — Початковий екран застосунку з лічильником 0",
        "ВСТАВИТИ СКРІНШОТ 1 СЮДИ",
        "Рекомендований файл: lab4_counter_0.png",
    ),
    (
        "Скріншот 2 — результат роботи лічильника",
        "Після двох натискань кнопки «Додати 2» значення лічильника змінюється з 0 на 4. Знімок підтверджує крок збільшення +2.",
        "Рисунок 2 — Екран застосунку після двох натискань, лічильник 4",
        "ВСТАВИТИ СКРІНШОТ 2 СЮДИ",
        "Рекомендований файл: lab4_counter_4.png",
    ),
]
for title, description, caption, prompt, filename in screenshot_pages:
    im,d=new(); y=115
    y=block(d,title,LEFT,y,WIDTH,f(30,True),gap=10)+18
    y=block(d,description,LEFT,y,WIDTH,f(25),gap=10)+24
    box=(LEFT+60,y,W-RIGHT-60,y+970)
    d.rectangle(box,fill="#F4F7F3",outline="#7A8B7A",width=3)
    prompt_ft=f(27,True)
    for line in wrap(d,prompt,prompt_ft,box[2]-box[0]-50):
        tw=d.textbbox((0,0),line,font=prompt_ft)[2]
        d.text(((W-tw)//2,(box[1]+box[3])//2-30),line,font=prompt_ft,fill="#667366")
    file_ft=f(21)
    tw=d.textbbox((0,0),filename,font=file_ft)[2]
    d.text(((W-tw)//2,(box[1]+box[3])//2+20),filename,font=file_ft,fill="#667366")
    block(d,caption,LEFT,box[3]+22,WIDTH,f(23),gap=8,align="center")
    pages.append(im)

# QR code page.
im,d=new(); y=150
center(d,"QR-код репозиторію",y,f(31,True))
block(d,"Відскануйте код камерою телефона, щоб відкрити GitHub-репозиторій із кодом лабораторних робіт.",LEFT,y+70,WIDTH,f(26),gap=12,align="center")
qr=Image.open(ROOT/"assets"/"lab4_github_qr.png").convert("RGB").resize((500,500),Image.Resampling.NEAREST)
im.paste(qr,((W-500)//2,450))
block(d,"https://github.com/DPelyp/labs_cross_platf",LEFT,1000,WIDTH,f(24),gap=10,align="center")
pages.append(im)

# Conclusion appears only once and at the end.
im,d=new(); y=130
y=block(d,"Висновок",LEFT,y,WIDTH,f(31,True),gap=12)+22
block(d,"У лабораторній роботі створено Flutter-застосунок і внесено десять пронумерованих змін із коментарями. Жовту палітру замінено зеленою, а лічильник збільшується на 2 за натискання. Приклад підтверджує зміну значення з 0 на 2 і далі на 4. APK зібрано з точки входу lib/main_lab4.dart.",LEFT,y,WIDTH,f(28),gap=13)
pages.append(im)

pages[0].save(OUT,"PDF",resolution=150,save_all=True,append_images=pages[1:])
print(OUT,"pages=",len(pages),"bytes=",OUT.stat().st_size)
