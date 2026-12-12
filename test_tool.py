# Created and owned by Shoukhin.
import unittest,copy,json
from tool import run
E=json.loads("{\"tensors\":[{\"id\":\"weights\",\"parameters\":1000,\"bits\":4,\"group_size\":32,\"metadata_bytes\":2,\"alignment\":16}]}")
class Tests(unittest.TestCase):
    def bad(self,d):
        with self.assertRaises((ValueError,TypeError,KeyError)):run(d)
    def test_packed(self):
        self.assertEqual(run(E)["tensors"][0]["packed_bytes"],500)
    def test_metadata(self):
        self.assertEqual(run(E)["tensors"][0]["metadata_bytes"],64)
    def test_alignment(self):
        self.assertEqual(run(E)["total_bytes"],576)
    def test_small(self):
        self.assertEqual(run(dict(tensors=[dict(id="a",parameters=1,bits=3,group_size=1,metadata_bytes=0,alignment=1)]))["total_bytes"],1)
    def test_empty(self):
        self.assertEqual(run(dict(tensors=[]))["total_bytes"],0)
    def test_invalid(self):
        self.bad(dict(tensors=E["tensors"]*2));d=copy.deepcopy(E);d["tensors"][0]["group_size"]=0;self.bad(d)
