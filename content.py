J = "java"; P = "prompt"

def T(name, kind, before, bcap, after, acap):
    return dict(name=name, kind=kind, before=before.strip("\n"), bcap=bcap, after=after.strip("\n"), acap=acap)

VIDEOS = [
dict(id="01_java_illegal", date="Dec 31, 2026", cat="java",
 title="3 Java Tricks That Look Illegal (But Compile) #shorts",
 short="3 Java Tricks That Look Illegal",
 hook=("Java code that", "looks ILLEGAL"), sub="...but it compiles fine",
 tricks=[
  T("var keyword", J, """
ArrayList<String> names =
    new ArrayList<String>();
Map.Entry<String, Integer> e =
    it.next();
""", "Typing the type... twice?", """
var names = new ArrayList<String>();
var e = it.next();
""", "var infers the type. Half the noise."),
  T("Switch expressions", J, """
String day;
switch (n) {
  case 1: day = "Mon"; break;
  case 2: day = "Tue"; break;
  default: day = "???";
}
""", "Forget ONE break = silent bug", """
String day = switch (n) {
  case 1 -> "Mon";
  case 2 -> "Tue";
  default -> "???";
};
""", "Arrow switch returns a value. No breaks."),
  T("Text blocks", J, r'''
String json = "{\n" +
  "  \"id\": 7,\n" +
  "  \"ok\": true\n" +
  "}";
''', "Escape-quote hell", '''
String json = """
  {
    "id": 7,
    "ok": true
  }
  """;
''', "Triple quotes = clean multi-line strings"),
 ]),
dict(id="02_hr_tle", date="Jan 1, 2027", cat="hackerrank",
 title="3 HackerRank Tricks to Beat Time Limit Exceeded #shorts",
 short="Beat 'Time Limit Exceeded'",
 hook=("Your code is RIGHT", "but still FAILS?"), sub="Fix TLE on HackerRank",
 tricks=[
  T("Scanner is slow", J, """
Scanner sc = new Scanner(System.in);
int n = sc.nextInt();
""", "Scanner on 10^5 inputs = TLE", """
var br = new BufferedReader(
  new InputStreamReader(System.in));
int n = Integer.parseInt(
  br.readLine().trim());
""", "BufferedReader is much faster"),
  T("Nested loop to HashSet", J, """
for (int i = 0; i < n; i++)
  for (int j = i+1; j < n; j++)
    if (a[i] + a[j] == k)
      return true;
""", "O(n^2) dies at n = 100000", """
Set<Integer> seen = new HashSet<>();
for (int x : a) {
  if (seen.contains(k - x))
    return true;
  seen.add(x);
}
""", "One pass with a HashSet: O(n)"),
  T("println in a loop", J, """
for (int x : ans)
  System.out.println(x);
""", "1 lakh println calls = slow I/O", """
var sb = new StringBuilder();
for (int x : ans)
  sb.append(x).append('\\n');
System.out.print(sb);
""", "Build once. Print once."),
 ]),
dict(id="03_claude_debug", date="Jan 2, 2027", cat="claude",
 title="3 Claude Tricks to Debug Code 10x Faster #shorts",
 short="Debug 10x Faster with Claude",
 hook=("Stop asking Claude", "'fix my code'"), sub="Do this instead",
 tricks=[
  T("Give the full error", P, "my code is not working fix it",
    "Vague prompt = random guess",
    "Here is my Java code and the full stack trace. Explain the root cause first, then give the smallest fix.",
    "Stack trace + 'root cause first'"),
  T("Ask for assumptions", P, "why does this fail?",
    "Bugs hide in assumptions",
    "List every assumption this function makes about its input. Which one breaks for an empty array or null?",
    "Claude finds the edge case you missed"),
  T("Make it add logs", P, "it works sometimes and fails sometimes",
    "Flaky bug? Don't guess.",
    "Add print statements that show the state at each step, so I can see exactly where it goes wrong.",
    "Let the logs show you where"),
 ]),
dict(id="04_java_map", date="Jan 3, 2027", cat="java",
 title="3 Java Map Tricks Senior Devs Use Daily #shorts",
 short="3 Java Map Tricks",
 hook=("Still writing", "map.containsKey()?"), sub="3 one-line Map tricks",
 tricks=[
  T("getOrDefault", J, """
int c;
if (map.containsKey(w))
  c = map.get(w);
else
  c = 0;
""", "5 lines for a default value", """
int c = map.getOrDefault(w, 0);
""", "One line. Same result."),
  T("merge", J, """
if (map.containsKey(w))
  map.put(w, map.get(w) + 1);
else
  map.put(w, 1);
""", "The classic word counter", """
map.merge(w, 1, Integer::sum);
""", "merge() counts in one line"),
  T("computeIfAbsent", J, """
List<String> l = groups.get(k);
if (l == null) {
  l = new ArrayList<>();
  groups.put(k, l);
}
l.add(s);
""", "Null-check boilerplate", """
groups.computeIfAbsent(k,
    x -> new ArrayList<>()).add(s);
""", "Create if missing, then add"),
 ]),
dict(id="05_hr_strings", date="Jan 4, 2027", cat="hackerrank",
 title="3 HackerRank String Tricks in Java #shorts",
 short="HackerRank String Tricks",
 hook=("HackerRank strings", "in ONE line"), sub="Java edition",
 tricks=[
  T("Count letters with int[26]", J, """
Map<Character,Integer> f =
    new HashMap<>();
for (char ch : s.toCharArray())
  f.put(ch, f.getOrDefault(ch,0)+1);
""", "HashMap for 26 letters? Overkill", """
int[] f = new int[26];
for (char ch : s.toCharArray())
  f[ch - 'a']++;
""", "Array index = letter. Super fast."),
  T("Palindrome check", J, """
String r = "";
for (int i = n - 1; i >= 0; i--)
  r += s.charAt(i);
boolean p = r.equals(s);
""", "String += in a loop = O(n^2)", """
boolean p = new StringBuilder(s)
    .reverse().toString().equals(s);
""", "StringBuilder.reverse() does it"),
  T("Anagram check", J, """
// compare every char manually
for (char c : a.toCharArray()) {
  // ...15 more lines
}
""", "Don't overthink anagrams", """
char[] x = a.toCharArray();
char[] y = b.toCharArray();
Arrays.sort(x); Arrays.sort(y);
boolean ok = Arrays.equals(x, y);
""", "Sort both. Compare. Done."),
 ]),
dict(id="06_claude_dsa", date="Jan 5, 2027", cat="claude",
 title="3 Claude Prompts to Learn DSA 3x Faster #shorts",
 short="Learn DSA Faster with Claude",
 hook=("Learn DSA with Claude", "the RIGHT way"), sub="Prompts that teach, not cheat",
 tricks=[
  T("Hint mode", P, "solve two sum for me",
    "Copying = zero learning",
    "Don't give me the code. Give me one hint at a time and wait for my attempt before the next one.",
    "Hints build the pattern in YOUR head"),
  T("Dry run table", P, "explain binary search",
    "Theory alone doesn't stick",
    "Dry run binary search on [1,3,5,7,9] with target 7. Show lo, mid and hi as a table for every step.",
    "A step table makes it click"),
  T("Edge case generator", P, "is my solution correct?",
    "Passing samples is not enough",
    "Give me 8 tricky test cases for this problem: empty input, duplicates, negatives and max size.",
    "Test like the hidden test cases"),
 ]),
dict(id="07_java_strings", date="Jan 6, 2027", cat="java",
 title="3 Java String Methods You Forgot Exist #shorts",
 short="Java String Methods You Forgot",
 hook=("Java String methods", "nobody taught you"), sub="Java 11+",
 tricks=[
  T("String.join", J, """
String out = "";
for (int i = 0; i < l.size(); i++) {
  out += l.get(i);
  if (i < l.size() - 1) out += ", ";
}
""", "Comma logic is pain", """
String out = String.join(", ", l);
""", "join() handles the separators"),
  T("repeat", J, """
String line = "";
for (int i = 0; i < 20; i++)
  line += "-";
""", "A loop just to repeat a char?", """
String line = "-".repeat(20);
""", "repeat(n) since Java 11"),
  T("isBlank + strip", J, """
if (s == null ||
    s.trim().length() == 0)
  return;
""", "trim().length() == 0 ... really?", """
if (s == null || s.isBlank())
  return;
String clean = s.strip();
""", "isBlank() + strip(), Unicode-aware"),
 ]),
dict(id="08_hr_math", date="Jan 7, 2027", cat="hackerrank",
 title="3 HackerRank Math Tricks That Fix Wrong Answers #shorts",
 short="HackerRank Math Tricks",
 hook=("Wrong Answer on", "HIDDEN test cases?"), sub="It's probably overflow",
 tricks=[
  T("int overflow", J, """
int a = 100000, b = 100000;
int prod = a * b;
// 1410065408 ?!
""", "int maxes out at ~2.1 billion", """
long prod = (long) a * b;
// 10000000000  correct
""", "Cast to long BEFORE multiplying"),
  T("Mod 1e9+7", J, """
long ans = 1;
for (int i = 1; i <= n; i++)
  ans = ans * i;
""", "Factorials explode fast", """
final int MOD = 1_000_000_007;
long ans = 1;
for (int i = 1; i <= n; i++)
  ans = ans * i % MOD;
""", "Mod at EVERY step, not the end"),
  T("GCD in one line", J, """
int g = 1;
for (int i = 1; i <= a; i++)
  if (a % i == 0 && b % i == 0)
    g = i;
""", "Brute force: O(n)", """
int gcd(int a, int b) {
  return b == 0 ? a : gcd(b, a % b);
}
""", "Euclid's trick: O(log n)"),
 ]),
dict(id="09_claude_review", date="Jan 8, 2027", cat="claude",
 title="3 Claude Prompts for Instant Code Review #shorts",
 short="Claude Code Review Prompts",
 hook=("Make Claude your", "SENIOR developer"), sub="3 code review prompts",
 tricks=[
  T("Review like a senior", P, "is this code good?",
    "'Is it good?' gets 'Yes!'",
    "Review this like a strict senior Java dev. List bugs first, then naming, then performance. Be blunt.",
    "Give it a role and a checklist"),
  T("Find the bottleneck", P, "can this be faster?",
    "Vague question, vague answer",
    "What is the time and space complexity? Which line is the bottleneck, and which data structure fixes it?",
    "Ask for the exact slow line"),
  T("Tests before refactor", P, "clean up this code",
    "Refactors can break things",
    "Write 5 unit tests for this method first. Then refactor it and make sure every test still passes.",
    "Tests first = safe refactor"),
 ]),
dict(id="10_java_modern", date="Jan 9, 2027", cat="java",
 title="3 Modern Java Features That Kill Boilerplate #shorts",
 short="Modern Java Kills Boilerplate",
 hook=("Delete 50 lines", "of Java TODAY"), sub="Modern Java features",
 tricks=[
  T("record", J, """
class User {
  private final String name;
  private final int age;
  // constructor, getters,
  // equals, hashCode, toString
}
""", "40+ lines for a data class", """
record User(String name, int age) {}
""", "record generates all of it"),
  T("Optional chaining", J, """
String city = "Unknown";
if (u != null && u.addr() != null)
  city = u.addr().city();
""", "Null-check pyramid", """
String city = Optional.ofNullable(u)
    .map(User::addr)
    .map(Addr::city)
    .orElse("Unknown");
""", "Optional chains it safely"),
  T("List.of / Map.of", J, """
List<String> l = new ArrayList<>();
l.add("a"); l.add("b"); l.add("c");
""", "add() add() add()...", """
List<String> l = List.of("a","b","c");
Map<String,Integer> m =
    Map.of("a", 1, "b", 2);
""", "Immutable collections in one line"),
 ]),
dict(id="11_hr_arrays", date="Jan 10, 2027", cat="hackerrank",
 title="3 HackerRank Array Tricks That Save You #shorts",
 short="HackerRank Array Tricks",
 hook=("HackerRank arrays", "made EASY"), sub="3 patterns to remember",
 tricks=[
  T("Prefix sum", J, """
// sum of a[l..r], q times
for (int i = l; i <= r; i++)
  sum += a[i];
""", "Looping per query = O(n*q)", """
long[] p = new long[n + 1];
for (int i = 0; i < n; i++)
  p[i + 1] = p[i] + a[i];
long sum = p[r + 1] - p[l];
""", "Precompute once, answer in O(1)"),
  T("Sort with a comparator", J, """
// hand-written bubble sort...
for (int i = 0; i < n; i++)
  for (int j = 0; j < n-1; j++)
    // swap swap swap
""", "Never write your own sort", """
Arrays.sort(pairs, (x, y) ->
    Integer.compare(x[1], y[1]));
""", "Lambda comparator, one line"),
  T("Two pointers", J, """
// pair with sum k, sorted array
for (int i = 0; i < n; i++)
  for (int j = i+1; j < n; j++)
    if (a[i] + a[j] == k) ...
""", "Sorted array + O(n^2)? No.", """
int l = 0, r = n - 1;
while (l < r) {
  int s = a[l] + a[r];
  if (s == k) return true;
  if (s < k) l++; else r--;
}
""", "Two pointers meet in O(n)"),
 ]),
dict(id="12_claude_cheating", date="Jan 11, 2027", cat="claude",
 title="3 Claude Tricks That Feel Like Cheating #shorts",
 short="Claude Tricks for Coders",
 hook=("Claude tricks that", "feel like CHEATING"), sub="for programmers",
 tricks=[
  T("Visual explanations", P, "explain recursion",
    "Wall of text, zero clarity",
    "Explain recursion with factorial(4) as an ASCII call stack. Show every push and every return.",
    "A visual call stack clicks instantly"),
  T("Idiomatic conversion", P, "write this in java",
    "Line-by-line translation = ugly",
    "Convert this Python to idiomatic Java 17. Use records and streams, and explain each change.",
    "Ask for IDIOMATIC code"),
  T("Mock interviewer", P, "ask me interview questions",
    "Random questions, no pressure",
    "Act as a tough interviewer. Ask one medium DSA problem, then grill me on complexity. Don't reveal the answer.",
    "A real mock interview, any time"),
 ]),
dict(id="13_java_streams", date="Jan 12, 2027", cat="java",
 title="3 Java Stream Tricks That Replace 10 Lines #shorts",
 short="Java Stream Tricks",
 hook=("10 lines of Java", "→ 1 stream"), sub="Stream tricks",
 tricks=[
  T("groupingBy + counting", J, """
Map<String, Long> c = new HashMap<>();
for (String w : words)
  c.put(w, c.getOrDefault(w,0L)+1);
""", "Manual frequency map", """
Map<String, Long> c = words.stream()
  .collect(Collectors.groupingBy(
    w -> w, Collectors.counting()));
""", "groupingBy + counting"),
  T("joining", J, """
var sb = new StringBuilder();
for (String s : list)
  sb.append(s.toUpperCase())
    .append(" ");
""", "StringBuilder ceremony", """
String out = list.stream()
  .map(String::toUpperCase)
  .collect(Collectors.joining(" "));
""", "map + joining. Clean."),
  T("IntStream", J, """
int sum = 0;
for (int i = 1; i <= 100; i++)
  if (i % 2 == 0) sum += i;
""", "Classic loop with an if", """
int sum = IntStream
  .rangeClosed(1, 100)
  .filter(i -> i % 2 == 0)
  .sum();
""", "Reads like plain English"),
 ]),
dict(id="14_hr_wish", date="Jan 13, 2027", cat="hackerrank",
 title="3 HackerRank Tricks I Wish I Knew Earlier #shorts",
 short="HackerRank Tricks I Wish I Knew",
 hook=("HackerRank tricks", "nobody tells you"), sub="Watch till #3",
 tricks=[
  T("Read till end of input", J, """
// how many lines? unknown...
int n = sc.nextInt(); // crash!
""", "Unknown input size = crash", """
String line;
while ((line = br.readLine()) != null
       && !line.isEmpty()) {
  // process line
}
""", "Loop until readLine() is null"),
  T("The Integer == trap", J, """
Integer a = 1000, b = 1000;
if (a == b) // false!
""", "== on Integer fails above 127", """
if (a.equals(b)) // true
// == compares references;
// only -128..127 is cached
""", "Always use equals() for objects"),
  T("Math.floorMod", J, """
int idx = (i - k) % n;
// -2 % 5 == -2  -> crash
""", "Java % can go negative", """
int idx = Math.floorMod(i - k, n);
// floorMod(-2, 5) == 3
""", "floorMod for circular arrays"),
 ]),
]

TAGS = {
 "java": "#java #javaprogramming #coding #programming #shorts",
 "hackerrank": "#hackerrank #java #dsa #codinginterview #shorts",
 "claude": "#claude #ai #coding #promptengineering #shorts",
}

def description(v):
    names = ", ".join(t["name"] for t in v["tricks"][:2]) + " and " + v["tricks"][2]["name"]
    return (f"{v['short']}: {names}. Which one did you NOT know? Comment 1, 2 or 3!\n\n"
            f"A new coding short every day - Subscribe so you don't miss tomorrow's trick.\n\n{TAGS[v['cat']]}")
