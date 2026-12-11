#!/usr/bin/env python3
"""The pages of the fork against the forms FORK.md sets out.

- Every `--8<-- "path"` names a file that exists, and the listing's heading
  links that same file in the fork, not upstream.
- No Java block on a page, a fragment included, uses a long form: `System.out`,
  `public static void main`, `String[] args`, or a `class` around a program.
- No prose says them either. Either rule gives way for a line listed in
  tools/prose-allow.txt (`docs/path.md: the line's text`), which is for a
  line that means to name the older form: a note on what other books write,
  or 7.1.5's `String[] args`, the section being about that parameter.

    tools/check_docs.py

Prints each problem as file:line: what, and exits 1 if there is any. The
site's own build, `mkdocs build --strict`, is a separate step (FORK.md)."""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FORK = 'https://github.com/ulysses4ever/cmsc-120/blob/master/'
LONG = [(r'System\.(out|err)\b', '`System.out`: `IO.print`/`IO.println`'),
        (r'\bpublic\s+static\s+void\s+main\b|\bstatic\s+void\s+main\b', 'the long main: `void main()`'),
        (r'String\s*\[\]\s*args', '`String[] args`')]
CLASS = (r'^\s*(public\s+)?class\s+\w+(?!\s+extends\s+Application)\b', 'a class around a program')


def allowed():
    f = ROOT / 'tools' / 'prose-allow.txt'
    rows = set()
    for line in (f.read_text().split('\n') if f.exists() else []):
        if line.strip() and not line.startswith('#') and ': ' in line:
            path, text = line.split(': ', 1)
            rows.add((path.strip(), text.strip()))
    return rows


def main():
    ok = allowed()
    out = []
    for page in sorted((ROOT / 'docs').rglob('*.md')):
        rel = page.relative_to(ROOT).as_posix()
        lines = page.read_text().split('\n')
        fence, lang = False, ''
        for n, line in enumerate(lines, 1):
            m = re.match(r'\s*(```|~~~)\s*(\w*)', line)
            if m:
                fence, lang = (not fence), (m.group(2) if not fence else '')
                continue
            s = re.match(r'\s*--8<--\s*"([^"]+)"', line)
            if s:
                target = s.group(1)
                if not (ROOT / target).is_file():
                    out.append(f'{rel}:{n}: includes {target}, which does not exist')
                head = next((lines[j] for j in range(n - 2, max(n - 5, -1), -1) if lines[j].startswith('####')), '')
                link = re.search(r'\]\(([^)]+)\)', head)
                if link and link.group(1) != FORK + target:
                    out.append(f'{rel}:{n}: the listing links {link.group(1)}, not {FORK + target}')
                continue
            checks = LONG + ([CLASS] if fence and lang in ('java', '') else [])
            for pat, what in checks:
                if re.search(pat, line):
                    if (rel, line.strip()) in ok:
                        continue
                    where = 'a Java block' if fence else 'the prose'
                    out.append(f'{rel}:{n}: {what}, in {where}: {line.strip()[:70]}')
    print('\n'.join(out))
    print(f'check_docs: {len(out)} problems')
    sys.exit(1 if out else 0)


if __name__ == '__main__':
    main()
