import 'package:flutter/material.dart';

void main() {
  runApp(const MyApp());
}

const double _pixelSize = 75;
const Color _pixelColor = Colors.red;
const Color _borderColor = Colors.black;
const double _borderWidth = 4;
const double _borderRadius = 15;

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Лабораторна робота №5',
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: _pixelColor),
        useMaterial3: true,
      ),
      home: const PixelDigitPage(),
    );
  }
}

class PixelDigitPage extends StatelessWidget {
  const PixelDigitPage({super.key});

  static const List<List<bool>> _digitTwo = [
    [true, true, true],
    [false, false, true],
    [true, true, true],
    [true, false, false],
    [true, true, true],
  ];

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Лабораторна робота №5 — цифра 2'),
      ),
      body: Column(
        children: [
          Expanded(
            child: Center(
              child: Column(
                mainAxisSize: MainAxisSize.min,
                children: _digitTwo.map(_buildPixelRow).toList(),
              ),
            ),
          ),
        ],
      ),
    );
  }

  Widget _buildPixelRow(List<bool> row) {
    return Row(
      mainAxisSize: MainAxisSize.min,
      children: row.map(_buildPixel).toList(),
    );
  }

  Widget _buildPixel(bool isFilled) {
    if (!isFilled) {
      return const SizedBox(
        width: _pixelSize,
        height: _pixelSize,
      );
    }

    return Container(
      width: _pixelSize,
      height: _pixelSize,
      decoration: BoxDecoration(
        color: _pixelColor,
        borderRadius: const BorderRadius.all(
          Radius.circular(_borderRadius),
        ),
        border: Border.all(
          color: _borderColor,
          width: _borderWidth,
        ),
      ),
    );
  }
}
