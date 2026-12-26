import pymupdf,glob,hashlib,re,os
os.makedirs('build/txt',exist_ok=True); seen={}
for f in sorted(glob.glob('sources/*/*.[pP][dD][fF]')):
    h=hashlib.md5(open(f,'rb').read()).hexdigest()
    try: d=pymupdf.open(f)
    except Exception as e: print(f,'ERR',e); continue
    t='\n\f'.join(p.get_text() for p in d)
    open('build/txt/'+f.split('/')[1]+'__'+os.path.basename(f)+'.txt','w').write(t)
    k=hashlib.md5(re.sub(r'\s','',t).encode()).hexdigest()
    m=re.search(r'20\d\d\. ?\w+\.? ?\d*',t)
    print(f[8:],len(d),'p',len(t),'ch',m and m[0],'DUP '+seen[k] if k in seen and len(t)>200 else ''); seen.setdefault(k,f[8:])
