#! /bin/python

import numpy as np

node_count = 2**11
n_samples = 2**22
# rho_vals = sorted(np.append(np.linspace(0, 1, 101), (0.99+0.001*np.arange(1,10))))
gamma_vals = [1.5 + k*0.25 for k in range(15)]
# x_0_vals = np.logspace(-2, 2, 5, base=10)

for run_id in [1]:
    # for rho in np.linspace(0.0, 1.0, num=101):
    for gamma in gamma_vals:
        x_0 = 1e-1
        print('{},{},{},{},{}'.format(node_count, n_samples, run_id, gamma, x_0))