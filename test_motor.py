from motor import *
import unittest

class Tests(unittest.TestCase):
    def test_escape(self):
        self.assertIn(b'&lt;',render(dict(titulo='<hola>',estilo='a'),{'a':'#123abc'}))

    def test_queue(self):
        with tempfile.TemporaryDirectory() as d:
            base=Path(d)
            (base/'cola').mkdir()
            for key in ['a','b']:
                (base/'cola'/f'{key}.json').write_text(json.dumps(dict(titulo='Hola',estilo=key)))
            (base/'ordenes.json').write_text('{"a":"#123abc"}')
            self.assertEqual(list(run(base)),['b.json'])
            self.assertEqual(len(list(base.glob('lote-*/*.svg'))),1)
            (base/'ordenes.json').write_text('{"a":"#123abc","b":"#abcdef"}')
            self.assertFalse(run(base))
