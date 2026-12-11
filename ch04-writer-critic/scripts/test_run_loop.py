"""Regression tests for the human decision gate; no API calls."""
import importlib.util
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).with_name('run_loop.py')
spec = importlib.util.spec_from_file_location('loop', SCRIPT)
loop = importlib.util.module_from_spec(spec)
spec.loader.exec_module(loop)

class GateTests(unittest.TestCase):
    def test_all_rejected_is_empty(self):
        self.assertEqual(loop.parse_gate('a [기각: 근거 없음]\nb [기각: 범위 밖]', 'a\nb'), '')

    def test_only_explicit_acceptance(self):
        self.assertEqual(loop.parse_gate('a [수용]\nb [기각: 범위 밖]', 'a\nb'), 'a [수용]')

    def test_incomplete_conflicting_changed_rejected(self):
        for text in ['a', 'a [수용] [기각: 이유]', 'a [기각: ]', '# [수용]', 'b [수용]', 'a [수용]\na [수용]']:
            with self.subTest(text=text), self.assertRaises(ValueError):
                loop.parse_gate(text, 'a')

    def run_cli(self, out, *args):
        return subprocess.run([sys.executable, str(SCRIPT), '--output-dir', str(out), *args], capture_output=True, text=True)

    def test_no_gate_and_all_rejected_never_revise(self):
        with tempfile.TemporaryDirectory() as d:
            out=Path(d)
            self.assertEqual(self.run_cli(out).returncode, 0)
            self.assertFalse((out/'round1_revision.md').exists())
            critique=(out/'round1_critique.md').read_text()
            gate=out/'round1_gate.md'
            gate.write_text('\n'.join(x+' [기각: 검토 결과 미수용]' for x in critique.splitlines()))
            result=self.run_cli(out, '--gate-file', str(gate))
            self.assertEqual(result.returncode,0,result.stderr)
            self.assertIn('수용 0건',result.stdout)
            self.assertFalse((out/'round1_revision.md').exists())
            self.assertEqual((out/'round1_decisions.md').read_text(),gate.read_text())
            self.assertEqual((out/'round1_critique.md').read_text(),critique)

    def test_mixed_gate_and_round_two_preserve_draft(self):
        with tempfile.TemporaryDirectory() as d:
            out=Path(d); self.run_cli(out)
            critique=(out/'round1_critique.md').read_text().splitlines()
            gate=out/'round1_gate.md'
            gate.write_text('\n'.join(x+(' [수용]' if i==0 else ' [기각: 범위 밖]') for i,x in enumerate(critique)))
            self.assertEqual(self.run_cli(out,'--gate-file',str(gate)).returncode,0)
            revision=out/'round1_revision.md'
            text=revision.read_text()
            self.assertIn(critique[0],text)
            self.assertNotIn(critique[1],text)
            self.assertNotEqual(self.run_cli(out,'--gate-file',str(gate)).returncode,0)
            self.assertEqual(self.run_cli(out,'--round','2','--draft',str(revision)).returncode,0)
            self.assertEqual(revision.read_text(),text)

    def test_missing_gate_and_invalid_round_fail(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertNotEqual(self.run_cli(d,'--gate-file',d+'/missing').returncode,0)
            self.assertNotEqual(self.run_cli(d,'--round','3').returncode,0)

if __name__=='__main__': unittest.main()
