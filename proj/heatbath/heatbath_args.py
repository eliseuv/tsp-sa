#! /bin/python

import numpy as np

node_count = 2**11
n_samples = 2**22
# rho = 1.0
# rho_vals = sorted(np.append(np.linspace(0, 1, 101), (0.99+0.001*np.arange(1,10))))
rho_vals = (0.99+0.001*np.arange(1,10))

for run_id in range(12):
    # for rho in np.linspace(0.0, 1.0, num=101):
    for rho in rho_vals:
        print('{},{},{},{}'.format(node_count, n_samples, run_id, rho))