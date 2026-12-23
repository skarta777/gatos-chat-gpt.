import unittest
from bruma.ritmo import recorrido, pulso

class Ritmo(unittest.TestCase):
    def test_bordes(self):
        self.assertEqual([pulso(x) for x in (-1,0,1,2)], [0,0,1,1])
    def test_enlace(self):
        velocidad=[recorrido((i+1)/1000)-recorrido(i/1000) for i in range(1000)]
        valle=min(velocidad[400:600])
        pico=min(max(velocidad[:500]),max(velocidad[500:]))
        self.assertTrue(.10 < valle/pico < .85, valle/pico)
