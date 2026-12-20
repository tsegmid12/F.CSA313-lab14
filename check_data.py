from __future__ import annotations
import csv, re, sys
from collections import Counter

def check(path):
    with open(path, newline='', encoding='utf-8-sig') as f: rows=list(csv.DictReader(f))
    problems=[]
    expected={'name','email','age','country','role'}
    for n,r in enumerate(rows,2):
        for key in expected:
            if not r.get(key,'').strip(): problems.append((n,'хоосон талбар: '+key))
        e=r.get('email','').strip()
        if e and not re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@.]+',e): problems.append((n,'и-мэйлийн формат буруу: '+e))
        try: age=int(r.get('age',''))
        except ValueError: age=None
        if age is not None and not 0<age<120: problems.append((n,'нас мужаас гадуур: '+str(age)))
    counts=Counter(r.get('email','').strip().lower() for r in rows if r.get('email','').strip())
    for n,r in enumerate(rows,2):
        e=r.get('email','').strip().lower()
        if e and counts[e]>1: problems.append((n,'давхардсан и-мэйл: '+e))
    return rows,problems
if __name__=='__main__':
    rows,problems=check(sys.argv[1]);print(f'Мөрийн тоо: {len(rows)}')
    for n,p in problems:print(f'Мөр {n}: {p}')
    if not problems:print('Асуудал илрээгүй')
    sys.exit(bool(problems))
