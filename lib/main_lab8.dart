import 'package:flutter/material.dart';

void main() {
  runApp(const Lab8App());
}

const Color primaryColor = Color(0xFF5367E8);
const Color backgroundColor = Color(0xFFF5F6FA);

class Lab8App extends StatelessWidget {
  const Lab8App({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Лабораторна робота №8',
      debugShowCheckedModeBanner: false,

      // Централізоване оформлення застосунку
      theme: ThemeData(
        useMaterial3: true,
        colorScheme: ColorScheme.fromSeed(
          seedColor: primaryColor,
          brightness: Brightness.light,
        ),
        scaffoldBackgroundColor: backgroundColor,

        appBarTheme: const AppBarTheme(
          backgroundColor: backgroundColor,
          elevation: 0,
          centerTitle: true,
        ),

        textTheme: const TextTheme(
          headlineMedium: TextStyle(
            fontSize: 27,
            fontWeight: FontWeight.bold,
            color: Color(0xFF20243A),
          ),
          bodyLarge: TextStyle(
            fontSize: 15,
            color: Color(0xFF777D91),
          ),
        ),

        inputDecorationTheme: InputDecorationTheme(
          filled: true,
          fillColor: Colors.white,
          contentPadding: const EdgeInsets.symmetric(
            horizontal: 18,
            vertical: 18,
          ),
          border: OutlineInputBorder(
            borderRadius: BorderRadius.circular(15),
            borderSide: const BorderSide(color: Color(0xFFE2E5EF)),
          ),
          enabledBorder: OutlineInputBorder(
            borderRadius: BorderRadius.circular(15),
            borderSide: const BorderSide(color: Color(0xFFE2E5EF)),
          ),
          focusedBorder: OutlineInputBorder(
            borderRadius: BorderRadius.circular(15),
            borderSide: const BorderSide(
              color: primaryColor,
              width: 1.5,
            ),
          ),
          errorBorder: OutlineInputBorder(
            borderRadius: BorderRadius.circular(15),
            borderSide: const BorderSide(color: Colors.red),
          ),
        ),

        elevatedButtonTheme: ElevatedButtonThemeData(
          style: ElevatedButton.styleFrom(
            backgroundColor: primaryColor,
            foregroundColor: Colors.white,
            elevation: 0,
            minimumSize: const Size(double.infinity, 54),
            shape: RoundedRectangleBorder(
              borderRadius: BorderRadius.circular(15),
            ),
            textStyle: const TextStyle(
              fontSize: 16,
              fontWeight: FontWeight.w600,
            ),
          ),
        ),

        outlinedButtonTheme: OutlinedButtonThemeData(
          style: OutlinedButton.styleFrom(
            foregroundColor: primaryColor,
            minimumSize: const Size(double.infinity, 54),
            side: const BorderSide(color: primaryColor),
            shape: RoundedRectangleBorder(
              borderRadius: BorderRadius.circular(15),
            ),
          ),
        ),

        textButtonTheme: TextButtonThemeData(
          style: TextButton.styleFrom(
            foregroundColor: primaryColor,
          ),
        ),
      ),

      home: const LoginScreen(),
    );
  }
}

// ================= LOGIN =================

class LoginScreen extends StatefulWidget {
  const LoginScreen({super.key});

  @override
  State<LoginScreen> createState() => _LoginScreenState();
}

class _LoginScreenState extends State<LoginScreen> {
  final _formKey = GlobalKey<FormState>();
  final _login = TextEditingController();
  final _password = TextEditingController();

  bool _hidePassword = true;

  @override
  void dispose() {
    _login.dispose();
    _password.dispose();
    super.dispose();
  }

  void _submit() {
    if (_formKey.currentState!.validate()) {
      showMessage(
        context,
        'Авторизація',
        'Демонстраційний вхід успішний!',
      );
    }
  }

  @override
  Widget build(BuildContext context) {
    return AuthPage(
      title: 'З поверненням!',
      subtitle: 'Увійдіть до свого облікового запису',
      children: [
        Form(
          key: _formKey,
          child: Column(
            children: [
              TextFormField(
                controller: _login,
                decoration: const InputDecoration(
                  labelText: 'Логін',
                  hintText: 'Введіть ваш логін',
                  prefixIcon: Icon(Icons.person_outline),
                ),
                validator: requiredValidator,
              ),

              const SizedBox(height: 18),

              TextFormField(
                controller: _password,
                obscureText: _hidePassword,
                decoration: InputDecoration(
                  labelText: 'Пароль',
                  hintText: 'Введіть пароль',
                  prefixIcon: const Icon(Icons.lock_outline),
                  suffixIcon: IconButton(
                    icon: Icon(
                      _hidePassword
                          ? Icons.visibility_outlined
                          : Icons.visibility_off_outlined,
                    ),
                    onPressed: () {
                      setState(() {
                        _hidePassword = !_hidePassword;
                      });
                    },
                  ),
                ),
                validator: requiredValidator,
              ),

              Align(
                alignment: Alignment.centerRight,
                child: TextButton(
                  onPressed: () {
                    openPage(context, const RecoveryScreen());
                  },
                  child: const Text('Забули пароль?'),
                ),
              ),

              const SizedBox(height: 12),

              ElevatedButton(
                onPressed: _submit,
                child: const Text('Увійти'),
              ),

              const SizedBox(height: 14),

              OutlinedButton.icon(
                onPressed: () {
                  openPage(context, const SignupScreen());
                },
                icon: const Icon(Icons.person_add_outlined),
                label: const Text('Створити акаунт'),
              ),
            ],
          ),
        ),
      ],
    );
  }
}

// ================= REGISTRATION =================

class SignupScreen extends StatefulWidget {
  const SignupScreen({super.key});

  @override
  State<SignupScreen> createState() => _SignupScreenState();
}

class _SignupScreenState extends State<SignupScreen> {
  final _formKey = GlobalKey<FormState>();

  final _name = TextEditingController();
  final _login = TextEditingController();
  final _password = TextEditingController();

  @override
  void dispose() {
    _name.dispose();
    _login.dispose();
    _password.dispose();
    super.dispose();
  }

  void _register() {
    if (_formKey.currentState!.validate()) {
      showMessage(
        context,
        'Реєстрація',
        'Обліковий запис успішно створено!',
      );
    }
  }

  @override
  Widget build(BuildContext context) {
    return AuthPage(
      title: 'Створення акаунта',
      subtitle: 'Заповніть дані для реєстрації',
      showBackButton: true,
      children: [
        Form(
          key: _formKey,
          child: Column(
            children: [
              TextFormField(
                controller: _name,
                decoration: const InputDecoration(
                  labelText: 'Ім’я користувача',
                  prefixIcon: Icon(Icons.badge_outlined),
                ),
                validator: requiredValidator,
              ),

              const SizedBox(height: 16),

              TextFormField(
                controller: _login,
                decoration: const InputDecoration(
                  labelText: 'Логін',
                  prefixIcon: Icon(Icons.person_outline),
                ),
                validator: requiredValidator,
              ),

              const SizedBox(height: 16),

              TextFormField(
                controller: _password,
                obscureText: true,
                decoration: const InputDecoration(
                  labelText: 'Пароль',
                  prefixIcon: Icon(Icons.lock_outline),
                ),
                validator: (value) {
                  if (value == null || value.isEmpty) {
                    return 'Введіть пароль';
                  }

                  if (value.length < 6) {
                    return 'Мінімум 6 символів';
                  }

                  return null;
                },
              ),

              const SizedBox(height: 24),

              ElevatedButton(
                onPressed: _register,
                child: const Text('Зареєструватися'),
              ),

              const SizedBox(height: 12),

              TextButton(
                onPressed: () => Navigator.pop(context),
                child: const Text('Повернутися до входу'),
              ),
            ],
          ),
        ),
      ],
    );
  }
}

// ================= PASSWORD RECOVERY =================

class RecoveryScreen extends StatefulWidget {
  const RecoveryScreen({super.key});

  @override
  State<RecoveryScreen> createState() => _RecoveryScreenState();
}

class _RecoveryScreenState extends State<RecoveryScreen> {
  final _formKey = GlobalKey<FormState>();
  final _email = TextEditingController();

  @override
  void dispose() {
    _email.dispose();
    super.dispose();
  }

  void _recover() {
    if (_formKey.currentState!.validate()) {
      showMessage(
        context,
        'Відновлення паролю',
        'Інструкцію з відновлення буде надіслано на вказану адресу.',
      );
    }
  }

  @override
  Widget build(BuildContext context) {
    return AuthPage(
      title: 'Відновлення паролю',
      subtitle: 'Вкажіть логін або електронну пошту',
      showBackButton: true,
      children: [
        Form(
          key: _formKey,
          child: Column(
            children: [
              TextFormField(
                controller: _email,
                keyboardType: TextInputType.emailAddress,
                decoration: const InputDecoration(
                  labelText: 'Логін або Email',
                  hintText: 'name@example.com',
                  prefixIcon: Icon(Icons.alternate_email),
                ),
                validator: requiredValidator,
              ),

              const SizedBox(height: 24),

              ElevatedButton(
                onPressed: _recover,
                child: const Text('Відновити пароль'),
              ),

              const SizedBox(height: 12),

              TextButton(
                onPressed: () => Navigator.pop(context),
                child: const Text('Повернутися до входу'),
              ),
            ],
          ),
        ),
      ],
    );
  }
}

// ================= COMMON AUTH PAGE =================

class AuthPage extends StatelessWidget {
  const AuthPage({
    super.key,
    required this.title,
    required this.subtitle,
    required this.children,
    this.showBackButton = false,
  });

  final String title;
  final String subtitle;
  final List<Widget> children;
  final bool showBackButton;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: showBackButton
          ? AppBar(
        leading: IconButton(
          icon: const Icon(Icons.arrow_back),
          onPressed: () => Navigator.pop(context),
        ),
      )
          : null,

      body: SafeArea(
        child: Center(
          child: ConstrainedBox(
            constraints: const BoxConstraints(maxWidth: 440),
            child: SingleChildScrollView(
              padding: const EdgeInsets.all(26),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.stretch,
                children: [
                  Center(
                    child: ClipRRect(
                      borderRadius: BorderRadius.circular(20),
                      child: Image.asset(
                        'web/icons/Icon-192.png',
                        width: 80,
                        height: 80,
                        fit: BoxFit.cover,
                      ),
                    ),
                  ),

                  const SizedBox(height: 30),

                  Text(
                    title,
                    textAlign: TextAlign.center,
                    style: Theme.of(context).textTheme.headlineMedium,
                  ),

                  const SizedBox(height: 10),

                  Text(
                    subtitle,
                    textAlign: TextAlign.center,
                    style: Theme.of(context).textTheme.bodyLarge,
                  ),

                  const SizedBox(height: 35),

                  ...children,
                ],
              ),
            ),
          ),
        ),
      ),
    );
  }
}

// ================= VALIDATION =================

String? requiredValidator(String? value) {
  if (value == null || value.trim().isEmpty) {
    return 'Заповніть це поле';
  }

  return null;
}

// ================= NAVIGATION =================

void openPage(BuildContext context, Widget page) {
  Navigator.push(
    context,
    MaterialPageRoute(builder: (_) => page),
  );
}

// ================= DIALOG =================

void showMessage(
    BuildContext context,
    String title,
    String message,
    ) {
  showDialog(
    context: context,
    builder: (context) => AlertDialog(
      title: Text(title),
      content: Text(message),
      actions: [
        TextButton(
          onPressed: () => Navigator.pop(context),
          child: const Text('Зрозуміло'),
        ),
      ],
    ),
  );
}