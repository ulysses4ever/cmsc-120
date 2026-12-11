# The fork for CMSC 120

This is Drue Coles' *Java for CMSC 120* (CC0), forked for the next run of
CMSC 120 at Commonwealth University, which teaches Java 25. Upstream is
`drue-coles/cmsc-120`; the fork is `ulysses4ever/cmsc-120` for now. The first
change is the one below; more substantial ones come later.

## The change: compact source files

Java 25 lets a program be a file of methods with `void main()`, with no class
around it, and gives it `IO.println` (JEP 512). The course writes every
program that way, so the book does too: its programs in `code/src/`, its Java
blocks on the pages, and the prose that explains them.

### The forms

1. **No `package` line, no class around the program.** The imports stay at
   the top. The class's own comment, the `/** … @author Drue Coles */` block,
   stays as the file's comment, after the imports and above the first method,
   with its `@author` line.
2. **`void main()`**, with no `public`, `static` or `String[] args`. No
   program reads its arguments.
3. **Methods and fields with no `static` and no access modifier**:
   `static int roll(…)` and `public static int roll(…)` become `int roll(…)`.
4. **Members at column 0**: everything that was inside the class moves out
   one level, three spaces. The book's three-space indentation is otherwise
   unchanged.
5. **Output through `IO`**: `System.out.println(x)` is `IO.println(x)`,
   `System.out.print(x)` is `IO.print(x)`, and `System.out.println()` is
   `IO.println()`.
6. **`printf` becomes `formatted`**, since `IO` has no `printf`:
   `System.out.printf("%d dice%n", n)` is `IO.println("%d dice".formatted(n))`,
   a trailing `%n` turning `print` into `println`, and without one it is
   `IO.print(...)`. The output must not change by a character.
   `String.format` elsewhere stays as it is.
7. **Keyboard input stays a `Scanner`**, `new Scanner(System.in)`; the
   course does not use `IO.readln`.
8. **A JavaFX program keeps its class** (7 programs: `Arrow`, `EmptyScene`,
   `RandomTricolorFlag`, `RandomOvals`, `Fractal`, `Checkers`, `Rule90`),
   since an implicit class cannot extend `Application`. It loses its
   `package`, its `main` becomes `void main() { launch(); }`, and the rest of
   the forms apply.
9. **Pages:** every Java block, a fragment included, uses the forms above.
   Each listing's heading links its file in the fork,
   `https://github.com/ulysses4ever/cmsc-120/blob/master/code/src/…`, and
   `site_url` in `mkdocs.yml` is `https://ulysses4ever.github.io/cmsc-120/`.
10. **Prose: the least that makes it true.** Where the text describes the old
    forms, it describes the new ones instead: 2.1, *An Empty Program*, is
    the empty `void main() { }`, and what the class and the keywords were
    for goes with it; 2.2's console output is `IO.println`; 2.4 and 4.x say
    nothing about `static` that is no longer there. Nothing else in the
    prose changes: not the voice, not the examples, not the order. A
    sentence that means to name an older form, such as a note that other
    books write `System.out.println`, is kept and its line goes in
    `tools/prose-allow.txt`.

Listing numbers, file names and section numbers do not change.

### What each check does

`make check` runs all four; each prints its problems and exits 1 on any.

- **`make forms`**, `tools/check_forms.py`: every program in `code/src` in
  the forms above, its `@author` line kept.
- **`make docs`**, `tools/check_docs.py`: every included file exists, every
  listing links the fork, no Java block and no prose line uses an old form
  except the lines in `tools/prose-allow.txt`, such as 7.1.5's
  `void main(String[] args)`: the section is about that parameter, which a
  compact file's `main` may still take.
- **`make runs`**, `tools/check_runs.py` under JDK 25: each program is
  compiled and run beside its original, the upstream commit in `tools/BASE`,
  with the same keyboard input (`tools/inputs.txt`, else a 7 on each line).
  A program with no randomness must print exactly what the original did, and
  one that reads the clock the same but for its digits; one with randomness
  must run and print something (`CHECK_RUNS=--show` prints
  both outputs to compare by eye); a JavaFX program must compile.
- **`make site`**, `tools/check_site.sh`: `mkdocs build` gives exactly
  upstream's warnings, `tools/site-warnings-base.txt`, and no new one.
  Upstream's build has 14, images its pages link and the repository lacks,
  so `--strict` cannot pass here.

On upstream's own files, before the change, `runs` and `site` pass and
`forms` and `docs` report what there is to do: 515 and 115 problems.

### How the work goes

On the branch `compact-java`, a chapter to a commit, each commit with the
chapter's programs and its pages together, and `make check` green at the end.
The prose of 2.1 and 2.2 is the part to read before merging:
`git diff upstream/master -- docs/chapter2`.
