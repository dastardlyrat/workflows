"""Standard-library bootstrap. Never emits or executes product source."""
import argparse, hashlib, json, re
from pathlib import Path, PurePosixPath

REG = {
 'decisions': ('id status text', ''), 'authorities': ('id description',''),
 'contracts': ('id owner text','decisions resources'), 'phases': ('id description','depends_on'),
 'floors': ('id description',''),
 'units': ('id owner phase floor entry_gate exit_gate','decisions contracts depends_on outputs'),
 'tests': ('id kind scenario expected','units')}
ZONES={'GENERATED_SOURCE','GENERATED_CONFIG','GENERATED_TESTS','GENERATED_REPORTS'}

def require(ok, msg):
    if not ok: raise ValueError(msg)

def sha(data): return hashlib.sha256(data).hexdigest()
def canonical(o): return json.dumps(o,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
def pairs(items):
    out={}
    for k,v in items:
        require(k not in out,'duplicate JSON key: '+k); out[k]=v
    return out

def load(raw): return json.loads(raw,object_pairs_hook=pairs)
def token(x): return isinstance(x,str) and re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]*',x) is not None

def topo(records):
    remaining={k:set(v['depends_on']) for k,v in records.items()}; order=[]
    for k, deps in remaining.items(): require(deps <= records.keys(),f'unknown dependency: {k}')
    while remaining:
        ready=sorted(k for k,v in remaining.items() if not v)
        require(bool(ready),'dependency cycle')
        for k in ready: del remaining[k]; order.append(k)
        for deps in remaining.values(): deps.difference_update(ready)
    return order

def compile_bytes(raw):
    p=load(raw)
    require(isinstance(p,dict) and set(p)==set(REG)|{'format_version','project_id','status'},'invalid root keys')
    require(p['format_version']=='1.0' and token(p['project_id']) and p['status'] in ('UNCONFIGURED','DECLARED'),'invalid project header')
    maps={}
    for name,(scalar,lists) in REG.items():
        a,b=scalar.split(),lists.split(); m={}; maps[name]=m
        require(isinstance(p[name],list),f'{name}: not a list')
        for row in p[name]:
            require(isinstance(row,dict) and set(row)==set(a+b),f'{name}: invalid fields')
            for k in a: require(isinstance(row[k],str) and bool(row[k].strip()),f'{name}: invalid {k}')
            for k in b:
                v=row[k]; require(isinstance(v,list) and all(isinstance(x,str) and bool(x.strip()) for x in v) and len(v)==len(set(v)),f'{name}: invalid {k}')
            require(token(row['id']) and row['id'] not in m,f'{name}: invalid/duplicate ID'); m[row['id']]=row
    if p['status']=='UNCONFIGURED': require(p['project_id']=='UNCONFIGURED' and not any(maps.values()),'unconfigured scaffold must be empty')
    else: require(p['project_id']!='UNCONFIGURED' and all(maps.values()),'declared project must populate all registries')
    d,a,c,h,f,u,t=(maps[k] for k in REG)
    require(all(x['status'] in ('ACCEPTED','QUARANTINED') for x in d.values()),'invalid decision state')
    accepted={k for k,v in d.items() if v['status']=='ACCEPTED'}
    resources=set(); outputs=set()
    for v in c.values():
        require(v['owner'] in a and v['decisions'] and set(v['decisions'])<=accepted and v['resources'],'invalid contract authority/decision/resources')
        for r in v['resources']:
            require(token(r) and r.casefold() not in resources,'duplicate or invalid resource ownership'); resources.add(r.casefold())
    phase_order=topo(h); unit_order=topo(u)
    def ancestors(k):
        seen=set(); pending=list(h[k]['depends_on'])
        while pending:
            x=pending.pop()
            if x not in seen: seen.add(x); pending.extend(h[x]['depends_on'])
        return seen
    tests_by={k:[] for k in u}
    for k,v in t.items():
        require(v['kind'] in ('POSITIVE','NEGATIVE') and v['units'] and set(v['units'])<=u.keys(),'invalid test mapping')
        for uid in v['units']: tests_by[uid].append(k)
    for k,v in u.items():
        require(v['owner'] in a and v['phase'] in h and v['floor'] in f,'unknown unit owner/phase/floor')
        require(v['decisions'] and set(v['decisions'])<=accepted and v['contracts'] and set(v['contracts'])<=c.keys(),'unknown/quarantined unit authority')
        for cid in v['contracts']:
            require(c[cid]['owner']==v['owner'] and set(c[cid]['decisions'])<=set(v['decisions']),'contract ownership or decision mismatch')
        for dep in v['depends_on']: require(u[dep]['phase'] in ancestors(v['phase'])|{v['phase']},'unit dependency contradicts phase graph')
        require({t[tid]['kind'] for tid in tests_by[k]}=={'POSITIVE','NEGATIVE'},'missing positive or negative test')
        require(bool(v['outputs']),'missing output scope')
        for path in v['outputs']:
            parts=path.split('/'); pp=PurePosixPath(path)
            require(len(parts)>=2 and parts[0] in ZONES and not pp.is_absolute() and all(token(x) and x not in ('.','..') and not x.endswith('.') and x.split('.')[0].upper() not in {'CON','PRN','AUX','NUL',*[f'COM{i}' for i in range(1,10)],*[f'LPT{i}' for i in range(1,10)]} for x in parts),'unsafe output path')
            key=path.casefold(); require(not any(key==o or key.startswith(o+'/') or o.startswith(key+'/') for o in outputs),'overlapping output paths'); outputs.add(key)
    # Order all units by phase topological order, retaining intra-phase dependency order.
    unit_order.sort(key=lambda k:phase_order.index(u[k]['phase']))
    model={'format_version':'1.0','input_sha256':sha(raw),'compiler_sha256':sha(Path(__file__).read_bytes()),'project':p,'phase_order':phase_order,'unit_order':unit_order,'test_map':{k:sorted(v) for k,v in tests_by.items()},'emission_policy':'BLOCKED'}
    model['model_sha256']=sha(canonical(model))
    blueprint={'model_sha256':model['model_sha256'],'units':[{'id':k,'phase':u[k]['phase'],'floor':u[k]['floor'],'owner':u[k]['owner'],'tests':sorted(tests_by[k]),'outputs':u[k]['outputs'],'emission_allowed':False} for k in unit_order]}
    queue={'model_sha256':model['model_sha256'],'status':'BLOCKED','reason':'No trusted emission executor or authorization mechanism implemented','units':[{'id':k,'status':'BLOCKED','emission_allowed':False} for k in unit_order]}
    return {name:json.dumps(obj,indent=2,sort_keys=True,ensure_ascii=False).encode()+b'\n' for name,obj in [('SHADOW_MODEL.json',model),('BUILDING_BLUEPRINT.json',blueprint),('EMISSION_QUEUE.json',queue)]}

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('action',choices=['compile','verify']); ap.add_argument('--scaffold',type=Path,required=True); ap.add_argument('--out',type=Path,required=True); args=ap.parse_args()
    try:
        result=compile_bytes(args.scaffold.read_bytes()); out=args.out.resolve(); root=Path(__file__).resolve().parents[2]
        require(not any(out==root/z or root/z in out.parents for z in ('100_SCAFFOLD','200_SHADOW','300_BUILDING')),'output in controlled structure')
        if args.action=='compile':
            require(not args.out.exists() and not args.out.is_symlink(),'output directory must be new'); out.mkdir(parents=True)
            for name,data in result.items(): (out/name).write_bytes(data)
        else:
            require(out.is_dir() and not args.out.is_symlink() and {x.name for x in out.iterdir()}==set(result),'output inventory mismatch')
            for name,data in result.items(): require((out/name).is_file() and not (out/name).is_symlink() and (out/name).read_bytes()==data,'output drift: '+name)
        print('PASS — bootstrap only; emission blocked')
    except (ValueError,OSError,TypeError,KeyError) as e: ap.exit(1,f'BLOCKED: {e}\n')
if __name__=='__main__': main()
