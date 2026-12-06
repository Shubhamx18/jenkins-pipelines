import importlib.util
from pathlib import Path
import tempfile
import unittest
p=Path(__file__).resolve().parents[1]/'scripts/artifact_hash.py'
s=importlib.util.spec_from_file_location('artifact_hash',p)
m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class HashTests(unittest.TestCase):
    def test_match(self):
        with tempfile.TemporaryDirectory() as d:
            f=Path(d)/'output.txt';f.write_text('one')
            manifest=m.make_manifest(f)
            self.assertTrue(m.check_manifest(f,manifest))
    def test_modified_file(self):
        with tempfile.TemporaryDirectory() as d:
            f=Path(d)/'output.txt';f.write_text('one')
            manifest=m.make_manifest(f);f.write_text('two')
            self.assertFalse(m.check_manifest(f,manifest))
    def test_filename_change(self):
        with tempfile.TemporaryDirectory() as d:
            f=Path(d)/'a.txt';f.write_text('content');expected=m.make_manifest(f)
            g=Path(d)/'b.txt';g.write_text('content')
            self.assertFalse(m.check_manifest(g,expected))
    def test_known_hash(self):
        with tempfile.TemporaryDirectory() as d:
            f=Path(d)/'empty';f.write_bytes(b'')
            self.assertEqual(m.checksum(f),'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855')
if __name__=='__main__':unittest.main()
