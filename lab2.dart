// Лабораторна робота №2 — основи мови Dart
// Пелип Дмитро, ІПЗз-31, варіант 9
//
// Функція: y = x^2 + x - 4
// Діапазон: [-1, 6], крок: 0.25
// Додаткове завдання: сума значень функції

void main() {
  const start = -1.0;
  const end = 6.0;
  const step = 0.25;

  var sum = 0.0;

  print('Лабораторна робота №2 — варіант 9');
  print("Пелип Дмитро, ІПЗз-31");
  print('Функція: y = x^2 + x - 4');
  print('Діапазон: [$start, $end], крок: $step');
  print('');
  print('x\t\ty');

  for (var x = start; x <= end; x += step) {
    final y = x * x + x - 4;
    print('${x.toStringAsFixed(2)}\t\t${y.toStringAsFixed(4)}');
    sum += y;
  }

  print('');
  print('Сума значень функції: ${sum.toStringAsFixed(4)}');
}
