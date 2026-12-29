"""Kobo-változat építése a nyilvános szótár adatából: python -X utf8 kobo.py <dictgen.exe útvonala>
A szócikkek szövege ugyanaz, mint a Kindle-változaté, mert az epites.py állítja elő.
Kimenet: dicthtml-en-hu.zip. A dictgen innen van: github.com/pgaskin/dictutil"""
import sys,os,re,html,subprocess,tempfile,zipfile
ITT=os.path.dirname(os.path.abspath(__file__)); KI=os.path.join(ITT,'dicthtml-en-hu.zip')
import epites as e
MINTA=re.compile(r'<idx:entry [^>]*><idx:orth value="[^"]*"><b>.*?</b>(.*?)</idx:orth>(.*)</idx:entry><hr/>\n',re.S)
NEVJEGY=('angol-magyar szótár','','<div>2.2, Kobo-változat, 2026. december. 235 ezer szó.</div><div>Források: FreeDict English-Hungarian (Vonyó Attila, GPL), angol és magyar Wikiszótár (CC BY-SA, a kaikki.org feldolgozásával), a magyar Wikipédia címszópárjai (CC BY-SA), Tatoeba példamondatok (CC BY 2.0), saját kiegészítések. Szabadon használható a GNU GPL 3.0 szerint.</div><div>github.com/Mrlouder/angol-magyar-kindle-szotar</div>',[])
def szocikkek():
    """(címszó, kiejtés, törzs HTML, alakok) minden szóra, a rövidebb címszavak elöl"""
    e.betolt(); e.low.clear()
    for w in e.E: e.low.setdefault(w.lower(),[]).append(w)
    fej={w.lower() for w in e.al}        # a Kobo kisbetűsíti az alakokat: ami így önálló címszó, az kimarad (A többese As, de az as külön szó)
    for w in sorted(e.al,key=lambda w:(len(w),e.key(w))):
        inf,b=MINTA.fullmatch(e.entry(w)).groups()
        ip,d,torzs=b.partition('<div>')
        yield w,ip.strip(),d+torzs,[a for a in dict.fromkeys(html.unescape(x).lower() for x in re.findall(r'<idx:iform value="([^"]*)"',inf)) if a not in fej]
    yield NEVJEGY
def ujracsomagol(f):
    """A dictgen a méreteket az adat mögé írja a zipben (data descriptor). A bevált Kobo-szótárakban elöl vannak, ezért átírjuk. A tartalom nem változik."""
    z=zipfile.ZipFile(f); D=[(n,z.read(n)) for n in z.namelist()]; z.close()
    with zipfile.ZipFile(f,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as o:
        for n,b in D:
            i=zipfile.ZipInfo(n,(2026,12,29,0,0,0)); i.compress_type=zipfile.ZIP_DEFLATED; i.create_system=3; i.external_attr=0o100644<<16; o.writestr(i,b,compresslevel=9)
if __name__=='__main__':
    T=tempfile.mkdtemp(prefix='kobo-'); df=os.path.join(T,'szotar.df'); n=0
    with open(df,'w',encoding='utf8',newline='\n') as o:
        for w,ip,torzs,alakok in szocikkek():
            assert '\n' not in w+ip+torzs and '\n' not in ''.join(alakok),w
            o.write(f'@ {w}\n'+(f': {html.unescape(ip)}\n' if ip else '')+''.join(f'& {a}\n' for a in alakok)+f'<html>{torzs}\n\n'); n+=1
    print(n,'szócikk',round(os.path.getsize(df)/1e6,1),'MB',df)
    r=subprocess.run([sys.argv[1],'-o',KI,df],capture_output=True); print(r.stdout.decode('utf8','replace')[-1500:],r.stderr.decode('utf8','replace')[-1500:])
    if r.returncode: sys.exit('A dictgen hibával állt le')
    ujracsomagol(KI)
    print('Kész:',KI,os.path.getsize(KI))
