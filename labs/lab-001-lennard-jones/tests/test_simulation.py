import sys
import unittest
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from simulation import potential, forces, metrics

class TestLennardJones(unittest.TestCase):
    def test_zero_crossing(self):
        self.assertAlmostEqual(float(potential(1)),0,places=12)
    def test_minimum(self):
        r=2**(1/6)
        self.assertAlmostEqual(float(potential(r)),-1,places=12)
        self.assertLess(np.linalg.norm(forces(np.array([[r,0.],[0.,0.]]))),1e-10)
    def test_force_derivative(self):
        h=1e-6; r=1.3
        expected=-(potential(r+h)-potential(r-h))/(2*h)
        self.assertAlmostEqual(forces(np.array([[r,0.],[0.,0.]]))[0,0],float(expected),places=6)
    def test_newton_third_law(self):
        np.testing.assert_allclose(forces(np.array([[1.2,0.4],[0.,0.]])).sum(axis=0),0,atol=1e-12)
    def test_energy_momentum(self):
        m=metrics()
        self.assertLess(m['max_relative_energy_error'],1e-3)
        self.assertLess(m['max_total_momentum'],1e-10)
    def test_timestep_refinement(self):
        self.assertLess(metrics(.001)['max_relative_energy_error'],metrics(.002)['max_relative_energy_error']*.35)
