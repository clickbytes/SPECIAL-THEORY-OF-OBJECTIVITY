import json,concurrent.futures,urllib.request,pathlib,zlib,time,sys
meta=json.load(open('lhcb-400-meta.json'))['metadata']['files'];base='https://opendata.cern.ch/record/lhcb-400/files/';dir=pathlib.Path('lhcb400')
# First fixed 35 numbered files (every fifth), with #1 checked separately. No fitting drives selection.
files=sorted(meta,key=lambda x:int(x['key'].split('_')[-1].split('.')[0]));subset=[f for j,f in enumerate(files) if j%5!=0] if "--holdout" in sys.argv else files[::5]
def get(f):
 p=dir/f['key']; expected=int(f['checksum'].split(':')[1],16)
 if not p.exists() or zlib.adler32(p.read_bytes())!=expected:
  for attempt in range(2):
   try:
    with urllib.request.urlopen(base+f['key'],timeout=45) as h: b=h.read()
    if len(b)!=f['size'] or zlib.adler32(b)!=expected: raise ValueError('checksum/size')
    p.write_bytes(b);break
   except Exception as e:
    if attempt==1:return (f['key'],False,str(e))
    time.sleep(2)
 return (f['key'],True,p.stat().st_size)
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as e:
 for r in e.map(get,subset): print(r,flush=True)
