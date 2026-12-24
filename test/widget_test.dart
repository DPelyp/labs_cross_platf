import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';

import 'package:lab1/main_lab5.dart';

void main() {
  testWidgets('Лабораторна 5 показує піксельну цифру 2', (
    WidgetTester tester,
  ) async {
    await tester.pumpWidget(const MyApp());

    expect(find.byType(PixelDigitPage), findsOneWidget);
    expect(find.text('Лабораторна робота №5 — цифра 2'), findsOneWidget);

    // Цифра 2 складається з 11 зафарбованих пікселів.
    expect(find.byType(Container), findsNWidgets(11));
    expect(
      find.text('You have pushed the button this many times:'),
      findsNothing,
    );
  });
}
