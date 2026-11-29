import copy, importlib.util, json, unittest
from pathlib import Path
spec=importlib.util.spec_from_file_location('pipeline',Path(__file__).resolve().parents[1]/'TOOLS/pipeline.py'); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

def fixture():
    return {'format_version':'1.0','project_id':'EXAMPLE','status':'DECLARED','decisions':[{'id':'D','status':'ACCEPTED','text':'Synthetic decision'}],'authorities':[{'id':'A','description':'Synthetic owner'}],'contracts':[{'id':'C','owner':'A','decisions':['D'],'resources':['R'],'text':'Synthetic contract'}],'phases':[{'id':'P','description':'Synthetic phase','depends_on':[]}],'floors':[{'id':'F','description':'Synthetic grouping'}],'units':[{'id':'U','owner':'A','phase':'P','floor':'F','decisions':['D'],'contracts':['C'],'depends_on':[],'outputs':['GENERATED_SOURCE/example.txt'],'entry_gate':'Independent approval required','exit_gate':'Independent tests required'}],'tests':[{'id':'T1','kind':'POSITIVE','units':['U'],'scenario':'Synthetic success','expected':'Success'},{'id':'T2','kind':'NEGATIVE','units':['U'],'scenario':'Synthetic denial','expected':'Denial'}]}
class BootstrapTests(unittest.TestCase):
    def run_fixture(self,p): return m.compile_bytes(json.dumps(p).encode())
    def reject(self,change):
        p=fixture(); change(p)
        with self.assertRaises(ValueError): self.run_fixture(p)
    def test_empty(self):
        root=Path(__file__).resolve().parents[2]; result=m.compile_bytes((root/'100_SCAFFOLD/PROJECT.json').read_bytes()); self.assertEqual(json.loads(result['EMISSION_QUEUE.json'])['units'],[])
    def test_deterministic(self): self.assertEqual(self.run_fixture(fixture()),self.run_fixture(fixture()))
    def test_blocked(self): self.assertFalse(json.loads(self.run_fixture(fixture())['EMISSION_QUEUE.json'])['units'][0]['emission_allowed'])
    def test_duplicate_id(self): self.reject(lambda p:p['authorities'].append(copy.deepcopy(p['authorities'][0])))
    def test_quarantine(self): self.reject(lambda p:p['decisions'][0].update(status='QUARANTINED'))
    def test_unknown_owner(self): self.reject(lambda p:p['units'][0].update(owner='MISSING'))
    def test_cycle(self): self.reject(lambda p:p['phases'][0].update(depends_on=['P']))
    def test_unit_cycle(self): self.reject(lambda p:p['units'][0].update(depends_on=['U']))
    def test_missing_test(self): self.reject(lambda p:p['tests'].pop())
    def test_bad_test_ref(self): self.reject(lambda p:p['tests'][0].update(units=['MISSING']))
    def test_traversal(self): self.reject(lambda p:p['units'][0].update(outputs=['GENERATED_SOURCE/../escape']))
    def test_reserved_path(self): self.reject(lambda p:p['units'][0].update(outputs=['GENERATED_SOURCE/CON.txt']))
    def test_unknown_dependency(self): self.reject(lambda p:p['units'][0].update(depends_on=['MISSING']))
    def test_duplicate_resource(self): self.reject(lambda p:p['contracts'].append(dict(p['contracts'][0],id='C2')))
    def test_overlapping_paths(self): self.reject(lambda p:p['units'][0].update(outputs=['GENERATED_SOURCE/x','GENERATED_SOURCE/x/y']))
    def test_extra_fields(self): self.reject(lambda p:p['units'][0].update(emission_allowed=True))
    def test_duplicate_json(self):
        with self.assertRaises(ValueError): m.load(b'{"a":1,"a":2}')
    def test_conflicting_phase(self):
        def change(p):
            p['phases'].append({'id':'P2','description':'later','depends_on':['P']}); p['units'].append(dict(p['units'][0],id='U2',phase='P2',outputs=['GENERATED_SOURCE/other.txt'])); p['units'][0]['depends_on']=['U2']; [t['units'].append('U2') for t in p['tests']]
        self.reject(change)
if __name__=='__main__': unittest.main()
