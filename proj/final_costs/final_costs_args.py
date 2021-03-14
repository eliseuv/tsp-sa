#! /bin/python

import numpy as np

# node_count = 2**11
initial_beta = 1e0
final_beta = 1e7
total_samples = 2**24
n_steps = total_samples/(2**10)
n_runs = 120
rho_vals = sorted(np.append(np.linspace(0, 1, 101), (0.99+0.001*np.arange(1,10))))
# rho_vals = 0.99+0.001*np.arange(1,10)

for nc in range(1, 11+1):
    node_count = 2**nc
    for rho in rho_vals:
        print('{},{},{},{},{},{},{}'.format(node_count, initial_beta, final_beta, total_samples, n_steps, n_runs, rho))