#! /bin/python

import numpy as np

# print('{},{},{},{},{},{}'.format(node_count,initial_beta,final_beta,total_samples,n_steps,n_runs))

node_count = 2**11
initial_beta = 1e0
final_beta = 1e7
total_samples = 2**24
# n_steps = 2**10
n_runs = 120

for ns in range(1, 24+1):
    n_steps = 2**ns
    print('{},{},{},{},{},{}'.format(node_count,initial_beta,final_beta,total_samples,n_steps,n_runs))