import copy
import json
import tempfile
import unittest
from pathlib import Path
from engine import assess, load_document, markdown
from assessment import RULES, evaluate, TITLE

SAFE = {'size_bytes': 6000, 'max_size_bytes': 4000, 'extension_allowed': True, 'content_type_matches': True, 'observed_acceptance': False, 'content_inspected': True, 'quarantine_required': True, 'quarantine_enforced': True, 'isolated_storage': True, 'download_authorization': True}
DOCUMENT = json.loads((Path(__file__).parent.parent/"examples"/"evidence.json").read_text())

class AssessmentTests(unittest.TestCase):
    def test_all_secure_controls_pass(self):
        self.assertTrue(all(evaluate(copy.deepcopy(SAFE)).values()))
    def test_initial_failures_are_reported(self):
        r=assess(DOCUMENT,RULES,evaluate)
        self.assertGreater(r["status_counts"]["OPEN"],0)
    def test_remediation_is_retested(self):
        self.assertGreater(assess(DOCUMENT,RULES,evaluate)["status_counts"]["REMEDIATED"],0)
    def test_regression_is_detected(self):
        self.assertGreater(assess(DOCUMENT,RULES,evaluate)["status_counts"]["REGRESSION"],0)
    def test_missing_retest_cannot_close_a_finding(self):
        d=copy.deepcopy(DOCUMENT);d["cases"][0]["retest"]=None
        r=assess(d,RULES,evaluate)
        row=[f for f in r["findings"] if f["case_id"]=="CASE-001" and f["baseline"]=="FAIL"]
        self.assertTrue(row)
        self.assertTrue(all(f["status"]=="OPEN" and f["retest"]=="NOT_PROVIDED" for f in row))
    def test_duplicate_case_id_rejected(self):
        d=copy.deepcopy(DOCUMENT);d["cases"].append(copy.deepcopy(d["cases"][0]))
        with self.assertRaises(ValueError):assess(d,RULES,evaluate)
    def test_non_lab_scope_rejected(self):
        d=copy.deepcopy(DOCUMENT);d["scope"]="production"
        with self.assertRaises(ValueError):assess(d,RULES,evaluate)
    def test_missing_control_observation_rejected(self):
        o=copy.deepcopy(SAFE);o.pop(next(iter(o)))
        with self.assertRaises(ValueError):evaluate(o)
    def test_unknown_control_observation_rejected(self):
        o=copy.deepcopy(SAFE);o["unknown"]=True
        with self.assertRaises(ValueError):evaluate(o)
    def test_wrong_boolean_type_rejected(self):
        o=copy.deepcopy(SAFE);key=next(k for k,v in o.items() if isinstance(v,bool));o[key]=1
        with self.assertRaises(ValueError):evaluate(o)
    def test_duplicate_json_key_rejected(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/"evidence.json";p.write_text('{"scope":"synthetic-local","scope":"production"}')
            with self.assertRaises(ValueError):load_document(p)
    def test_stable_report_and_digest(self):
        r=assess(DOCUMENT,RULES,evaluate)
        self.assertEqual(r,assess(copy.deepcopy(DOCUMENT),RULES,evaluate))
        self.assertEqual(len(r["input_digest"]),64)
        self.assertEqual(sum(r["status_counts"].values()),r["control_checks"])
    def test_active_risk_excludes_remediated(self):
        r=assess(DOCUMENT,RULES,evaluate)
        self.assertEqual(sum(r["active_risk_counts"].values()),r["status_counts"]["OPEN"]+r["status_counts"]["REGRESSION"])
    def test_markdown_has_risk_and_remediation(self):
        report=markdown(assess(DOCUMENT,RULES,evaluate),TITLE)
        self.assertIn("## Finding register",report);self.assertIn("**Remediation:**",report)
    def test_invalid_component_rejected(self):
        d=copy.deepcopy(DOCUMENT);d["cases"][0]["component"]="bad|field"
        with self.assertRaises(ValueError):assess(d,RULES,evaluate)

    def test_size_boundary_accepted(self):
        o=copy.deepcopy(SAFE);o.update(size_bytes=o["max_size_bytes"],observed_acceptance=True)
        self.assertTrue(evaluate(o)["UPL-01"])
    def test_content_mismatch_rejected(self):
        o=copy.deepcopy(SAFE);o.update(size_bytes=1,content_type_matches=False,observed_acceptance=True)
        self.assertFalse(evaluate(o)["UPL-01"])
    def test_negative_size_rejected(self):
        o=copy.deepcopy(SAFE);o["size_bytes"]=-1
        with self.assertRaises(ValueError):evaluate(o)

if __name__ == "__main__":
    unittest.main()
