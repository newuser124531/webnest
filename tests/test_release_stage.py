import importlib.util
from pathlib import Path
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('release_stage', ROOT/'tools/build_openrepos.py')
r=importlib.util.module_from_spec(spec)
spec.loader.exec_module(r)

class ReleaseStageTests(unittest.TestCase):
    URL='https://github.com/example/webnest'
    def test_url(self):
        self.assertEqual(r.project_url(self.URL),self.URL)
        for bad in ('http://github.com/a/b','https://github.com/a/b\nURL: foo','https://github.com/a/b.git','https://github.com/a/..','https://other.com/a/b'):
            with self.assertRaises(ValueError): r.project_url(bad)
    def test_header(self):
        row='harbour-webnest\t0.3.0\t0.1.2611300100\taarch64\t'+self.URL+'\tMIT\n'
        self.assertEqual(r.check_header(row,self.URL)['release'],'0.1.2611300100')
        for bad in (row.replace('aarch64','armv7hl'),row.replace('0.1.2611300100','1'),row.replace('harbour-webnest','harbour-webnest-debuginfo')):
            with self.assertRaises(ValueError): r.check_header(bad,self.URL)
    def test_requires(self):
        spec='Requires: foo >= 1.2\nRequires: bar\n'
        self.assertEqual(r.check_requires('foo >= 1.2\nbar\n',spec),['foo >= 1.2','bar'])
        with self.assertRaises(ValueError): r.check_requires('foo >= 1.2\n',spec)
    def test_source_snapshot(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest=Path(tmp)
            entries=r.snapshot(ROOT,dest,self.URL)
            self.assertEqual(set(entries),{str(p.relative_to(dest)) for p in dest.rglob('*') if p.is_file()})
            self.assertIn('URL: '+self.URL+'\n',(dest/r.SPEC).read_text())
            self.assertFalse(any(p.endswith('.rpm') or '__pycache__' in p for p in entries))
            self.assertIn('tests/test_release_stage.py',entries)
