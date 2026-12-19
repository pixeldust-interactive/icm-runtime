"""Offline contract tests. No provider credentials required."""
import datetime
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import server as s


class Workspace(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        home = Path(tmp.name)
        p = patch.multiple(s, HOME=home, PROJECT=home/'project', CONFIG=home/'connection.json')
        p.start()
        self.addCleanup(p.stop)
        model = patch.object(s, 'ask', return_value='handoff')
        self.ask = model.start()
        self.addCleanup(model.stop)
        self.config = dict(provider='OpenAI', model='example', key='test-only')
        s.dispatch('connect', self.config)
        m = dict(version=1, name='demo', kind='Workflow', order=['stage-01', 'stage-02'],
                 dailyUTC='10:00', enabled=False, entry='RULES.md')
        self.files = {p: p for p in s.paths(m)}
        self.files.update({'project.json': json.dumps(m), 'brief.json': '{}'})
        s.dispatch('create', dict(files=self.files))

    def test_no_overwrite(self):
        with self.assertRaises(ValueError):
            s.dispatch('create', dict(files=self.files))

    def test_paths(self):
        m = json.loads(self.files['project.json'])
        with self.assertRaises(ValueError):
            s.paths(dict(m, order=['../other']))

    def test_handoff(self):
        s.execute('source')
        calls = self.ask.call_args_list
        self.assertEqual(len(calls), 3)
        self.assertNotIn('stage-02/MEMORY.md', calls[1].args[1])
        self.assertIn('stage-02/MEMORY.md', calls[2].args[1])
        self.assertIn('handoff', calls[2].args[1])

    def test_memory(self):
        change = dict(path='MEMORY.md', old='MEMORY.md', value='approved')
        s.dispatch('memory', change)
        with self.assertRaises(ValueError):
            s.dispatch('memory', change)
        with self.assertRaises(ValueError):
            s.dispatch('memory', dict(change, path='../MEMORY.md', old=None))

    def test_daily(self):
        now = datetime.datetime(2026, 1, 1, 11)
        s.tick(now)
        s.dispatch('schedule', dict(enabled=True, input='source'))
        s.tick(now.replace(hour=9))
        self.assertEqual(self.ask.call_count, 1)
        s.tick(now)
        s.tick(now)
        self.assertEqual(self.ask.call_count, 3)
        s.dispatch('connect', self.config)
        self.assertFalse(s.state()['enabled'])

    def test_failure(self):
        self.ask.side_effect = RuntimeError('offline')
        with self.assertRaises(RuntimeError):
            s.execute('source')
        self.assertEqual(s.dispatch('workspace', {})['history'][0]['status'], 'failed')
        self.assertFalse(s.RUN.locked())


if __name__ == '__main__':
    unittest.main()
