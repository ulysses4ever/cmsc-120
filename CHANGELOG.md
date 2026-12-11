# Changelog

What changed from Drue Coles' *Java for CMSC 120*, one line per change. Each
version is the commit named beside its date, and the git tag of that date
points at it.

## 2026-12-11 · 270aeb4

- Every program a compact source file: no `package`, no class around it, `void main()`.
- Helper methods without `static` or access modifiers.
- Output through `IO.println` and `IO.print`; `printf` as `formatted`.
- JavaFX programs keep their class, which a compact file cannot extend.
- The prose of 2.1, 2.2, 2.3, 2.4, 3.1, 3.2, 3.4, 3.5 and 4.2 describes the compact forms; 2.2 drops packages.
- 7.1.5's `main` takes `String[] args` as one form among two.
- Chapter 7's fourteen missing images, from Coles' published site.
- Listings link this fork; the site is a derivative, prepared by Artem Pelenitsyn.
- The checks for all of it: `make check` (FORK.md).

## 2026-07-22 · 6d2f9e8 (upstream)

- Drue Coles' *Java for CMSC 120*, chapters 1 to 7, as forked.
