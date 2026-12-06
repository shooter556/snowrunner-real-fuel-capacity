#!/usr/bin/env python3
"""Install the generated mod files into initial.pak (or restore the backup)."""
import argparse
import os
import shutil
import sys
import zipfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_mod(mod_dir):
    repl = {}
    media = os.path.join(mod_dir, '[media]')
    for root, _, files in os.walk(media):
        for f in files:
            p = os.path.join(root, f)
            repl[os.path.relpath(p, mod_dir).replace(os.sep, '\\')] = open(p, 'rb').read()
    if not repl:
        sys.exit(f'no files under {media}; run tools/build.py first')
    return repl


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('-p', '--pak', required=True, help='path to initial.pak')
    ap.add_argument('-m', '--mod', default=os.path.join(REPO, 'mod'), help='mod dir (default: <repo>/mod)')
    ap.add_argument('-u', '--restore', action='store_true', help='restore initial.pak from the backup instead')
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument('-n', '--dry-run', action='store_true', help='only show what would be done')
    mode.add_argument('-r', '--run', action='store_true', help='really modify initial.pak')
    if len(sys.argv) == 1:
        ap.print_help()
        return
    a = ap.parse_args()
    pak, bak = a.pak, a.pak + '.bak-realfuel'

    if a.restore:
        if not os.path.exists(bak):
            sys.exit(f'backup not found: {bak}')
        print(f'restore {bak} -> {pak}')
        if a.run:
            shutil.copyfile(bak, pak)
        return

    repl = load_mod(a.mod)
    src = zipfile.ZipFile(pak)
    names = set(src.namelist())
    missing = [k for k in repl if k not in names]
    if missing:
        sys.exit('files not in pak (game version mismatch?):\n  ' + '\n  '.join(missing))
    changed = [k for k in repl if src.read(k) != repl[k]]
    print(f'{len(repl)} mod files, {len(changed)} differ from {pak}')
    if not changed:
        print('already installed, nothing to do')
        return
    if len(changed) == len(repl):
        print(f'backup {pak} -> {bak}')
    else:
        print(f'pak partly modded already; keeping existing backup {bak}' if os.path.exists(bak)
              else f'backup {pak} -> {bak}')
    if not a.run:
        return

    if len(changed) == len(repl) or not os.path.exists(bak):
        shutil.copyfile(pak, bak)
    tmp = pak + '.tmp'
    with zipfile.ZipFile(tmp, 'w') as out:
        for i in src.infolist():
            zi = zipfile.ZipInfo(i.filename, i.date_time)
            zi.compress_type = i.compress_type
            zi.external_attr = i.external_attr
            zi.create_system = i.create_system
            out.writestr(zi, repl.get(i.filename) or src.read(i))
    src.close()
    chk = zipfile.ZipFile(tmp)
    if chk.testzip() is not None or any(chk.read(k) != v for k, v in repl.items()):
        sys.exit(f'verification failed, {pak} left untouched ({tmp} kept for inspection)')
    chk.close()
    os.replace(tmp, pak)
    print(f'installed {len(repl)} files into {pak}')


if __name__ == '__main__':
    main()
