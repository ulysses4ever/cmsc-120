#!/usr/bin/env python3
"""Every program under code/src in the compact forms FORK.md sets out.

A program is a compact source file: no `package`, no class around it, `void
main()`, helper methods with no `static` and no access modifier, output through
`IO.print` and `IO.println`, and its members at column 0, one indentation level
out from where the class had them. A JavaFX program keeps its class, since an
implicit class cannot extend Application; the rest applies to it as well.

    tools/check_forms.py            every program
    tools/check_forms.py FILE...    these

Prints each problem as file:line: what, and exits 1 if there is any."""
import pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = (ROOT / 'tools' / 'BASE').read_text().split()[0]
MODIFIER = r'(public|private|protected)'


def original(rel):
    r = subprocess.run(['git', '-C', str(ROOT), 'show', f'{BASE}:{rel}'], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ''


def problems(path):
    rel = path.relative_to(ROOT).as_posix()
    src = path.read_text()
    lines = src.split('\n')
    fx = 'javafx' in src
    out = []
    def bad(n, what):
        out.append(f'{rel}:{n}: {what}')
    code = strip_comments(src).split('\n')
    for n, line in enumerate(code, 1):
        if re.match(r'\s*package\s', line):
            bad(n, 'a package declaration: a compact source file has none')
        if re.match(rf'\s*({MODIFIER}\s+)?static\s+void\s+main\b', line):
            bad(n, 'the long main: write `void main()`')
        if re.search(r'String\s*\[\]\s*args', line):
            bad(n, '`String[] args`: no program reads its arguments')
        if 'System.out' in line or 'System.err' in line:
            bad(n, '`System.out`: write `IO.print`/`IO.println` (FORK.md, printf)')
        if not fx:
            if re.match(rf'\s*({MODIFIER}\s+)?(final\s+|abstract\s+)?class\s', line) and not line.startswith((' ', '\t')):
                bad(n, 'a top-level class: the program is the file')
            if re.match(rf'({MODIFIER}\s+)?static\s', line):
                bad(n, '`static` on a member: a compact file\'s methods and fields have none')
            if re.match(rf'{MODIFIER}\s', line):
                bad(n, 'an access modifier on a member: a compact file\'s have none')
            if re.match(r' {3}\S.*\)\s*(throws [\w, ]+)?\s*\{\s*$', line) and re.match(r' {3}[\w<>\[\], ]+\s\w+\s*\(', line) \
                    and not re.match(r' {3}(if|for|while|switch|else|try|catch|do|return|synchronized)\b', line):
                bad(n, 'a method still indented one level: members sit at column 0')
            if '\t' in lines[n - 1][:len(lines[n - 1]) - len(lines[n - 1].lstrip())]:
                bad(n, 'a tab in the indentation: the book indents with three spaces')
    if fx and not re.search(r'^\s*(public\s+)?class\s+\w+\s+extends\s+Application', src, re.M):
        bad(1, 'a JavaFX program without its `extends Application` class')
    if not re.search(r'^\s*void\s+main\s*\(\s*\)', src, re.M):
        bad(1, 'no `void main()`')
    if '@author' in original(rel) and '@author' not in src:
        bad(1, 'the @author line is gone: keep the attribution')
    return out


def strip_comments(src):
    """The source with comments and string contents blanked, lines kept."""
    out, i, n = [], 0, len(src)
    while i < n:
        if src.startswith('//', i):
            j = src.find('\n', i); j = n if j < 0 else j
            out.append(' ' * (j - i)); i = j
        elif src.startswith('/*', i):
            j = src.find('*/', i + 2); j = n if j < 0 else j + 2
            out.append(re.sub(r'[^\n]', ' ', src[i:j])); i = j
        elif src[i] == '"':
            j = i + 1
            while j < n and src[j] != '"':
                j += 2 if src[j] == '\\' else 1
            out.append('"' + ' ' * (j - i - 1) + '"'); i = j + 1
        else:
            out.append(src[i]); i += 1
    return ''.join(out)


def main():
    files = [pathlib.Path(a).resolve() for a in sys.argv[1:]] or sorted((ROOT / 'code' / 'src').rglob('*.java'))
    found = [p for f in files for p in problems(f)]
    print('\n'.join(found))
    print(f'check_forms: {len(files)} programs, {len(found)} problems')
    sys.exit(1 if found else 0)


if __name__ == '__main__':
    main()
