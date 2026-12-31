"""Offline reference based on the recorded planner and its allowlist fix.

The input contract must come from an authenticated, validated reader. A caller
setting live_lookup=True is not evidence that an API lookup actually occurred.
This example has no credentials, network calls or remediation functions.
"""
from datetime import datetime, timedelta, timezone

APPROVED = {'001': 'WIN11-SOC', '002': 'DC01'}


def build_plan(alert_id, alert, *, now=None):
    if type(alert_id) is not int or alert_id < 1:
        return {'status': 'invalid_alert_id'}
    if (not isinstance(alert, dict) or alert.get('status') != 'ok'
            or alert.get('live_lookup') is not True
            or type(alert.get('alert_id')) is not int
            or alert['alert_id'] != alert_id):
        return {'status': 'alert_lookup_failed'}
    plan = {'status': 'ok', 'specialists': ['daro_triage'], 'historical_scope': None}
    evidence = alert.get('wazuh_evidence')
    if not isinstance(evidence, dict):
        plan['scope_reason'] = 'Missing evidence'
        return plan
    agent = evidence.get('agent')
    if not isinstance(agent, dict):
        plan['scope_reason'] = 'Missing endpoint identity'
        return plan
    agent_id, name = agent.get('id'), agent.get('name')
    if (not isinstance(agent_id, str) or agent_id not in APPROVED
            or name != APPROVED[agent_id]):
        plan['scope_reason'] = 'Endpoint outside approved scope'
        return plan
    plan['specialists'].append('daro_endpoint')
    try:
        timestamp = evidence['timestamp']
        if not isinstance(timestamp, str):
            raise ValueError('Invalid timestamp')
        event_time = datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
        if event_time.tzinfo is None or event_time.utcoffset() is None:
            raise ValueError('Missing timezone')
        event_time = event_time.astimezone(timezone.utc)
    except (KeyError, ValueError, TypeError):
        plan['scope_reason'] = 'No valid event timestamp'
        return plan
    now = now or datetime.now(timezone.utc)
    if now.tzinfo is None or now.utcoffset() is None:
        raise ValueError('Current time must include timezone')
    if event_time > now:
        plan['scope_reason'] = 'Future event timestamp'
        return plan
    plan['specialists'].append('daro_correlation')
    plan['historical_scope'] = {
        'agent_id': agent_id,
        'start_utc': (event_time - timedelta(minutes=10)).isoformat(),
        'end_utc': (event_time + timedelta(milliseconds=1)).isoformat(),
        'limit': 20,
    }
    plan['scope_reason'] = 'Approved endpoint and timestamp'
    return plan
