"""Download LUNORA from public GitHub Releases or rebuild from saved parts. Python 3.11+."""
import argparse, hashlib, json, os, re, shutil, time, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
BASE = Path(__file__).resolve().parent
URL = 'https://github.com/wsd465/lunora-5511/releases/download/v2.0/'
INDEX = '2664b2056455dd8ace0d13a6411b4996df372f1328b9ed761263f0f28cd95ff5'
SUMS = '24c35c65e6e6d3ec7cae1cb9f807baa215de0f612ad0da6605ef54709c35e5da'
def require(ok, message):
    if not ok:
        raise ValueError(message)
def sha(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()
def valid(p, item):
    return p.is_file() and p.stat().st_size == item['bytes'] and sha(p) == item['sha256']
def expected(directory):
    sums = directory / 'SHA256SUMS.txt'
    require(sha(sums) == SUMS, 'Unexpected project checksum list')
    result = {'SHA256SUMS.txt': SUMS}
    for line in sums.read_text('utf-8-sig').splitlines():
        value, name = line.split('  ',1)
        require(name not in result and re.fullmatch('[a-f0-9]{64}',value), name)
        result[name] = value
    require(len(result)==1529,'Unexpected file count')
    return result
def check(root):
    root = root.resolve()
    lookup = expected(root)
    for name, value in lookup.items():
        p = root/name
        require(p.resolve().is_relative_to(root) and p.is_file() and sha(p)==value, name)
    files = json.loads((root/'manifest.json').read_bytes())['files']
    require({f['path'] for f in files}==set(lookup)-{'manifest.json','SHA256SUMS.txt'},'Manifest mismatch')
    for f in files:
        require(f['sha256']==lookup[f['path']] and f['bytes']==(root/f['path']).stat().st_size,f['path'])
    for j in range(1,7):
        d = root/'04_render'/f'SH0{j}0'
        require(sorted(p.name for p in d.glob('*.png'))==[f'{i:04d}.png' for i in range(1,241)],d)
    print('PASS SHA256 | 1529 files | 6 shots | 1440 PNG | 8 Blender projects',flush=True)
def restore(out, local, jobs):
    idx = BASE/'parts.json'
    require(sha(idx)==INDEX,'Use parts.json from the same commit')
    volumes = json.loads(idx.read_bytes())
    require(len(volumes)==7 and sum(len(v['parts']) for v in volumes)==657,'Wrong release')
    out = out.resolve()
    root = out/'BB-0357'
    cache = out/'downloads'
    cache.mkdir(parents=True,exist_ok=True)
    require(not root.is_symlink() and not cache.is_symlink(),'Choose a fresh output directory')
    lookup = expected(BASE/'BB-0357')
    def fetch(item):
        name = item['name']
        p = (local or cache)/name
        if valid(p,item):
            return p
        if local:
            raise FileNotFoundError('Missing or corrupt part '+name)
        part = p.with_name(name+'.downloading')
        for retry in range(8):
            try:
                with urllib.request.urlopen(URL+name,timeout=180) as src,part.open('wb') as f:
                    shutil.copyfileobj(src,f,1024*1024)
                require(valid(part,item), name)
                os.replace(part,p)
                return p
            except (OSError, ValueError, EOFError):
                if retry==7:
                    raise
                time.sleep(5*(retry+1))
    seen = set()
    for v in volumes:
        arc = cache/v['name']
        if not valid(arc,v):
            with ThreadPoolExecutor(jobs) as pool:
                paths = list(pool.map(fetch,v['parts']))
            tmp = arc.with_suffix('.joining')
            with tmp.open('wb') as f:
                for path in paths:
                    with path.open('rb') as part:
                        shutil.copyfileobj(part,f,1024*1024)
            require(valid(tmp,v),arc.name)
            os.replace(tmp,arc)
        with zipfile.ZipFile(arc) as z:
            for item in z.infolist():
                rel = item.filename.removeprefix('BB-0357/')
                dest = root/rel
                require(item.filename.startswith('BB-0357/') and rel in lookup and rel not in seen and dest.resolve().is_relative_to(root),item.filename)
                seen.add(rel)
                if dest.exists():
                    require(sha(dest)==lookup[rel],f'Existing file differs: {rel}. Choose an empty directory.')
                    continue
                dest.parent.mkdir(parents=True,exist_ok=True)
                temp = dest.with_name(dest.name+'.restoring')
                require(not temp.is_symlink(),temp)
                with z.open(item) as src,temp.open('wb') as f:
                    shutil.copyfileobj(src,f,1024*1024)
                require(sha(temp)==lookup[rel],rel)
                temp.rename(dest)
            print('ZIP SHA256 OK',arc.name,len(z.infolist()),flush=True)
    require(seen==set(lookup),'Incomplete project')
    check(root)
if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path,nargs='?')
    parser.add_argument('--parts-dir',type=Path)
    parser.add_argument('--check',type=Path)
    parser.add_argument('--jobs',type=int,default=5,choices=range(1,25))
    args=parser.parse_args()
    if args.check:
        check(args.check)
    elif args.output:
        restore(args.output,args.parts_dir,args.jobs)
    else:
        parser.error('Specify an output directory or --check PATH')
