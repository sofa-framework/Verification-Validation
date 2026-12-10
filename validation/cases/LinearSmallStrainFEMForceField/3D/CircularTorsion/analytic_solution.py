"""Analytic solution for CircularTorsion: a circular beam twisted by a torque on its right face."""

import numpy as np


def displacement(x, case):
    young_modulus = case['material']['youngModulus']
    poisson_ratio = case['material']['poissonRatio']
    radius = case['geometry']['radius']
    torque = case['load']['magnitude']
    shear_modulus = young_modulus / (2 * (1 + poisson_ratio))
    polar_moment = np.pi * radius ** 4 / 2
    twist = torque / (shear_modulus * polar_moment) * x[:, 0]
    return np.column_stack([np.zeros_like(twist), -twist * x[:, 2], twist * x[:, 1]])
