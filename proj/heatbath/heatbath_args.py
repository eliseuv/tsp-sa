#! /bin/python

# node_count = 2**11
n_samples = 2**22

for run_id in range(60):
    for nc in range(4, 11+1):
        node_count = 2**nc
        print('{},{},{}'.format(node_count, n_samples, run_id))