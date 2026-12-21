/// Клас для табулювання y = 16 / x^2 (лабораторна робота №3, варіант 9).
///
/// Діапазон за замовчуванням: [-5, 5].
/// Крок передається через конструктор (умова Д303).
class Calc {
  Calc({required double step}) : step = _validateStep(step);

  static double _validateStep(double value) {
    if (!value.isFinite || value <= 0) {
      throw ArgumentError.value(value, 'step', 'Крок має бути додатним числом.');
    }
    return value;
  }

  bool verbose = false;
  final double step;

  double rangeFrom = -5.0;
  double rangeTo = 5.0;

  double? _minValue;
  double? _maxValue;
  int _valueCount = 0;

  double? get minValue => _minValue;
  double? get maxValue => _maxValue;
  int get valueCount => _valueCount;

  /// Вмикає або вимикає вивід проміжних обчислень.
  void setVerbose(bool value) {
    verbose = value;
  }

  /// Задає включні межі діапазону табулювання.
  void setRange(double from, double to) {
    if (!from.isFinite || !to.isFinite) {
      throw ArgumentError('Межі діапазону мають бути скінченними числами.');
    }
    if (from > to) {
      throw ArgumentError('Початок діапазону має бути не більшим за кінець.');
    }

    rangeFrom = from;
    rangeTo = to;
  }

  /// Табулює функцію та знаходить її мінімальне й максимальне значення.
  void runCalc() {
    _minValue = null;
    _maxValue = null;
    _valueCount = 0;

    var x = rangeFrom;
    while (x <= rangeTo) {
      if (x == 0.0) {
        if (verbose) {
          print('x = 0.00: функція не визначена, точку пропущено');
        }
        x += step;
        continue;
      }

      final y = _calc(x);
      if (verbose) {
        print('x = ${x.toStringAsFixed(2)}, y = ${y.toStringAsFixed(4)}');
      }

      if (_minValue == null || y < _minValue!) {
        _minValue = y;
      }
      if (_maxValue == null || y > _maxValue!) {
        _maxValue = y;
      }

      _valueCount++;
      x += step;
    }

    if (_valueCount == 0) {
      throw StateError('У заданому діапазоні немає точок, де функція визначена.');
    }
  }

  double _calc(double x) {
    return 16 / (x * x);
  }
}
