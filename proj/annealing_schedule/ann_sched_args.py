#! /bin/python

import numpy as np

node_count = 2**11
initial_beta = 1e0
final_beta = 1e7
# total_samples = 2**24
# n_steps = 2**14
n_runs = 60
rho_vals = np.linspace(0, 1, 11)

for ts in range(21, 25+1):
    total_samples = 2**ts
    for ns in range(1, ts+1):
        n_steps = 2**ns
        for rho in rho_vals:
            print('{},{},{},{},{},{},{}'.format(node_count, initial_beta, final_beta, total_samples, n_steps, n_runs, rho))