import 'package:flutter/material.dart';

void main() {
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Flutter Demo',
      theme: ThemeData(
        // 1. Замінено жовтий seed color на зелений, щоб тема помітно відрізнялась.
        colorScheme: ColorScheme.fromSeed(seedColor: Colors.green),
        // 2. Увімкнено Material 3.
        useMaterial3: true,
      ),
      // 3. Задано персоналізований заголовок із лабораторної №1.
      home: const MyHomePage(
        title: "ІПЗз-31: Dmytro's first Flutter App",
      ),
    );
  }
}

class MyHomePage extends StatefulWidget {
  const MyHomePage({super.key, required this.title});

  final String title;

  @override
  State<MyHomePage> createState() => _MyHomePageState();
}

class _MyHomePageState extends State<MyHomePage> {
  int _counter = 0;

  void _incrementCounter() {
    setState(() {
      // 8. Лічильник збільшується на 2 згідно з варіантом 9.
      _counter += 2;
    });
  }

  @override
  Widget build(BuildContext context) {
    final colors = Theme.of(context).colorScheme;

    return Scaffold(
      // 6. Для основної області задано колір поверхні поточної теми.
      backgroundColor: colors.surface,
      appBar: AppBar(
        // 4. Заголовок AppBar вирівняно по центру.
        centerTitle: true,
        // 5. Для панелі використано контейнерний колір теми.
        backgroundColor: colors.primaryContainer,
        title: Text(widget.title),
      ),
      body: Center(
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: <Widget>[
            // 7. Лічильник показано перед пояснювальним текстом і великим шрифтом.
            Text(
              '$_counter',
              style: Theme.of(context).textTheme.displayLarge?.copyWith(
                    fontWeight: FontWeight.bold,
                  ),
            ),
            const SizedBox(height: 12),
            const Text('Натискань на кнопку (крок лічильника — 2)'),
          ],
        ),
      ),
      // 9. Круглу кнопку замінено на розширену кнопку з іконкою та підписом.
      floatingActionButton: FloatingActionButton.extended(
        onPressed: _incrementCounter,
        tooltip: 'Збільшити лічильник на 2',
        // 10. Для кнопки задано зелений колір теми, щоб його було видно на екрані.
        backgroundColor: colors.primary,
        icon: const Icon(Icons.person),
        label: const Text('Додати 2'),
      ),
    );
  }
}
