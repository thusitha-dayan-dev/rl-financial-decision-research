"""Registry-only regressions. No market payloads or model execution."""
import copy,json,os,tempfile,unittest
from pathlib import Path
from research_access import require_access,DEFAULT_REGISTRY

class AccessCompatibilityTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name);(self.root/'research').mkdir()
        self.registry=self.root/'research/registry.json'
        self.payload=json.loads(DEFAULT_REGISTRY.read_text())
    def write(self):self.registry.write_text(json.dumps(self.payload))
    def allow(self,record=0):
        self.write();return require_access(self.root/self.payload['records'][record]['path'],'development',self.registry)
    def test_current_registry_train_validation_allowed(self):
        self.assertEqual(self.allow()['role'],'train');self.assertEqual(self.allow(1)['role'],'validation')
    def test_reserved_test_denied(self):
        with self.assertRaises(PermissionError):self.allow(2)
    def test_scoped_records_not_development(self):
        for idx in (3,4,5):
            with self.assertRaises(PermissionError):self.allow(idx)
    def test_scoped_call_purpose_not_enabled(self):
        self.write()
        with self.assertRaises(PermissionError):require_access(self.root/self.payload['records'][3]['path'],'causal_carry_participation',self.registry)
    def test_unknown_role_still_fail_closed(self):
        self.payload['records'][3]['role']='future_unknown'
        with self.assertRaises(PermissionError):self.allow()
    def test_scoped_development_injection_denied(self):
        self.payload['records'][3]['permitted_purposes'].append('development')
        with self.assertRaises(PermissionError):self.allow()
    def test_scoped_provenance_required(self):
        self.payload['records'][3]['sha256']='invalid'
        with self.assertRaises(PermissionError):self.allow()
    def test_escaped_receipt_denied(self):
        self.payload['records'][3]['release_receipt']='../../outside'
        with self.assertRaises(PermissionError):self.allow()
    def test_duplicate_path_denied(self):
        self.payload['records'].append(copy.deepcopy(self.payload['records'][0]))
        with self.assertRaises(PermissionError):self.allow()
    def test_unknown_path_denied(self):
        self.write()
        with self.assertRaises(PermissionError):require_access(self.root/'unknown.parquet','development',self.registry)
    def test_escape_denied(self):
        self.write()
        with self.assertRaises(PermissionError):require_access(self.root/'../outside','development',self.registry)
    def test_reserved_alias_denied(self):
        train=self.root/self.payload['records'][0]['path'];train.parent.mkdir(parents=True);train.write_text('fixture')
        reserved=self.root/self.payload['records'][2]['path'];os.link(train,reserved)
        with self.assertRaises(PermissionError):self.allow()
    def test_reserved_metadata_enforced(self):
        self.payload['records'][2]['permitted_purposes']=['development']
        with self.assertRaises(PermissionError):self.allow()

if __name__=='__main__':unittest.main()
