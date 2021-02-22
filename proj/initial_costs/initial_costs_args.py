#! /bin/python

import numpy as np

# node_count = 2**11
# rho = 0.0
n_samples = 2**10
rho_vals = sorted(np.append(np.linspace(0, 1, 101), (0.99+0.001*np.arange(1,10))))

for nc in range(4, 11+1):
    node_count = 2**nc
    for rho in rho_vals:
        print('{},{},{}'.format(node_count, rho, n_samples))