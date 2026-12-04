#!/usr/bin/env python3
"""Genera fichas.json a partir de los PDF de la carpeta fichas/.
Nombre esperado: 'Molde <num> - <denominación> - Maquina <n>[ - <versión>].pdf'"""
import json, os, re, sys
base = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
carpeta = os.path.join(base, 'fichas')
pat = re.compile(r'^Molde\s+(\S+)\s+-\s+(.+?)\s+-\s+Maquina\s+(\d+)(?:\s+-\s+(.+))?\.pdf$', re.I)
lista, raros = [], []
for f in sorted(os.listdir(carpeta)):
    if not f.lower().endswith('.pdf'):
        continue
    m = pat.match(f)
    if not m:
        raros.append(f); continue
    molde, denom, maq, ver = m.groups()
    lista.append({'molde': molde, 'denominacion': denom, 'maquina': int(maq),
                  'version': ver or 'Principal', 'archivo': f})
with open(os.path.join(base, 'fichas.json'), 'w', encoding='utf-8') as fh:
    json.dump(lista, fh, ensure_ascii=False, indent=0)
print(f'{len(lista)} fichas')
for r in raros:
    print('NOMBRE NO RECONOCIDO:', r, file=sys.stderr)
