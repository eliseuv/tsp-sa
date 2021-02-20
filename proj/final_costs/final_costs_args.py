#! /bin/python

import numpy as np

# node_count = 2**11
initial_beta = 1e0
final_beta = 1e7
# total_samples = 2**28
# n_steps = total_samples/(2**10)
n_runs = 120

for ts in range(13, 22+1):
    total_samples = 2**ts
    n_steps = total_samples/(2**10)
    for nc in range(4, 11+1):
        node_count = 2**nc
        print('{},{},{},{},{},{}'.format(node_count, initial_beta, final_beta, total_samples, n_steps, n_runs))