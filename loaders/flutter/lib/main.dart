import 'dart:async';
import 'package:material_ui/material_ui.dart';
import 'bars.dart';
import 'dots.dart';
import 'flip.dart';
import 'progress.dart';
import 'pulse.dart';
import 'ring.dart';
import 'save_button.dart';
import 'skeleton.dart';

void main() => runApp(const LoaderGallery());

Future<void> fakeSave() => Future.delayed(const Duration(milliseconds: 1500));

const loaders = <(String, String, Widget)>[
  ('Gradient ring', 'Page loads', Ring()),
  ('Bouncing dots', 'Chat and typing', Dots()),
  ('Music bars', 'Audio and voice', Bars()),
  ('Skeleton', 'Lists and cards', Skeleton()),
  ('Pulse', 'Search and location', Pulse()),
  ('3D flip', 'Splash screens', Flip()),
  ('Progress ring', 'Uploads and downloads', FakeUpload()),
  ('Loading button', 'Forms and payments', SaveButton(onSave: fakeSave)),
];

class LoaderGallery extends StatelessWidget {
  const LoaderGallery({super.key});

  @override
  Widget build(BuildContext context) => MaterialApp(
    title: '8 Smart Loaders',
    debugShowCheckedModeBanner: false,
    theme: ThemeData.dark().copyWith(scaffoldBackgroundColor: const Color(0xFF0B1020)),
    home: Scaffold(
      body: PageView(
        children: [for (final (name, use, view) in loaders) LoaderPage(name, use, view)],
      ),
    ),
  );
}

class LoaderPage extends StatelessWidget {
  const LoaderPage(this.name, this.use, this.view, {super.key});
  final String name, use;
  final Widget view;

  @override
  Widget build(BuildContext context) => Column(
    children: [
      Expanded(
        child: Center(
          child: Text(name, style: const TextStyle(fontSize: 30, fontWeight: FontWeight.w700)),
        ),
      ),
      SizedBox(height: 240, child: Center(child: view)),
      Expanded(
        child: Center(
          child: Text(
            'Good for: $use',
            style: const TextStyle(color: Color(0xFF9AA5CC), fontSize: 17),
          ),
        ),
      ),
    ],
  );
}

/// A pretend upload, so the ring has a number to show.
class FakeUpload extends StatefulWidget {
  const FakeUpload({super.key});
  @override
  State<FakeUpload> createState() => _FakeUploadState();
}

class _FakeUploadState extends State<FakeUpload> {
  int value = 0;
  late final Timer timer;

  @override
  void initState() {
    super.initState();
    timer = Timer.periodic(
      const Duration(milliseconds: 60),
      (_) => setState(() => value = (value + 1) % 101),
    );
  }

  @override
  void dispose() {
    timer.cancel();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) => Progress(value: value);
}
