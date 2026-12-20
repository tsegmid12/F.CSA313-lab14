#!/usr/bin/env python3
import csv, re, sys, unicodedata
from collections import Counter
from datetime import date
AS_OF=date(2026,9,1)
REQUIRED=('staff_id','lastname','firstname','unit_id','unit_name','job_title','education','email','hire_date','updated_at')
TITLES={'Профессор','Дэд профессор','Ахлах багш','Багш','Туслах багш','Мэргэжилтэн','Ахлах мэргэжилтэн','Нягтлан бодогч','Номын санч','Инженер','Менежер'}
EMPTY={'','-','0','мэдээлэл байхгүй'}
def load(path):
    with open(path,encoding='utf-8-sig',newline='') as f:return [(i,r) for i,r in enumerate(csv.DictReader(f),2)]
def check_uniqueness(rows):
    out=[]; seen=set(); ids={}
    for n,r in rows:
        k=tuple(r.values()); sid=r.get('staff_id',''); person=(r.get('lastname',''),r.get('firstname',''))
        if k in seen:out.append((n,'U1 яг ижил мөр'))
        seen.add(k)
        if sid in ids and ids[sid]!=person:out.append((n,'U2 staff_id өөр хүнд давхар'))
        ids.setdefault(sid,person)
    return out
def check_completeness(rows):
    out=[]
    for n,r in rows:
        for f,v in r.items():
            clean=v.strip().lower()
            if f in REQUIRED and clean=='':out.append((n,f'C1 {f} утгагүй'))
            elif clean in EMPTY and (f in REQUIRED or clean):out.append((n,f'C1 {f} placeholder утга'))
    return out
def check_validity(rows):
    out=[]
    for n,r in rows:
        e=r.get('email','').strip()
        if e and (e.count('@')!=1 or not re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@.]+',e)):out.append((n,'V1 и-мэйлийн формат/тоо буруу'))
        for f,p,c in [('staff_id',r'S\d{5}','V2'),('ext_phone',r'\d{4}','V3'),('room',r'\d{3}[а-я]?','V4')]:
            v=r.get(f,'').strip()
            if v and f=='staff_id' and not re.fullmatch(p,v):out.append((n,f'{c} {f} формат буруу'))
            elif v and f!='staff_id' and v.lower() not in EMPTY and not re.fullmatch(p,v):out.append((n,f'{c} {f} формат буруу'))
        for f in ('hire_date','updated_at'):
            v=r.get(f,'').strip()
            if v:
                try:d=date.fromisoformat(v)
                except ValueError:out.append((n,f'V5 {f} YYYY-MM-DD биш'));continue
                if d.isoformat()!=v:out.append((n,f'V5 {f} YYYY-MM-DD биш'))
                elif f=='hire_date' and d>AS_OF:out.append((n,'V6 hire_date as-of-оос хойш'))
    return out
def check_consistency(rows):
    out=[]
    for n,r in rows:
        for f in ('lastname','firstname'):
            v=r.get(f,'')
            invalid=any(ch!='-' and not (unicodedata.category(ch).startswith('L') and 'CYRILLIC' in unicodedata.name(ch,'')) for ch in v)
            if v and invalid:out.append((n,f'S1 {f} кирилл биш тэмдэгт эсвэл зайтай'))
        if r.get('job_title') and r['job_title'] not in TITLES:out.append((n,'S2 job_title жагсаалтад алга'))
        if r.get('education') and r['education'] not in {'Бакалавр','Магистр','Доктор'}:out.append((n,'S3 education жагсаалтад алга'))
    return out
def check_accuracy(rows,units):
    out=[]
    for n,r in rows:
        u=r.get('unit_id','')
        if u and u not in units:out.append((n,'A1 unit_id лавлахад байхгүй'))
        elif u and r.get('unit_name') and r['unit_name']!=units[u]:out.append((n,'A2 unit_name лавлахтай таарахгүй'))
    return out
def check_timeliness(rows):
    out=[]
    for n,r in rows:
        try:old=date.fromisoformat(r.get('updated_at',''))<date(2024,9,1)
        except ValueError:continue
        if old:out.append((n,'T1 updated_at < 2024-09-01 хуучирсан'))
    return out
def k_anonymity(rows,qi=('unit_id','job_title','education')):
    counts=Counter(tuple(r.get(k,'') for k in qi) for _,r in rows)
    return [n for n,r in rows if counts[tuple(r.get(k,'') for k in qi)]==1]
DIMENSIONS=[('Uniqueness',check_uniqueness),('Completeness',check_completeness),('Validity',check_validity),('Consistency',check_consistency),('Accuracy',check_accuracy),('Timeliness',check_timeliness)]
def run(staff_path,units_path):
    rows=load(staff_path);units={r['unit_id']:r['unit_name'] for _,r in load(units_path)};summary={};total=len(rows)
    for d,f in DIMENSIONS:
        found=f(rows,units) if d=='Accuracy' else f(rows);print(f'\n== {d} ==')
        for n,w in found:print(f'  Мөр {n}: {w}')
        summary[d]=len({n for n,_ in found})
    print(f'\nДҮГНЭЛТ (нийт {total} мөр)\n{"Хэмжүүр":<14}{"Зөрчилтэй мөр":>15}{"Оноо":>9}')
    for d,_ in DIMENSIONS:print(f'{d:<14}{summary[d]:>15}{100*(total-summary[d])/total:>8.1f}%')
    print(f'\nk-anonymity (unit_id, job_title, education): ганц таарах (k=1) мөр — {len(k_anonymity(rows))}')
    return summary
if __name__=='__main__':
    if len(sys.argv)!=3:sys.exit('Хэрэглээ: python check_staff.py staff.csv units.csv')
    run(sys.argv[1],sys.argv[2])
