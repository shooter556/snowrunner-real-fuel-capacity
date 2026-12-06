#!/usr/bin/env python3
"""Generate modified truck/addon XML files from the game's initial.pak and data/*.csv."""
import argparse
import csv
import os
import re
import shutil
import sys
import zipfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIESEL_KG_PER_L = 0.84


def load_targets(names):
    trucks = {}
    for r in csv.DictReader(open(os.path.join(REPO, 'data', 'trucks.csv'), encoding='utf-8')):
        if r['applied_l'] != r['vanilla_l']:
            trucks[r['truck']] = int(r['applied_l'])
    targets = {}
    for n in names:
        p = n.split('\\')
        if n.endswith('.xml') and len(p) > 3 and p[-3:-1] == ['classes', 'trucks'] and p[-1][:-4] in trucks:
            targets[n] = (trucks[p[-1][:-4]], False)
    for r in csv.DictReader(open(os.path.join(REPO, 'data', 'addons.csv'), encoding='utf-8')):
        if r['category'] == 'keep':
            continue
        f = r['file']
        if f.startswith('dlc'):
            dlc, rest = f.split('\\', 1)
            path = f'[media]\\_dlc\\{dlc}\\classes\\trucks\\{rest}'
        else:
            path = f'[media]\\classes\\trucks\\{f}'
        if path not in names:
            sys.exit(f'not found in pak: {path}')
        targets[path] = (int(r['applied_l']), True)
    return targets


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('-p', '--pak', required=True, help='path to the vanilla initial.pak (read only)')
    ap.add_argument('-o', '--out', default=os.path.join(REPO, 'mod'), help='output dir (default: <repo>/mod)')
    if len(sys.argv) == 1:
        ap.print_help()
        return
    a = ap.parse_args()

    z = zipfile.ZipFile(a.pak)
    names = set(z.namelist())
    targets = load_targets(names)
    shutil.rmtree(os.path.join(a.out, '[media]'), ignore_errors=True)
    log = []
    for n, (v, is_addon) in sorted(targets.items()):
        b = z.read(n)
        m = re.search(rb'<TruckData\b[^>]*?\bFuelCapacity="([^"]*)"', b)
        if not m:
            sys.exit(f'FuelCapacity not found: {n}')
        old = m.group(1).decode()
        b = b[:m.start(1)] + str(v).encode() + b[m.end(1):]
        mass = ''
        if is_addon:
            fm = re.search(rb'<FuelMass>\s*<Body\b[^>]*?\bMass="([^"]*)"', b)
            if fm:
                mass = f'{fm.group(1).decode()}->{round(v * DIESEL_KG_PER_L)}'
                b = b[:fm.start(1)] + str(round(v * DIESEL_KG_PER_L)).encode() + b[fm.end(1):]
        dst = os.path.join(a.out, *n.split('\\'))
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        with open(dst, 'wb') as f:
            f.write(b)
        log.append(f'{n}\t{old}->{v}\t{mass}')
    with open(os.path.join(a.out, 'CHANGES.tsv'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('file\tfuel_capacity_l\tfuel_mass_kg\n' + '\n'.join(log) + '\n')
    print(f'{len(log)} files written to {a.out}')


if __name__ == '__main__':
    main()
