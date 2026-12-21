// Лабораторна робота №3 — класи в Dart
// Пелип Дмитро, ІПЗз-31, варіант 9
//
// y = 16 / x^2, цикл while, діапазон [-5, 5].
// Додаткове завдання 1: мінімум і максимум.
// Додаткове завдання 2: Д303 — крок у конструкторі,
// діапазон за замовчуванням [-5, 5], метод setRange(from, to).

import 'calc3.dart';

void main() {
  final processor = Calc(step: 0.25);

  // За потреби діапазон можна змінити методом:
  // processor.setRange(-4.0, 4.0);

  processor.setVerbose(true);
  processor.runCalc();

  print('');
  print('Кількість обчислених значень: ${processor.valueCount}');
  print('Мінімальне значення функції: ${processor.minValue!.toStringAsFixed(4)}');
  print('Максимальне значення функції: ${processor.maxValue!.toStringAsFixed(4)}');
}
