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

## New: interview shorts and a full app video

| # | Video | Made with |
|---|---|---|
| 43 | 3 VS Code Cheat Codes | `interview_render.py` |
| 44 | Microsoft interview: Process vs Thread | `interview_render.py` |
| 45 | 3 Free VS Code Extensions | `interview_render.py` |
| 46 | Microsoft interview: Database Deadlock | `interview_render.py` |
| 47 | Microsoft interview: SQL JOINs | `interview_render.py` |
| 48 | Full video: Build a Fintech App, Login to Logout | `full_video/` + `fintech-app/` |
| 49 | Microsoft interview: What Happens When You Type a URL? | `interview_batch2.py` |
| 50 | Microsoft interview: How Does a HashMap Work? | `interview_batch2.py` |
| 51 | Microsoft interview: Mutex vs Semaphore | `interview_batch2.py` |
| 52 | Microsoft interview: TCP vs UDP | `interview_batch2.py` |
| 53 | Microsoft interview: 2 Infinite Loops on 1 CPU Core | `interview_batch2.py` |
| 54 | Microsoft interview: ACID Properties | `interview_batch2.py` |
| 55 | Microsoft interview: Virtual Memory | `interview_batch2.py` |
| 56 | Microsoft interview: 4 Pillars of OOP | `interview_batch2.py` |
| 57 | Microsoft interview: Garbage Collection | `interview_batch2.py` |
| 58 | Microsoft interview: LRU Cache | `interview_batch2.py` |
| 59 | Microsoft interview: Page Fault | `interview_batch2.py` |
| 60 | Microsoft interview: Aggregation vs Composition | `interview_batch2.py` |
| 61 | Microsoft interview: Thrashing | `interview_batch2.py` |
| 62 | Microsoft interview: ConcurrentHashMap Locking | `interview_batch2.py` |

- [`fintech-app/`](fintech-app) is the full source of the demo app (Expo, React Native, TypeScript).
- `full_video/record.py` runs the app, checks every step and saves the screens. `full_video/make_full.py` turns them into the video.

```bash
pip install cairocffi numpy pillow pygments playwright   # plus ffmpeg and the Inter font
python interview_render.py 47_ms_sql_joins               # render one short into reels/
python interview_batch2.py 49_ms_url                     # same for shorts 49 to 62

# full video: build the app for web, serve it, record it, render it
cd fintech-app && npm install && npx expo export --platform web --output-dir /tmp/web && cd ..
python -m http.server 8099 --directory /tmp/web &
cd full_video && python record.py && python make_full.py render
```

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
