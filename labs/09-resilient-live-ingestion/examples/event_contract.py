"""Offline reference for the December input boundary; no service/API calls.

This is a reviewed portfolio example, not the deployed Shuffle normaliser.
"""
from copy import deepcopy
from datetime import datetime
import json
import re


def as_object(value):
    if isinstance(value, str):
        if len(value.encode('utf-8')) > 1024 * 1024:
            raise ValueError('Input too large')
        value = json.loads(value)
    if not isinstance(value, dict):
        raise ValueError('Expected JSON object')
    return value


def severity_label(value):
    if type(value) is int:
        level = value
    elif isinstance(value, str) and re.fullmatch(r'[0-9]{1,2}', value):
        level = int(value)
    else:
        raise ValueError('Invalid Wazuh level')
    if not 0 <= level <= 15:
        raise ValueError('Wazuh level outside 0-15')
    if level <= 3:
        return 'Informational'
    if level <= 7:
        return 'Low'
    if level <= 10:
        return 'Medium'
    if level <= 13:
        return 'High'
    return 'Critical'


def normalise(value):
    """Accept raw/replayed JSON or the live all_fields envelope.

    Return a copy, preserving evidence without executing or interpreting it.
    Real deployments also need authentication, customer permissions and limits.
    """
    outer = as_object(value)
    alert = outer
    if 'all_fields' in outer:
        alert = as_object(outer['all_fields'])
        if type(outer.get('id')) is not str or outer['id'] != alert.get('id'):
            raise ValueError('Outer/inner event ID mismatch')
    manager = as_object(alert.get('manager'))
    rule = as_object(alert.get('rule'))
    as_object(alert.get('agent'))
    event_id = alert.get('id')
    manager_name = manager.get('name')
    if not isinstance(event_id, str) or not re.fullmatch(r'[A-Za-z0-9._-]{1,128}', event_id):
        raise ValueError('Invalid event ID')
    if not isinstance(manager_name, str) or not re.fullmatch(r'[A-Za-z0-9._-]{1,64}', manager_name):
        raise ValueError('Invalid manager name')
    timestamp = alert.get('timestamp')
    if not isinstance(timestamp, str):
        raise ValueError('Missing timestamp')
    when = datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
    if when.tzinfo is None or when.utcoffset() is None:
        raise ValueError('Timestamp must include timezone')
    return {
        'alert': deepcopy(alert),
        'source_reference': f'wazuh:{manager_name}:{event_id}',
        'initial_severity': severity_label(rule.get('level')),
    }
