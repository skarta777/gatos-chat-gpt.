import unittest
from estudio import *
from salida import raster

class Estudio(unittest.TestCase):
    def setUp(self):
        self.plan={'escena':'jardin','cielo':'#89abcd','alas':'#fac123'}

    def test_colores(self):
        with self.assertRaises(ValueError):
            sequence(dict(self.plan,alas='red'))

    def test_plan(self):
        with self.assertRaises(ValueError):
            sequence({'escena':'desconocida'})

    def test_pelotones(self):
        self.assertEqual(len(jardin.capas(self.plan)),8)
        self.assertEqual(sequence(self.plan),sequence(self.plan,4))

    def test_aterrizaje(self):
        for i in range(76,99):
            s=jardin.estado(i/24)
            self.assertLess(abs(s.bx-s.x),1)
            self.assertLess(abs(s.by-s.y),4)

    def test_archivo(self):
        for name in ('lago','merienda','jardin'):
            frames=sequence(dict(self.plan,escena=name))
            self.assertNotEqual(raster(frames[0]),raster(frames[80]))

    def test_congelado(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'inmovil.mp4'
            export([sequence(self.plan)[0]]*24,path)
            with self.assertRaises(ValueError):
                verify(path,24)
