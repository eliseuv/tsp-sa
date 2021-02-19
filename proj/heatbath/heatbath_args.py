#! /bin/python

import numpy as np

node_count = 2**11
n_samples = 2**22
# rho = 1.0

for run_id in range(60):
    for rho in np.linspace(0.0, 1.0, num=101):
        # node_count = 2**nc
        print('{},{},{},{}'.format(node_count, n_samples, run_id, rho))