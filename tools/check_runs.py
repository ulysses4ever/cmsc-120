#!/usr/bin/env python3
"""Each converted program against the original it came from, under JDK 25.

Both are compiled and run with the same keyboard input (tools/inputs.txt, or
a default of numbers), with a time limit. A program that uses no randomness
must print exactly what the original printed, and one that reads the clock
the same but for its digits; one that does must run to the end and print
something, and the two outputs are shown for an eye to compare.
A JavaFX program opens a window, so it is compiled and not run.

    nix-shell -p jdk25 --run 'tools/check_runs.py'           every program
    nix-shell -p jdk25 --run 'tools/check_runs.py FILE...'   these

The originals are read from git at the commit in tools/BASE. Exits 1 on any
FAIL."""
import os, pathlib, re, subprocess, sys, tempfile, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = (ROOT / 'tools' / 'BASE').read_text().split()[0]
TIMEOUT = 20
DEFAULT_INPUT = '7\n' * 60
JFX = pathlib.Path(os.environ.get('XDG_CACHE_HOME', pathlib.Path.home() / '.cache')) / 'cmsc-120-book' / 'javafx'
JFX_VERSION = '25.0.4'
JFX_JARS = ['javafx-base-%s.jar', 'javafx-base-%s-linux.jar', 'javafx-graphics-%s.jar', 'javafx-graphics-%s-linux.jar']


def javafx():
    JFX.mkdir(parents=True, exist_ok=True)
    paths = []
    for pattern in JFX_JARS:
        name = pattern % JFX_VERSION
        p = JFX / name
        if not p.exists():
            artifact = name.split('-' + JFX_VERSION)[0]
            urllib.request.urlretrieve(
                f'https://repo1.maven.org/maven2/org/openjfx/{artifact}/{JFX_VERSION}/{name}', p)
        paths.append(str(p))
    return ':'.join(paths)


def inputs():
    """tools/inputs.txt: a line `== chapNN/sectN/Name.java`, then the input for it."""
    got, cur = {}, None
    f = ROOT / 'tools' / 'inputs.txt'
    for line in (f.read_text().split('\n') if f.exists() else []):
        m = re.match(r'== (\S+)\s*$', line)
        if m:
            cur = m.group(1); got[cur] = []
        elif cur is not None and not line.startswith('#'):
            got[cur].append(line)
    return {k: '\n'.join(v).strip('\n') + '\n' for k, v in got.items()}


def run(src, name, workdir, stdin, cp):
    """Compile one file in a directory of its own and run its class: (verdict, output)."""
    workdir.mkdir(parents=True, exist_ok=True)
    pkg = re.search(r'^\s*package\s+([\w.]+)\s*;', src, re.M)
    (workdir / f'{name}.java').write_text(src)
    c = subprocess.run(['javac', '-cp', cp, '-d', 'out', f'{name}.java'], cwd=workdir, capture_output=True, text=True)
    if c.returncode:
        return 'NO COMPILE', c.stderr.strip()
    if 'javafx' in src:
        return 'compiles', ''
    main = f'{pkg.group(1)}.{name}' if pkg else name
    try:
        r = subprocess.run(['java', '-cp', f'out:{cp}', main], cwd=workdir, input=stdin,
                           capture_output=True, text=True, timeout=TIMEOUT)
    except subprocess.TimeoutExpired:
        return 'TIMEOUT', f'still running after {TIMEOUT} s: needs input in tools/inputs.txt?'
    if r.returncode:
        return f'EXIT {r.returncode}', (r.stdout + r.stderr).strip()
    return 'ran', r.stdout


def main():
    files = [pathlib.Path(a).resolve() for a in sys.argv[1:]] or sorted((ROOT / 'code' / 'src').rglob('*.java'))
    cp = javafx()
    given = inputs()
    fails = 0
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        for k, f in enumerate(files):
            rel = f.relative_to(ROOT / 'code' / 'src').as_posix()
            new = f.read_text()
            old = subprocess.run(['git', '-C', str(ROOT), 'show', f'{BASE}:code/src/{rel}'],
                                 capture_output=True, text=True).stdout
            stdin = given.get(rel, DEFAULT_INPUT)
            ov, oo = run(old, f.stem, tmp / f'o{k}', stdin, cp)
            nv, no = run(new, f.stem, tmp / f'n{k}', stdin, cp)
            random = bool(re.search(r'\bRandom\b|ThreadLocalRandom|Math\.random', new))
            # FavoriteTime prints the time now: the two runs a second apart differ in
            # their digits alone, so a program that reads the clock is compared with
            # every digit masked (2026-12-11, its one FAIL in three full runs).
            clock = bool(re.search(r'\b(LocalTime|LocalDate|LocalDateTime|Instant|ZonedDateTime)\.now\b'
                                   r'|currentTimeMillis|nanoTime', new))
            if nv in ('NO COMPILE', 'TIMEOUT') or nv.startswith('EXIT'):
                verdict = 'FAIL'
            elif nv == 'compiles':
                verdict = 'ok (JavaFX: compiles)'
            elif random:
                verdict = 'ok (random: ran)' if no.strip() else 'FAIL'
            elif clock:
                mask = lambda t: re.sub(r'\d', '#', t)
                verdict = 'ok (clock: same but digits)' if (ov, mask(oo)) == (nv, mask(no)) else 'FAIL'
            else:
                verdict = 'ok (same output)' if (ov, oo) == (nv, no) else 'FAIL'
            if ov != 'ran' and ov != 'compiles':
                verdict += f'  [the original: {ov}]'
            print(f'{verdict:28s} {rel}')
            if verdict.startswith('FAIL'):
                fails += 1
                print(f'    original ({ov}):\n' + indent(oo) + f'\n    converted ({nv}):\n' + indent(no))
            elif random and '--show' in os.environ.get('CHECK_RUNS', ''):
                print('    original:\n' + indent(oo) + '\n    converted:\n' + indent(no))
    print(f'check_runs: {len(files)} programs, {fails} FAIL')
    sys.exit(1 if fails else 0)


def indent(text, n=12):
    lines = text.rstrip('\n').split('\n')[:n]
    return '\n'.join('      | ' + l for l in lines)


if __name__ == '__main__':
    main()
