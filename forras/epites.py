"""A Kindle-szótár újraépítése: python epites.py
Új szó: írd be a kezi_szavak.txt-be (szleng: szleng.txt), majd futtasd ezt. A teljes felülíráshoz: kezi_javitasok.txt."""
import os,html,re,shutil,sys
import json,lzma,subprocess,tempfile
LAB={'noun':'fn','verb':'ige','adj':'mn','adv':'hsz','name':'tul.','pron':'nm','prep':'elölj.','postp':'elölj.','conj':'ksz','intj':'isz','det':'det.','article':'det.','num':'szn','abbrev':'röv.','phrase':'kif.','contraction':'röv.','particle':'part.','prep_phrase':'kif.','proverb':'kif.'}
CODE={'num':'num','pr':'prep','n':'noun','v':'verb','a':'adj','d':'adv','i':'intj','p':'phrase','c':'conj','det':'det','pron':'pron'}
def hand(f):
    R={}
    for l in open(f,encoding='utf8'):
        l=l.strip()
        if not l or l[0]=='#': continue
        w,r=l.split('=',1); R[w]=[(CODE[g.split(':',1)[0].strip()],g.split(':',1)[1].strip()) for g in r.split(' | ')]
    return R
def szleng(f):
    """szó=kód:fordítás | kód!:durva fordítás -> [('noun|sz' vagy 'noun|d', szöveg)]"""
    R={}
    for l in open(f,encoding='utf8'):
        l=l.strip()
        if not l or l[0]=='#': continue
        w,r=l.split('=',1); G=[]
        for g in r.split(' | '):
            c,t=g.split(':',1); c=c.strip(); G.append((CODE[c.rstrip('!')]+('|d' if c.endswith('!') else '|sz'),t.strip()))
        R[w]=G
    return R
def hozzafuz(old,G):
    """szleng jelentések a szócikk végére, ismétlés nélkül"""
    old=[tuple(x) for x in old]; have={x.strip().lower() for _,t in old for x in re.split('[,;] ',t)}
    for p,t in G:
        if any((p,t)==x for x in old): continue
        if old and '(' not in t: t=', '.join(x for x in re.split('[,;] ',t) if x.strip().lower() not in have)
        if t: old.append((p,t))
    return old
def lab(p):
    p,_,j=p.partition('|'); return ', '.join(x for x in (LAB.get(p,''),{'sz':'szleng','d':'durva'}.get(j,'')) if x)
def betolt():
    global A,E,D,IF,PTR,PH,top,ipa,EX,out,al
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    A=json.load(lzma.open('szotar_adat.json.xz','rt',encoding='utf8')); E,D,IF,PTR,PH,top,ipa=(A[k] for k in('E','D','IF','PTR','PH','top','ipa'))
    for w,G in hand('kezi_szavak.txt').items():      # az új fordítások a meglévők elé kerülnek
        old=[tuple(x) for x in E.get(w,[])]; E[w]=G+[x for x in old if x not in G]; D.pop(w,None); top[w]=9
    for w,G in hand('kezi_javitasok.txt').items(): E[w]=G; D.pop(w,None); top[w]=20
    for w,G in szleng('szleng.txt').items(): E[w]=hozzafuz(E.get(w,[]),G); D.pop(w,None); top.setdefault(w,3)
    EX=A.get('EX',{})
    alap={f:b for b,s in IF.items() for f in s}      # frissen felvett szó, ami egyben ragozott alak: mutató az alapszóra
    for w in E:
        if w in alap and w not in PTR and alap[w] in E: PTR[w]=[(0,alap[w],'ragozott alak',None)]
    al=set(E)|set(D); IF={b:[f for f in s if f not in al] for b,s in IF.items()}
    out=tempfile.mkdtemp(prefix='kindle-szotar-')
es=lambda s:html.escape(s,quote=True)
NS='<html xmlns:math="http://exslt.org/math" xmlns:mbp="https://kindlegen.s3.amazonaws.com/AmazonKindlePublishingGuidelines.pdf" xmlns:idx="https://kindlegen.s3.amazonaws.com/AmazonKindlePublishingGuidelines.pdf" xmlns:xs="http://www.w3.org/2001/XMLSchema"><head><meta http-equiv="Content-Type" content="text/html; charset=utf-8"/></head><body>'
def key(w): 
    import unicodedata
    k=unicodedata.normalize('NFD',w.lower()); return re.sub(r'[^a-z0-9 ]','',k),w
low={}
def brief(b,pos=None,n=6):
    g=E[b]; t=next((t for p,t in g if p==pos),g[0][1]); return ', '.join(re.split(r'[,;] ',t)[:n])
def variants(f):
    return [f,f.replace("'","’")] if "'" in f else [f]
def entry(w):
    forms=[]
    for f in [w]+sorted(IF.get(w,())):
        forms+= [v for v in variants(f) if v!=w]
    forms=list(dict.fromkeys(forms))[:200]
    inf='<idx:infl>'+''.join(f'<idx:iform value="{es(f)}"/>' for f in forms)+'</idx:infl>' if forms else ''
    ip=ipa.get(w) or ipa.get(w.lower()); ip=f' {es(ip)}' if ip and ' ' not in w and len(ip)<30 else ''
    B=[]
    if w in E:
        for p,t in E[w]:
            l=lab(p); B.append(f'<div>{"<i>"+l+"</i> " if l else ""}{es(t)}</div>')
        ptr=[];seen=set()
        for z,b,k,p in sorted(map(tuple,PTR.get(w,()))):
            if b in seen or b not in E: continue
            seen.add(b); ptr.append(f'<div>→ <b>{es(b)}</b> ({k}): {es(brief(b,p))}</div>')
        ptr=ptr[:2]      # többes szám és múlt idő: elöl az alapszó
        B=ptr+B if ptr and top.get(w,0)<20 and (top.get(w,0)<6 or any(k.startswith('tsz') or 'múlt' in k for _,_,k,_ in PTR[w])) else B+ptr
        for o in low[w.lower()]:
            if o!=w and ' ' not in w: B.append(f'<div><b>{es(o)}</b>: {es(brief(o,None,4))}</div>')
        for a,b in EX.get(w,()): B.append(f'<div>▸ {es(a)} <i>{es(b)}</i></div>')
        if w in PH and ' ' not in w: B.append('<div>• '+' • '.join(f'<b>{es(p)}</b>: {es(t)}' for _,p,t in PH[w])+'</div>')
    else:
        G,sy=D[w]
        if sy: B.append(f'<div>≈ {es(sy)}</div>')
        for p,t in G: B.append(f'<div><i>{lab(p)} (angolul)</i> {es(t)}</div>')
    return f'<idx:entry name="en" scriptable="yes" spell="yes"><idx:orth value="{es(w)}"><b>{es(w)}</b>{inf}</idx:orth>{ip}{"".join(B)}</idx:entry><hr/>\n'
if __name__=='__main__':
    betolt()
    for w in E: low.setdefault(w.lower(),[]).append(w)
    W=sorted(set(E)|set(D),key=key); N=8000; files=[]
    for i in range(0,len(W),N):
        f=f's{i//N:03}.html'; files.append(f)
        with open(f'{out}/{f}','w',encoding='utf8') as o:
            o.write(NS+'<mbp:frameset>\n'); o.writelines(map(entry,W[i:i+N])); o.write('</mbp:frameset></body></html>')
    n1,n2,n3=len(E),len(D),sum(map(len,IF.values()))
    ft=lambda n:f'{n:,}'.replace(',',' ')
    open(f'{out}/cim.html','w',encoding='utf8').write(NS+f'''<h1>Angol-magyar szótár</h1><h3>2.2, bővített kiadás, 2026. december</h3>
<p>{ft(n1)} magyarra fordított címszó, további {ft(n2)} ritka szó rövid angol magyarázattal, {ft(n3)} ragozott alak.</p>
<h3>Rövidítések</h3><p>fn: főnév, ige, mn: melléknév, hsz: határozószó, nm: névmás, elölj.: elöljáró, ksz: kötőszó, isz: indulatszó, szn: számnév, det.: névelő, determináns, tul.: tulajdonnév, röv.: rövidítés, kif.: kifejezés, tsz.: többes szám. → a szó egy másik szó ragozott alakja. ≈ rokon értelmű szó. ▸ példamondat. • kifejezések. szleng, durva: így jelölve. (angolul): nincs magyar megfelelő az adatokban, angol magyarázat olvasható. sg: vmi, sy: vki.</p>
<h3>Források</h3><p>FreeDict English-Hungarian (Vonyó Attila, GPL), angol és magyar Wikiszótár (CC BY-SA, a wiktextract / kaikki.org feldolgozásával), a magyar Wikipédia címszópárjai (CC BY-SA), példamondatok: Tatoeba (tatoeba.org, CC BY 2.0), saját kiegészítések.</p><p>Szabadon használható és továbbadható a GNU GPL 3.0 szerint. Letöltés és forrás: github.com/Mrlouder/angol-magyar-kindle-szotar</p></body></html>''')
    man=''.join(f'<item id="i{k}" href="{f}" media-type="application/xhtml+xml"/>' for k,f in enumerate(['cim.html']+files))
    cov='<item id="cover" href="cover.jpg" media-type="image/jpeg" properties="cover-image"/>'
    open(f'{out}/szotar.opf','w',encoding='utf8').write(f'''<?xml version="1.0" encoding="utf-8"?>
<package version="2.0" xmlns="http://www.idpf.org/2007/opf" unique-identifier="uid"><metadata xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:opf="http://www.idpf.org/2007/opf"><dc:title>Angol-magyar szótár 2.2</dc:title><dc:language>en</dc:language><dc:identifier id="uid">angol-magyar-kindle-szotar-2-2</dc:identifier><dc:creator>Angol-magyar szótár</dc:creator><dc:date>2026-12-28</dc:date><meta name="cover" content="cover"/><x-metadata><DictionaryInLanguage>en</DictionaryInLanguage><DictionaryOutLanguage>hu</DictionaryOutLanguage><DefaultLookupIndex>en</DefaultLookupIndex></x-metadata></metadata>
<manifest>{cov}{man}</manifest><spine>{''.join(f'<itemref idref="i{k}"/>' for k in range(len(files)+1))}</spine></package>''')
    try:
        from PIL import Image,ImageDraw,ImageFont
        im=Image.new('RGB',(1200,1800),'white'); d=ImageDraw.Draw(im); F=lambda s:ImageFont.truetype('C:/Windows/Fonts/georgiab.ttf',s)
        d.rectangle((60,60,1140,1740),outline='black',width=12); d.text((600,560),'ANGOL',font=F(170),fill='black',anchor='mm'); d.text((600,760),'MAGYAR',font=F(170),fill='black',anchor='mm'); d.line((300,900,900,900),fill='black',width=8); d.text((600,1010),'szótár',font=F(110),fill='black',anchor='mm'); d.text((600,1560),'2.2 bővített kiadás',font=F(64),fill='black',anchor='mm')
        im.save(f'{out}/cover.jpg',quality=88)
    except ImportError: print('nincs PIL')
    print(len(W),len(files),sum(os.path.getsize(f'{out}/{f}') for f in files)/1e6,'MB')
    r=subprocess.run([os.path.abspath('kindlegen.exe'),'szotar.opf','-c1','-dont_append_source','-o','szotar.mobi'],cwd=out,capture_output=True)
    if not os.path.exists(out+'/szotar.mobi'): sys.exit(r.stdout.decode('utf8','replace')[-3000:])
    shutil.move(out+'/szotar.mobi','../Angol-magyar-szotar.mobi'); shutil.rmtree(out,ignore_errors=True); print('Kész: Angol-magyar-szotar.mobi')
