#! /bin/python

import numpy as np

# node_count = 2**11
initial_beta = 1e0
final_beta = 1e7
total_samples = 2**24
n_steps = total_samples/(2**10)
n_runs = 60

for nc in range(4, 11+1):
    node_count = 2**nc
    print('{},{},{},{},{},{}'.format(node_count, initial_beta, final_beta, total_samples, n_steps, n_runs))