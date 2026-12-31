"""Offline negative/contract tests; no lab credentials or network access."""
import importlib.util
import json
from copy import deepcopy
from datetime import datetime, timezone
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


def load_module(name, relative):
    spec = importlib.util.spec_from_file_location(name, ROOT / relative)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


contract = load_module('event_contract', 'labs/09-resilient-live-ingestion/examples/event_contract.py')
scope = load_module('investigation_scope', 'labs/10-daro-v2-investigation/examples/investigation_scope.py')
FIXTURE = ROOT / 'labs/09-resilient-live-ingestion/examples/synthetic-december-alert.json'


class EventContractTests(unittest.TestCase):
    def setUp(self):
        self.alert = json.loads(FIXTURE.read_text())

    def test_raw_and_live_envelopes_preserve_same_event(self):
        expected = contract.normalise(self.alert)
        for wrapped in [self.alert, json.dumps(self.alert)]:
            result = contract.normalise({'id': self.alert['id'], 'all_fields': wrapped})
            self.assertEqual(result, expected)
        self.assertEqual(expected['initial_severity'], 'High')

    def test_wrapped_id_mismatch_or_missing_id_is_rejected(self):
        for event_id in ['different', None, True]:
            with self.subTest(event_id=event_id), self.assertRaises(ValueError):
                contract.normalise({'id': event_id, 'all_fields': self.alert})

    def test_malformed_input_is_rejected(self):
        for value in ['not-json', '[]', None, [], {'all_fields': '[]'}]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                contract.normalise(value)

    def test_severity_boundaries_do_not_silently_accept_invalid_levels(self):
        expected = {0:'Informational', 3:'Informational', 4:'Low', 7:'Low', 8:'Medium', 10:'Medium', 11:'High', 13:'High', 14:'Critical', 15:'Critical'}
        for level, label in expected.items():
            self.assertEqual(contract.severity_label(level), label)
        for invalid in [-1, 16, True, 4.5, None, '13.0']:
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                contract.severity_label(invalid)

    def test_source_reference_distinguishes_managers_and_events(self):
        original = contract.normalise(self.alert)['source_reference']
        for target, key, value in [(self.alert['manager'], 'name', 'OTHER-MANAGER'), (self.alert, 'id', 'synthetic-december-002')]:
            previous = target[key]
            target[key] = value
            self.assertNotEqual(contract.normalise(self.alert)['source_reference'], original)
            target[key] = previous

    def test_original_evidence_is_not_mutated(self):
        original = deepcopy(self.alert)
        result = contract.normalise(self.alert)
        result['alert']['agent']['name'] = 'CHANGED'
        self.assertEqual(self.alert, original)

    def test_missing_timezone_and_invalid_reference_parts_are_rejected(self):
        for key, value in [('timestamp', '2026-12-01T10:00:00'), ('id', 'bad\nreference')]:
            candidate = deepcopy(self.alert)
            candidate[key] = value
            with self.assertRaises(ValueError):
                contract.normalise(candidate)


class ScopeTests(unittest.TestCase):
    NOW = datetime(2026, 12, 31, tzinfo=timezone.utc)

    def make_alert(self, agent_id='001', name='WIN11-SOC', timestamp='2026-12-01T10:00:00Z'):
        return {'status':'ok', 'live_lookup':True, 'alert_id':1, 'wazuh_evidence':{'agent':{'id':agent_id, 'name':name}, 'timestamp':timestamp}}

    def test_approved_identity_has_bounded_history(self):
        result = scope.build_plan(1, self.make_alert(), now=self.NOW)
        self.assertEqual(result['specialists'], ['daro_triage','daro_endpoint','daro_correlation'])
        self.assertEqual(result['historical_scope']['limit'], 20)
        self.assertEqual(result['historical_scope']['start_utc'], '2026-12-01T09:50:00+00:00')

    def test_unknown_missing_or_mismatched_names_do_not_expand_scope(self):
        for agent_id, name in [('000','LAB-MANAGER'), ('unknown',None), ('002','WRONG'), (None,None), (['001'],'WIN11-SOC')]:
            with self.subTest(agent_id=agent_id):
                result = scope.build_plan(1, self.make_alert(agent_id,name), now=self.NOW)
                self.assertEqual(result['specialists'], ['daro_triage'])
                self.assertIsNone(result['historical_scope'])

    def test_bad_future_or_naive_time_cannot_enable_history(self):
        for value in [None, 'bad', '2026-12-01T10:00:00', '2027-01-01T00:00:00Z']:
            result = scope.build_plan(1, self.make_alert(timestamp=value), now=self.NOW)
            self.assertNotIn('daro_correlation', result['specialists'])
            self.assertIsNone(result['historical_scope'])

    def test_unverified_or_wrong_alert_lookup_is_rejected(self):
        for field, value in [('live_lookup',False), ('alert_id',2), ('alert_id',True), ('status','error')]:
            alert = self.make_alert()
            alert[field] = value
            self.assertEqual(scope.build_plan(1,alert)['status'], 'alert_lookup_failed')
        self.assertEqual(scope.build_plan(True,self.make_alert())['status'], 'invalid_alert_id')

    def test_malformed_evidence_does_not_expand_scope(self):
        alert = self.make_alert()
        alert['wazuh_evidence'] = []
        self.assertEqual(scope.build_plan(1,alert)['specialists'], ['daro_triage'])


if __name__ == '__main__':
    unittest.main()
