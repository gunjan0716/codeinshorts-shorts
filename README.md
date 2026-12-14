# CodeInShorts – Animated Coding Shorts Generator

Python code that turns a list of coding tricks into **animated YouTube Shorts** (1080×1920, 30 fps, ~34 s) with typing animation, syntax highlighting, BEFORE/AFTER code cards, captions and generated music. It doesn't use a video editor.

▶️ Channel: [CodeInShorts on YouTube](https://www.youtube.com/channel/UCzPE7G-sdoSUifxzEVNhsrw)

## What's inside

| File | Purpose |
|---|---|
| `content.py` | All 14 episodes: hook, 3 tricks each (before code → after code), captions, titles, descriptions |
| `render.py` | Frame renderer (Pillow) + generated audio (NumPy) → H.264 MP4 via FFmpeg |
| `videos/` | The 14 rendered shorts |

## Episodes

| # | Topic | Tricks |
|---|---|---|
| 01 | 3 Java Tricks That Look Illegal | `var`, switch expressions, text blocks |
| 02 | Beat Time Limit Exceeded (HackerRank) | BufferedReader, HashSet instead of nested loop, StringBuilder output |
| 03 | Debug 10x Faster with Claude | full stack trace, list assumptions, add logs |
| 04 | Java Map Tricks | `getOrDefault`, `merge`, `computeIfAbsent` |
| 05 | HackerRank String Tricks | `int[26]` counts, `StringBuilder.reverse()`, sort-to-check anagrams |
| 06 | Learn DSA Faster with Claude | hint mode, dry-run tables, edge-case generator |
| 07 | Java String Methods You Forgot | `String.join`, `repeat`, `isBlank`/`strip` |
| 08 | HackerRank Math Tricks | overflow → `long`, mod 1e9+7, Euclid GCD |
| 09 | Claude Code Review Prompts | senior-dev review, bottleneck finder, tests before refactor |
| 10 | Modern Java Kills Boilerplate | `record`, `Optional` chaining, `List.of`/`Map.of` |
| 11 | HackerRank Array Tricks | prefix sums, comparator sort, two pointers |
| 12 | Claude Tricks for Coders | visual explanations, idiomatic conversion, mock interviews |
| 13 | Java Stream Tricks | `groupingBy`+`counting`, `joining`, `IntStream` |
| 14 | HackerRank Tricks I Wish I Knew | read until EOF, `Integer ==` trap, `Math.floorMod` |

## Run it

```bash
pip install pillow numpy        # plus ffmpeg on PATH
python render.py all 0          # render episode 01 → out/01_java_illegal.mp4
python render.py all $(seq 0 13) # render all 14
python render.py still 0 11.5   # save one frame at t=11.5s to check the layout
```

Rendering one short takes about 15 s on 2 CPU cores, and each file is about 2.4 MB.

## Retention design

- A 3-second hook with a curiosity gap ("#3 is the best one")
- A progress bar and step dots, so viewers can see how much is left
- Code typed live with key-click sounds
- A red ✘ on the BEFORE card and a green ✔ on the AFTER card
- An ending that asks viewers to comment 1, 2 or 3

New coding short every day. Subscribe to **CodeInShorts**.
