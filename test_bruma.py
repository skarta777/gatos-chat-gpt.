import unittest
from bruma import arte,motor

class Bruma(unittest.TestCase):
    def test_parametros(self):
        for z in [0,False,1.7,"1",float("nan")]:
            with self.assertRaises(ValueError):
                motor.run({"escena":"bruma","acercamiento":z})
    def test_curva(self):
        a=[arte.curve(i/100) for i in range(101)]
        self.assertEqual((a[0],a[-1]),(0,1))
        self.assertTrue(all(x<y for x,y in zip(a,a[1:])))
        self.assertGreater(a[50]-a[49],a[1]-a[0])
    def test_tomas(self):
        for t in [.6,1.6,2.3,3.3,4.25,5.1]:
            self.assertNotEqual(arte.actors(t),arte.actors(t+.15))
            self.assertNotEqual(arte.camera(t),arte.camera(t+.15))
    def test_repetible(self):
        self.assertEqual(arte.forest(0,0,630),arte.forest(0,0,630))
