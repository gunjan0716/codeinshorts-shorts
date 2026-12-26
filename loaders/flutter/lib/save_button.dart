import 'package:material_ui/material_ui.dart';
import 'ring.dart';

enum Stage { idle, busy, done }

class SaveButton extends StatefulWidget {
  const SaveButton({super.key, required this.onSave});
  final Future<void> Function() onSave;
  @override
  State<SaveButton> createState() => _SaveButtonState();
}

class _SaveButtonState extends State<SaveButton> {
  Stage stage = Stage.idle;

  Future<void> save() async {
    setState(() => stage = Stage.busy);
    await widget.onSave();
    if (mounted) setState(() => stage = Stage.done);
  }

  @override
  Widget build(BuildContext context) => GestureDetector(
    onTap: stage == Stage.idle ? save : null,
    child: AnimatedContainer(
      duration: const Duration(milliseconds: 300),
      width: stage == Stage.busy ? 60 : 220,
      height: 60,
      alignment: Alignment.center,
      decoration: BoxDecoration(
        borderRadius: BorderRadius.circular(30),
        color: stage == Stage.busy ? const Color(0xFF232C4D) : const Color(0xFF34E5A1),
      ),
      child: switch (stage) {
        Stage.busy => const Ring(size: 34),
        Stage.idle => const Text('Save', softWrap: false, style: label),
        Stage.done => const Text('✓ Saved', softWrap: false, style: label),
      },
    ),
  );
}

const label = TextStyle(color: Color(0xFF06251A), fontSize: 20, fontWeight: FontWeight.w700);
