"""Local, deterministic todo workflow. Python 3.11+, standard library only."""
import argparse
import collections
import contextlib
import copy
import hashlib
import json
import os
import pathlib
import re
import sys
import uuid
from datetime import datetime, timezone

HOME = pathlib.Path(__file__).resolve().parent
STATES = {'pending','done','deferred','blocked','review','proposed','partial','rejected'}
MAP = {'open':'pending','question':'review','human-review':'review','source-review':'review','proposed':'proposed','deferred':'deferred','blocked':'blocked','partial':'partial'}
MARKER = re.compile(r'(?m)^(- \[)([ xX])(\] \*\*([A-Z0-9-]+)\b)')

def now(): return datetime.now(timezone.utc).isoformat()
def digest(raw): return hashlib.sha256(raw).hexdigest()
def encode(data): return (json.dumps(data,ensure_ascii=False,indent=2)+'\n').encode('utf-8')
def no_duplicates(pairs):
    result={}
    for key,value in pairs:
        if key in result: raise ValueError('Duplicate JSON key: '+key)
        result[key]=value
    return result
def load(path): return json.loads(pathlib.Path(path).read_text(encoding='utf-8-sig'),object_pairs_hook=no_duplicates)
def atomic(path,raw):
    path=pathlib.Path(path);path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_name(path.name+'.'+uuid.uuid4().hex+'.tmp')
    try:
        with tmp.open('xb') as stream: stream.write(raw);stream.flush();os.fsync(stream.fileno())
        os.replace(tmp,path)
    finally:
        if tmp.exists():tmp.unlink()

class Workspace:
    def __init__(self,root=HOME):
        self.root=pathlib.Path(root).resolve()
        self.manifest=load(self.root/'meta-package.json')
        if self.manifest.get('schema_version')!=1 or self.manifest.get('todo_root')!='..':raise ValueError('Unsupported project descriptor')
        self.todo=self.root.parent.resolve();self.registry=self.root/'state/registry.json'
    def board(self,project):
        if project=='general':p=self.todo/'GENERAL_TODO.md'
        elif project=='workspace-workflow-meta':p=self.root/'TODO.md'
        else:
            if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',project):raise ValueError('Invalid project identity')
            p=self.todo/'projects'/project/'TODO.md'
        if not p.resolve().is_relative_to(self.todo) or p.is_symlink():raise ValueError('Board escapes workspace boundary')
        return p
    def read_registry(self):
        data=load(self.registry)
        if data.get('schema_version')!=1:raise ValueError('Unsupported registry schema')
        ids=set()
        for task in data['tasks']:
            if task['id'] in ids or not re.fullmatch(r'[A-Z0-9-]+',task['id']):raise ValueError('Invalid or duplicate task identity')
            if task['state'] not in STATES:raise ValueError('Invalid workflow state')
            self.board(task['project']);ids.add(task['id'])
        return data
    def interrupted(self):
        found=[]
        for path in (self.root/'state/checkpoints').glob('*/transaction.json'):
            journal=load(path)
            if journal.get('status') in ('prepared','interrupted'):found.append(path.parent.name)
        return found
    @contextlib.contextmanager
    def lock(self):
        self.registry.parent.mkdir(parents=True,exist_ok=True);p=self.root/'state/write.lock'
        try:fd=os.open(p,os.O_CREAT|os.O_EXCL|os.O_WRONLY)
        except FileExistsError:raise ValueError('Workflow write lock exists. Check for a running process or interrupted transaction before removing it.')
        try:
            os.write(fd,encode({'pid':os.getpid(),'created':now()}));os.close(fd)
            if self.interrupted():raise ValueError('Interrupted checkpoint requires recovery review before another write: '+', '.join(self.interrupted()))
            yield
        finally:p.unlink(missing_ok=True)
    def commit(self,changes,event):
        """Retain before/after bytes and refuse detected concurrent edits."""
        tx=self.root/'state/checkpoints'/uuid.uuid4().hex;tx.mkdir(parents=True)
        records=[]
        for n,(p,expected,new) in enumerate(changes):
            p=pathlib.Path(p)
            if p!=self.registry and p not in [self.board('general'),self.board('workspace-workflow-meta'),*[self.board(s) for s in load(self.todo/'tasks.json')['projects']]]:raise ValueError('Write target is not an admitted registry or board')
            if p.resolve()!=p.absolute() or not p.resolve().is_relative_to(self.todo):raise ValueError('Write target traverses a link or escapes the workspace')
            previous=p.read_bytes() if p.exists() else None
            if (digest(previous) if previous is not None else None)!=expected:raise ValueError('Concurrent change before checkpoint: '+str(p))
            if previous is not None:(tx/f'{n}.before').write_bytes(previous)
            (tx/f'{n}.after').write_bytes(new)
            records.append({'target':str(p),'before_sha256':expected,'after_sha256':digest(new),'before':f'{n}.before' if previous is not None else None,'after':f'{n}.after'})
        journal={'schema_version':1,'created':now(),'event':event,'status':'prepared','files':records,'applied':[]}
        atomic(tx/'transaction.json',encode(journal))
        try:
            for record,(_,expected,new) in zip(records,changes):
                p=pathlib.Path(record['target']);current=p.read_bytes() if p.exists() else None
                if (digest(current) if current is not None else None)!=expected:raise ValueError('Concurrent change during commit: '+str(p))
                atomic(p,new);journal['applied'].append(str(p));atomic(tx/'transaction.json',encode(journal))
            journal['status']='complete';atomic(tx/'transaction.json',encode(journal))
        except Exception:
            journal['status']='interrupted';atomic(tx/'transaction.json',encode(journal));raise
        return tx.name
    def init(self):
        with self.lock():
            if self.registry.exists():raise ValueError('Registry already exists; initialization never overwrites it')
            snapshot=load(self.todo/'tasks.json');pins=load(self.todo/'_scan/selected-sources.json')
            projects=copy.deepcopy(snapshot['projects']);projects['general']={'name':'General','origin':'New assistant-generated collection follow-ups.'}
            tasks=copy.deepcopy(snapshot['tasks']);general=self.board('general').read_text(encoding='utf-8')
            for i,line in enumerate(general.splitlines()):
                m=re.match(r'- \[([ xX])\] \*\*(GEN-\d+)\s+[^*]+\*\*\s*[—-]\s*(.*)',line)
                if m:tasks.append({'id':m[2],'project':'general','text':m[3],'status':'source-review' if m[2]=='GEN-001' else 'blocked','section':'Collection follow-ups','source':self.board('general').as_posix(),'source_line':i+1,'detail':[]})
            ids=set();boards={p:self.board(p).read_text(encoding='utf-8') for p in projects}
            for task in tasks:
                if task['id'] in ids:raise ValueError('Duplicate task identity: '+task['id'])
                ids.add(task['id']);matches=[m for m in MARKER.finditer(boards[task['project']]) if m[4]==task['id']]
                if len(matches)!=1:raise ValueError('Task board marker missing or duplicated: '+task['id'])
                checked=matches[0][2].lower()=='x';task['state']='done' if checked else MAP[task['status']]
                task['last_board_checked']=checked;task['history']=[]
            data={'schema_version':1,'created':now(),'generation':1,'input_snapshot_sha256':digest((self.todo/'tasks.json').read_bytes()),'projects':projects,'source_pins':pins,'tasks':tasks}
            checkpoint=self.commit([(self.registry,None,encode(data))],{'action':'initialize','tasks':len(tasks)})
            return {'initialized':len(tasks),'projects':len(projects),'checkpoint':checkpoint}
    def source_facts(self,data):
        facts={}
        for pin in data['source_pins']:
            p=pathlib.Path(pin['path'])
            try:raw=p.read_bytes();facts[pin['path']]={'source_missing':False,'source_changed':digest(raw)!=pin['sha256']}
            except OSError:facts[pin['path']]={'source_missing':True,'source_changed':False}
        return facts
    def evaluate(self):
        data=self.read_registry();rules=load(self.root/'rules/workflow-rules.json');sources=self.source_facts(data);boards={};results=[]
        for project in data['projects']:
            try:boards[project]=list(MARKER.finditer(self.board(project).read_text(encoding='utf-8')))
            except OSError:boards[project]=[]
        for task in data['tasks']:
            origin=data['projects'][task['project']].get('origin','')
            found=[m for m in boards[task['project']] if m[4]==task['id']]
            fact={'state':task['state'],'origin_review':'review required:' in origin.casefold(),'board_error':len(found)!=1,'source_missing':False,'source_changed':False}
            fact.update(sources.get(task['source'],{}))
            if len(found)==1:fact['board_checked']=found[0][2].lower()=='x';fact['unsynchronized_checkbox']=fact['board_checked']!=(task['state']=='done')
            matched=[]
            for rule in rules['rules']:
                if rule['field'] not in {'board_error','source_missing','source_changed','origin_review','state'}:raise ValueError('Unsupported rule predicate')
                if fact.get(rule['field'])==rule['equals']:matched.append(rule)
            matched.sort(key=lambda r:(r['priority'],r['id']));winner=matched[0] if matched else rules['default']
            results.append({'id':task['id'],'project':task['project'],'state':task['state'],'decision':winner['decision'],'reason':winner['reason'],'rule':winner.get('id','DEFAULT'),'matched_rules':[r['id'] for r in matched],'facts':fact,'text':task['text']})
        return {'generation':data['generation'],'evaluated_at':now(),'task_count':len(results),'interrupted_checkpoints':self.interrupted(),'input_snapshot_changed':digest((self.todo/'tasks.json').read_bytes())!=data['input_snapshot_sha256'],'decisions':dict(collections.Counter(r['decision'] for r in results)),'tasks':results}
    def set_state(self,task_id,state,reason):
        if state not in STATES or not reason.strip():raise ValueError('A supported state and nonempty reason are required')
        with self.lock():
            before=self.registry.read_bytes();data=self.read_registry();task=next((t for t in data['tasks'] if t['id']==task_id),None)
            if task is None:raise ValueError('Unknown task: '+task_id)
            previous=task['state'];task['state']=state;task['history'].append({'at':now(),'from':previous,'to':state,'reason':reason,'kind':'explicit-local-state-update'})
            data['generation']+=1;checkpoint=self.commit([(self.registry,digest(before),encode(data))],{'action':'set','task':task_id,'state':state,'reason':reason})
            return {'task':task_id,'state':state,'checkpoint':checkpoint,'next':'Run sync to align checklist marks.'}
    def add_local_task(self,task_id,text,reason):
        if not re.fullmatch(r'(WORKFLOW-META|GEN)-\d{3,}',task_id) or not text.strip() or not reason.strip() or '\n' in text or '\r' in text:raise ValueError('A WORKFLOW-META or GEN identifier, single-line task text, and reason are required')
        with self.lock():
            before=self.registry.read_bytes();data=self.read_registry()
            if any(t['id']==task_id for t in data['tasks']):raise ValueError('Task identity already exists: '+task_id)
            slug='general' if task_id.startswith('GEN-') else 'workspace-workflow-meta';board=self.board(slug);raw=board.read_bytes() if board.exists() else None
            body=raw.decode('utf-8') if raw is not None else ('# General Todo\n\n' if slug=='general' else '# Workspace Workflow Meta Package — Todo\n\nTasks requested for this workflow project.\n\n')
            if any(m[4]==task_id for m in MARKER.finditer(body)):raise ValueError('Task marker already exists: '+task_id)
            body=body.rstrip()+'\n\n'
            if slug=='general' and '## Current requests' not in body:body+='## Current requests\n\n'
            line=body.count('\n')+1
            body+='- [ ] **'+task_id+' · open** — '+text.strip()+'\n'
            if slug=='workspace-workflow-meta':data['projects'][slug]={'name':'Workspace Workflow Meta Package','origin':'Direct user-requested local workflow tasks.'}
            data['tasks'].append({'id':task_id,'project':slug,'text':text.strip(),'status':'open','section':'Project tasks','source':board.as_posix(),'source_line':line,'detail':[],'state':'pending','last_board_checked':False,'history':[{'at':now(),'kind':'direct-local-task-addition','reason':reason}]})
            data['generation']+=1
            checkpoint=self.commit([(board,digest(raw) if raw is not None else None,body.encode('utf-8')),(self.registry,digest(before),encode(data))],{'action':'add-local-task','task':task_id,'reason':reason})
            return {'task':task_id,'state':'pending','board':str(board),'checkpoint':checkpoint}
    def sync(self):
        with self.lock():
            before=self.registry.read_bytes();data=self.read_registry()
            if digest((self.todo/'tasks.json').read_bytes())!=data['input_snapshot_sha256']:raise ValueError('Input task snapshot changed. Reconcile new/changed task identities before syncing; the registry is preserved.')
            changes=[];imported=[];updated=[]
            for project in data['projects']:
                p=self.board(project);raw=p.read_bytes();text=raw.decode('utf-8');matches=list(MARKER.finditer(text));updates={}
                for task in [t for t in data['tasks'] if t['project']==project]:
                    found=[m for m in matches if m[4]==task['id']]
                    if len(found)!=1:raise ValueError('Board identity conflict: '+task['id'])
                    observed=found[0][2].lower()=='x';baseline=task['last_board_checked']
                    if observed!=baseline:
                        desired=task['state']=='done'
                        if desired!=baseline and observed!=desired:raise ValueError('Concurrent task-state conflict: '+task['id'])
                        new_state='done' if observed else MAP[task['status']]
                        if task['state']!=new_state:
                            task['history'].append({'at':now(),'from':task['state'],'to':new_state,'reason':'Checkbox changed in collected board','kind':'board-edit'});task['state']=new_state;imported.append(task['id'])
                    wanted=task['state']=='done';updates[task['id']]='x' if wanted else ' ';task['last_board_checked']=wanted
                    if wanted!=observed:updated.append(task['id'])
                rendered=MARKER.sub(lambda m:m[1]+updates.get(m[4],m[2])+m[3],text).encode('utf-8')
                if rendered!=raw:changes.append((p,digest(raw),rendered))
            if not changes and not imported:return {'result':'already-aligned','tasks':len(data['tasks'])}
            data['generation']+=1;changes.append((self.registry,digest(before),encode(data)))
            checkpoint=self.commit(changes,{'action':'sync','imported_checkbox_edits':imported,'updated_checkboxes':updated})
            return {'result':'aligned','imported':imported,'updated':updated,'checkpoint':checkpoint}
    def report(self):
        report=self.evaluate();out=self.root/'output';out.mkdir(exist_ok=True);atomic(out/'expert-report.json',encode(report))
        lines=['# Workspace Workflow Expert Report','',f"Evaluated {report['evaluated_at']}. Registry generation {report['generation']}; {report['task_count']} tasks.",'','Decisions organize records; they do not authorize or perform project work.','','| Decision | Records |','|---|---:|']
        for k,v in sorted(report['decisions'].items()):lines.append(f'| {k} | {v} |')
        lines+=['','## Task decisions','','| Task | Project | State | Decision | Rule |','|---|---|---|---|---|']
        for task in report['tasks']:lines.append(f"| {task['id']} | {task['project']} | {task['state']} | {task['decision']} | {task['rule']} |")
        atomic(out/'EXPERT_REPORT.md','\n'.join(lines).encode('utf-8'))
        return {'report':str(out/'EXPERT_REPORT.md'),'tasks':report['task_count'],'decisions':report['decisions']}
    def export_master(self):
        report=self.evaluate()
        if report['interrupted_checkpoints'] or report['input_snapshot_changed'] or any(t['facts']['board_error'] or t['facts'].get('unsynchronized_checkbox') for t in report['tasks']):
            raise ValueError('Master export refused: resolve checkpoint, snapshot, or board alignment first')
        raw=self.registry.read_bytes();data=self.read_registry()
        by_id={t['id']:t for t in report['tasks']}
        records=[]
        for task in data['tasks']:
            decision=by_id[task['id']]
            records.append({'id':task['id'],'project':task['project'],'text':task['text'],'source_status':task['status'],
                            'workflow_state':task['state'],'decision':decision['decision'],'source':task['source'],
                            'source_line':task['source_line'],'source_missing':decision['facts']['source_missing'],
                            'source_changed':decision['facts']['source_changed']})
        master={'schema_version':1,'registry_generation':data['generation'],'registry_sha256':digest(raw),
                'input_snapshot_sha256':data['input_snapshot_sha256'],'task_count':len(records),
                'projects':data['projects'],'tasks':records}
        master_raw=encode(master);atomic(self.todo/'MASTER_TODO.json',master_raw)
        lines=['# Master Todo','',f"Registry generation: {data['generation']}. Registry SHA-256: `{digest(raw)}`.",
               f"Machine-readable copy: [MASTER_TODO.json](MASTER_TODO.json), SHA-256 `{digest(master_raw)}`.",
               '',f"{len(records)} records. This is a local export for eventual exchange between the two machines; it does not claim live synchronization or completion of source work.",
               'Source locators from the other machine remain historical and are not rewritten on this machine.',
               '',f"Source missing here: {sum(t['source_missing'] for t in records)}. Source changed here: {sum(t['source_changed'] for t in records)}.",'']
        for project,meta in data['projects'].items():
            subset=[t for t in records if t['project']==project]
            if not subset:continue
            board=self.board(project).relative_to(self.todo).as_posix()
            lines += [f"## [{meta['name']}]({board}) ({len(subset)})",'']
            for task in subset:
                mark='x' if task['workflow_state']=='done' else ' '
                lines.append(f"- [{mark}] **{task['id']}** · {task['workflow_state']} · {task['decision']} — {task['text']}")
            lines.append('')
        atomic(self.todo/'MASTER_TODO.md',('\n'.join(lines).rstrip()+'\n').encode('utf-8'))
        return {'master':str(self.todo/'MASTER_TODO.md'),'machine_readable':str(self.todo/'MASTER_TODO.json'),
                'tasks':len(records),'registry_sha256':digest(raw),'source_missing':sum(t['source_missing'] for t in records)}

def main():
    parser=argparse.ArgumentParser(description=__doc__);sub=parser.add_subparsers(dest='command',required=True)
    for name in ('init','status','check','sync','report','master'):sub.add_parser(name)
    setting=sub.add_parser('set');setting.add_argument('task_id');setting.add_argument('state',choices=sorted(STATES));setting.add_argument('--reason',required=True)
    addition=sub.add_parser('add');addition.add_argument('task_id');addition.add_argument('text');addition.add_argument('--reason',required=True)
    args=parser.parse_args();w=Workspace()
    try:
        if args.command=='init':result=w.init()
        elif args.command=='set':result=w.set_state(args.task_id,args.state,args.reason)
        elif args.command=='add':result=w.add_local_task(args.task_id,args.text,args.reason)
        elif args.command=='sync':result=w.sync()
        elif args.command=='report':result=w.report()
        elif args.command=='master':result=w.export_master()
        else:
            result=w.evaluate()
            if args.command=='status':result={k:v for k,v in result.items() if k!='tasks'}
        print(json.dumps(result,ensure_ascii=False,indent=2))
        if args.command=='check' and (result['interrupted_checkpoints'] or result['input_snapshot_changed'] or any(t['facts']['board_error'] or t['facts']['source_missing'] or t['facts']['source_changed'] or t['facts'].get('unsynchronized_checkbox') for t in result['tasks'])):return 1
        return 0
    except (ValueError,OSError,KeyError) as error:
        print(json.dumps({'result':'PROBLEM','reason':str(error)},ensure_ascii=False),file=sys.stderr);return 2

if __name__=='__main__':raise SystemExit(main())
