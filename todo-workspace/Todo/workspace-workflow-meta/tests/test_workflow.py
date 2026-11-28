import importlib.util
import json
import pathlib
import tempfile
import unittest

HERE=pathlib.Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('workflow',HERE/'workflow.py')
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)

class WorkflowTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.todo=pathlib.Path(self.temp.name);self.root=self.todo/'workspace-workflow-meta';self.root.mkdir()
        (self.root/'rules').mkdir();(self.todo/'_scan').mkdir();(self.todo/'projects/demo').mkdir(parents=True)
        (self.root/'meta-package.json').write_bytes((HERE/'meta-package.json').read_bytes())
        (self.root/'rules/workflow-rules.json').write_bytes((HERE/'rules/workflow-rules.json').read_bytes())
        self.source=self.todo/'original.md';self.source.write_text('- [ ] Real source obligation.\n',encoding='utf-8')
        snapshot={'projects':{'demo':{'name':'Demo','origin':'Generated project planning.'}},'tasks':[{'id':'DEMO-001','project':'demo','text':'Real source obligation.','status':'proposed','section':'Plan','source':str(self.source),'source_line':1,'detail':[]}]}
        (self.todo/'tasks.json').write_bytes(module.encode(snapshot))
        (self.todo/'_scan/selected-sources.json').write_bytes(module.encode([{'path':str(self.source),'sha256':module.digest(self.source.read_bytes())}]))
        self.board=self.todo/'projects/demo/TODO.md';self.board.write_text('# Demo\n\nKeep this manual note.\n\n- [ ] **DEMO-001 · proposed** — Real source obligation.\n',encoding='utf-8')
        (self.todo/'GENERAL_TODO.md').write_text('# General\n',encoding='utf-8')
        self.w=module.Workspace(self.root);self.w.init()
    def test_explicit_completion_sync_preserves_notes_and_original_source(self):
        original=self.source.read_bytes();self.w.set_state('DEMO-001','done','Reviewed result');self.w.sync()
        self.assertIn('- [x] **DEMO-001',self.board.read_text(encoding='utf-8'))
        self.assertIn('Keep this manual note.',self.board.read_text(encoding='utf-8'))
        self.assertEqual(original,self.source.read_bytes())
        self.assertEqual('completed-record',self.w.evaluate()['tasks'][0]['decision'])
    def test_board_edit_enters_registry_and_unchecking_restores_proposed(self):
        text=self.board.read_text(encoding='utf-8');self.board.write_text(text.replace('[ ]','[x]'),encoding='utf-8');self.w.sync()
        self.assertEqual('done',self.w.read_registry()['tasks'][0]['state'])
        self.board.write_text(text,encoding='utf-8');self.w.sync()
        task=self.w.read_registry()['tasks'][0];self.assertEqual('proposed',task['state']);self.assertEqual(2,len(task['history']))
    def test_source_drift_never_infers_completion_and_precedes_done_mark(self):
        self.source.write_text('- [x] Real source obligation.\n',encoding='utf-8')
        self.assertEqual('proposed',self.w.read_registry()['tasks'][0]['state'])
        self.w.set_state('DEMO-001','done','Locally recorded');task=self.w.evaluate()['tasks'][0]
        self.assertEqual('source-review',task['decision']);self.assertEqual('R03',task['rule'])
    def test_missing_source_preserves_record(self):
        self.source.unlink();result=self.w.evaluate();self.assertEqual(1,result['task_count']);self.assertEqual('R02',result['tasks'][0]['rule'])
    def test_duplicate_marker_refuses_without_registry_or_board_mutation(self):
        self.board.write_text(self.board.read_text(encoding='utf-8')+'- [ ] **DEMO-001 · proposed** — Duplicate\n',encoding='utf-8')
        before=self.w.registry.read_bytes();board=self.board.read_bytes()
        with self.assertRaisesRegex(ValueError,'identity conflict'):self.w.sync()
        self.assertEqual(before,self.w.registry.read_bytes());self.assertEqual(board,self.board.read_bytes())
    def test_changed_collection_refuses_sync_and_retains_registry(self):
        before=self.w.registry.read_bytes();p=self.todo/'tasks.json';p.write_bytes(p.read_bytes()+b' ')
        with self.assertRaisesRegex(ValueError,'snapshot changed'):self.w.sync()
        self.assertEqual(before,self.w.registry.read_bytes());self.assertTrue(self.w.evaluate()['input_snapshot_changed'])
    def test_reinitialization_and_unsupported_identity_refuse(self):
        before=self.w.registry.read_bytes()
        with self.assertRaisesRegex(ValueError,'already exists'):self.w.init()
        with self.assertRaisesRegex(ValueError,'Invalid project'):self.w.board('../../outside')
        self.assertEqual(before,self.w.registry.read_bytes())
    def test_duplicate_json_fields_refuse(self):
        p=self.todo/'bad.json';p.write_text('{"state":1,"state":2}',encoding='utf-8')
        with self.assertRaisesRegex(ValueError,'Duplicate JSON'):module.load(p)
    def test_retained_checkpoint_blocks_further_writes_after_interruption(self):
        p=self.root/'state/checkpoints/interrupted';p.mkdir();(p/'transaction.json').write_bytes(module.encode({'status':'prepared'}))
        before=self.w.registry.read_bytes()
        with self.assertRaisesRegex(ValueError,'Interrupted checkpoint'):self.w.set_state('DEMO-001','done','No overwrite')
        self.assertEqual(before,self.w.registry.read_bytes());self.assertEqual(['interrupted'],self.w.evaluate()['interrupted_checkpoints'])
    def test_stale_generation_refuses_commit(self):
        before=self.w.registry.read_bytes()
        with self.assertRaisesRegex(ValueError,'Concurrent change'):self.w.commit([(self.w.registry,'0'*64,b'{}')],{'action':'test'})
        self.assertEqual(before,self.w.registry.read_bytes())
    def test_held_state_is_retained_and_reason_required(self):
        with self.assertRaises(ValueError):self.w.set_state('DEMO-001','deferred',' ')
        self.w.set_state('DEMO-001','deferred','Waiting for decision');self.w.sync()
        self.assertEqual('hold',self.w.evaluate()['tasks'][0]['decision'])
        self.assertIn('- [ ] **DEMO-001',self.board.read_text(encoding='utf-8'))
    def test_uncertain_origin_takes_precedence(self):
        data=self.w.read_registry();data['projects']['demo']['origin']='Review required: origin uncertain.'
        module.atomic(self.w.registry,module.encode(data));self.w.set_state('DEMO-001','done','Local claim')
        self.assertEqual('R04',self.w.evaluate()['tasks'][0]['rule'])
    def test_local_project_addition_is_registered_and_synchronizes(self):
        original=self.source.read_bytes();self.w.add_local_task('WORKFLOW-META-001','Attest on peer machine.','Direct user request')
        result=self.w.evaluate();self.assertEqual(2,result['task_count'])
        local=next(t for t in result['tasks'] if t['id']=='WORKFLOW-META-001');self.assertEqual('candidate-work',local['decision'])
        self.w.set_state('WORKFLOW-META-001','done','Attestation received');self.w.sync()
        self.assertIn('- [x] **WORKFLOW-META-001',self.w.board('workspace-workflow-meta').read_text(encoding='utf-8'))
        self.assertEqual(original,self.source.read_bytes())
    def test_duplicate_local_addition_refuses_and_preserves_history(self):
        self.w.add_local_task('WORKFLOW-META-001','Attest on peer machine.','Direct user request');before=self.w.registry.read_bytes()
        with self.assertRaisesRegex(ValueError,'already exists'):self.w.add_local_task('WORKFLOW-META-001','Changed','Do not duplicate')
        self.assertEqual(before,self.w.registry.read_bytes())
    def test_direct_general_addition_is_registered_and_aligned(self):
        original=self.source.read_bytes()
        self.w.add_local_task('GEN-003','Record a future transport request.','Direct user request')
        self.assertIn('- [ ] **GEN-003',self.w.board('general').read_text(encoding='utf-8'))
        task=next(t for t in self.w.read_registry()['tasks'] if t['id']=='GEN-003')
        self.assertEqual('general',task['project'])
        self.assertEqual('pending',task['state'])
        self.assertEqual(original,self.source.read_bytes())
        self.assertEqual('already-aligned',self.w.sync()['result'])
    def test_master_export_preserves_status_and_refuses_board_conflict(self):
        self.w.add_local_task('GEN-003','Future work.','Direct request')
        result=self.w.export_master()
        self.assertEqual(2,result['tasks'])
        master=module.load(self.todo/'MASTER_TODO.json')
        self.assertEqual('proposed',master['tasks'][0]['source_status'])
        self.assertEqual('pending',master['tasks'][1]['workflow_state'])
        self.assertIn('GEN-003', (self.todo/'MASTER_TODO.md').read_text(encoding='utf-8'))
        self.board.write_text(self.board.read_text(encoding='utf-8')+'- [ ] **DEMO-001** duplicate\n',encoding='utf-8')
        with self.assertRaisesRegex(ValueError,'Master export refused'):self.w.export_master()

if __name__=='__main__':unittest.main()
