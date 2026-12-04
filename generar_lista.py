#!/usr/bin/env python3
"""Genera fichas.json buscando todos los PDF del repositorio (en cualquier carpeta).
Nombre esperado: 'Molde <num> - <denominación> - Maquina <n>[ - <versión>].pdf'
Si el mismo nombre de PDF está en varias carpetas, se usa el subido más recientemente."""
import json, os, re, subprocess, sys
base = os.path.dirname(os.path.abspath(__file__))
pat = re.compile(r'^Molde\s+(\S+)\s+-\s+(.+?)\s+-\s+Maquina\s+(\d+)(?:\s+-\s+(.+))?\.pdf$', re.I)

def fecha_git(ruta):
    try:
        out = subprocess.run(['git', 'log', '-1', '--format=%ct', '--', ruta], cwd=base,
                             capture_output=True, text=True).stdout.strip()
        return int(out or 0)
    except Exception:
        return 0

encontrados = {}
raros = []
for raiz, dirs, archivos in os.walk(base):
    dirs[:] = [d for d in dirs if not d.startswith('.')]
    for f in archivos:
        if not f.lower().endswith('.pdf'):
            continue
        rel = os.path.relpath(os.path.join(raiz, f), base).replace(os.sep, '/')
        m = pat.match(f)
        if not m:
            raros.append(rel); continue
        clave = f.lower()
        fecha = fecha_git(rel)
        if clave not in encontrados or fecha > encontrados[clave][0]:
            molde, denom, maq, ver = m.groups()
            encontrados[clave] = (fecha, {'molde': molde, 'denominacion': denom, 'maquina': int(maq),
                                          'version': ver or 'Principal', 'ruta': rel})
lista = sorted((v[1] for v in encontrados.values()), key=lambda x: x['ruta'])
with open(os.path.join(base, 'fichas.json'), 'w', encoding='utf-8') as fh:
    json.dump(lista, fh, ensure_ascii=False, indent=0)
print(f'{len(lista)} fichas')
for r in raros:
    print('NOMBRE NO RECONOCIDO:', r, file=sys.stderr)
