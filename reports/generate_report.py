from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / "Lab6_Report.pdf"
W, H = 1275, 1650
M = 110
FONT = "C:/Windows/Fonts/arial.ttf"
BOLD = "C:/Windows/Fonts/arialbd.ttf"
NAVY = "#1E2A44"
BLUE = "#5367E8"
TEXT = "#20242C"
MUTED = "#667085"
LINE = "#D9DEEA"

def font(size, bold=False):
    return ImageFont.truetype(BOLD if bold else FONT, size)

def wrap(draw, text, f, max_width):
    words = text.split()
    out, line = [], ""
    for word in words:
        candidate = word if not line else line + " " + word
        if draw.textbbox((0, 0), candidate, font=f)[2] <= max_width:
            line = candidate
        else:
            if line: out.append(line)
            line = word
    if line: out.append(line)
    return out

def text_block(draw, text, x, y, max_width, f, fill=TEXT, gap=10):
    for line in wrap(draw, text, f, max_width):
        draw.text((x, y), line, font=f, fill=fill)
        y += f.size + gap
    return y

def page():
    im = Image.new("RGB", (W, H), "white")
    return im, ImageDraw.Draw(im)

def footer(draw, n, caption="Лабораторна робота №6"):
    y = H - 88
    draw.line((M, y, W-M, y), fill=LINE, width=2)
    draw.text((M, y+18), caption, font=font(18), fill=MUTED)
    draw.text((W-M-130, y+18), f"Сторінка {n}", font=font(18), fill=MUTED)

pages = []
# Cover page
im, d = page()
d.text((M, 300), "ЗВІТ З ЛАБОРАТОРНОЇ РОБОТИ", font=font(24, True), fill=BLUE)
d.line((M, 355, W-M, 355), fill=BLUE, width=4)
d.text((M, 510), "Лабораторна робота №6", font=font(58, True), fill=NAVY)
d.text((M, 600), "Базові віджети інтерфейсу Flutter", font=font(34), fill=BLUE)
d.line((M, 735, W-M, 735), fill=LINE, width=2)
for i, s in enumerate(["Виконав: Пелип Дмитро", "Група: ІПЗз-31", "Варіант: 9", "Середовище: Flutter, Dart, Android Studio"]):
    d.text((M+35, 800+i*58), s, font=font(27), fill=TEXT)
d.text((M, 1440), "2026", font=font(22), fill=MUTED)
footer(d, 1)
pages.append(im)

# Text/content page
im, d = page()
y = 105
d.text((M, y), "Мета та завдання роботи", font=font(37, True), fill=NAVY); y += 70
y = text_block(d, "Мета: закріпити навички побудови мобільного інтерфейсу у Flutter, створивши екрани авторизації, реєстрації та відновлення паролю й організувавши переходи між ними.", M, y, W-2*M, font(25), gap=8)+20
y = text_block(d, "Завдання: реалізувати форму входу з переходами до створення облікового запису та відновлення паролю; додати перевірку полів і демонстраційні повідомлення після надсилання форм.", M, y, W-2*M, font(25), gap=8)+24
d.text((M, y), "Структура застосунку", font=font(29, True), fill=NAVY); y += 48
rows = [
("Авторизація", "Логін, пароль із перемикачем видимості, кнопка входу, переходи до реєстрації та відновлення."),
("Реєстрація", "Ім’я користувача, логін, пароль, перевірка мінімальної довжини пароля."),
("Відновлення", "Поле логіна або email, дія відновлення та повернення до входу.")
]
for title, desc in rows:
    d.rounded_rectangle((M, y, W-M, y+100), radius=12, fill="#F4F6FB", outline=LINE, width=2)
    d.text((M+18, y+13), title, font=font(23, True), fill=BLUE)
    text_block(d, desc, M+185, y+14, W-2*M-205, font(20), gap=5)
    y += 115
y += 10
d.text((M, y), "Реалізація", font=font(29, True), fill=NAVY); y += 48
paras = [
"Точка входу — lib/main_lab6.dart. Кожен екран має окремий віджет стану, а спільну композицію сторінок формує _AuthPage. Використано Scaffold, SafeArea, SingleChildScrollView, Form, TextFormField, ElevatedButton, OutlinedButton і TextButton.",
"Переходи реалізовано через Navigator та MaterialPageRoute. Контролери текстових полів звільняються у dispose(). Обов’язкові поля перевіряються; пароль під час реєстрації має містити щонайменше 6 символів.",
"Після проходження локальної перевірки форми показують діалогове підтвердження. Серверна авторизація не підключена: дії мають демонстраційний характер."
]
for p in paras:
    y = text_block(d, p, M, y, W-2*M, font(21), gap=6)+13
d.rounded_rectangle((M, y, W-M, y+80), radius=10, fill="#F1F3FF")
text_block(d, "Запуск: flutter run -t lib/main_lab6.dart", M+18, y+20, W-2*M-36, font(22, True), fill=NAVY, gap=4)
y += 105
d.text((M, y), "Демонстрація:", font=font(20, True), fill=TEXT); y += 34
text_block(d, "appetize.io/app/b_ujj276trsqcv527mu5epjpzqqe", M, y, W-2*M, font(18), fill=BLUE, gap=4); y += 35
text_block(d, "github.com/DPelyp/labs_cross_platf", M, y, W-2*M, font(18), fill=BLUE, gap=4)
footer(d, 2)
pages.append(im)

# Screenshot pages
captions = [
("Екран авторизації", "Стартова сторінка з полями логіна та пароля, дією входу й переходами до суміжних форм.", "lab6_login.png"),
("Екран реєстрації", "Форма створення облікового запису: ім’я користувача, логін і пароль із перевіркою введення.", "lab6_signup.png"),
("Екран відновлення паролю", "Користувач вводить логін або адресу електронної пошти та надсилає демонстраційний запит.", "lab6_recovery.png")
]
for idx, (title, desc, filename) in enumerate(captions, start=3):
    im, d = page()
    d.text((M, 115), title, font=font(35, True), fill=NAVY)
    text_block(d, desc, M, 175, W-2*M, font(22), fill=MUTED, gap=6)
    screenshot = Image.open(ROOT / "assets" / filename).convert("RGB")
    maxw, maxh = 670, 1210
    scale = min(maxw/screenshot.width, maxh/screenshot.height)
    screenshot = screenshot.resize((round(screenshot.width*scale), round(screenshot.height*scale)), Image.Resampling.LANCZOS)
    x = (W-screenshot.width)//2
    y = 290
    im.paste(screenshot, (x, y))
    d = ImageDraw.Draw(im)
    d.rectangle((x, y, x+screenshot.width-1, y+screenshot.height-1), outline=LINE, width=2)
    footer(d, idx, f"Рисунок {idx-2} — {title.lower()}")
    pages.append(im)

# Conclusion page
im, d = page()
d.text((M, 115), "Висновок", font=font(39, True), fill=NAVY)
y = 195
conclusion = [
"У ході лабораторної роботи створено мобільний Flutter-застосунок із трьома пов’язаними екранами: авторизації, реєстрації та відновлення паролю.",
"Форми перевіряють обов’язкові дані, пароль під час реєстрації — на мінімальну довжину. Успішне надсилання демонструється діалоговим повідомленням.",
"Закріплено використання базових віджетів Flutter, керування станом форм, контролерами введення та навігацією між маршрутами. Застосунок запускається окремою точкою входу lib/main_lab6.dart."
]
for p in conclusion:
    y = text_block(d, p, M, y, W-2*M, font(26), gap=9)+22
d.text((M, y+25), "Посилання на результат", font=font(30, True), fill=NAVY)
y += 85
d.text((M, y), "Appetize", font=font(21, True), fill=TEXT); y += 34
y = text_block(d, "https://appetize.io/app/b_ujj276trsqcv527mu5epjpzqqe", M, y, W-2*M, font(19), fill=BLUE, gap=5)+28
d.text((M, y), "GitHub", font=font(21, True), fill=TEXT); y += 34
text_block(d, "https://github.com/DPelyp/labs_cross_platf", M, y, W-2*M, font(19), fill=BLUE, gap=5)
footer(d, 6)
pages.append(im)

pages[0].save(OUT, "PDF", resolution=150, save_all=True, append_images=pages[1:])
print(OUT)
print(f"pages={len(pages)} bytes={OUT.stat().st_size}")
