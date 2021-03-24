#! /bin/python

import numpy as np

# node_count = 2**11
initial_beta = 1e0
final_beta = 1e7
total_samples = 2**24
n_steps = total_samples/(2**10)
n_runs = 120
rho_vals = sorted(np.append([0.5*(1-2**(-k)) for k in range(4+1)], [1.0 - (2**(-k)) for k in range(1, 10+1)]))
print(rho_vals)
# rho_vals = sorted(np.append(np.linspace(0, 1, 101), (0.99+0.001*np.arange(1,10))))
# gamma_vals = [1.5 + k*0.25 for k in range(15)]

# for gamma in gamma_vals:
#     x_0 = 1e-2
#     print('{},{},{},{},{},{},{},{}'.format(node_count, initial_beta, final_beta, total_samples, n_steps, gamma, x_0, n_runs))

for nc in range(4, 11+1):
    node_count = 2**nc
    for rho in rho_vals:
        print('{},{},{},{},{},{},{}'.format(node_count, initial_beta, final_beta, total_samples, n_steps, rho, n_runs))