#! /bin/python

import numpy as np

node_count = 2**11
n_samples = 2**14
# gamma_vals = [1.5 + k*0.25 for k in range(15)]
gamma_vals = [1.0 + 0.1*k for k in range(1, 60+1)]
x_0_vals = [10.0**k for k in range(-4, 2+1)]

# for rho in np.linspace(0.0, 1.0, num=101):
for gamma in gamma_vals:
    for x_0 in x_0_vals:
        print('{},{},{},{}'.format(node_count, n_samples, gamma, x_0))