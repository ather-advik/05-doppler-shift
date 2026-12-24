import unittest
from doppler_shift import *
class T(unittest.TestCase):
 def test_redshift_sign(self): self.assertGreater(shifted_wavelength(500e-9,1000),500e-9)
 def test_inverse(self):
  w=shifted_wavelength(500e-9,12000,True); self.assertAlmostEqual(radial_velocity(500e-9,w,True),12000,places=6)
 def test_reject_lightspeed(self):
  with self.assertRaises(ValueError): shifted_wavelength(1,C)
if __name__=='__main__':unittest.main()
