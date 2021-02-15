import os
import re
import numpy as np
import pandas as pd

# # Read datafile to dataframe and name columns based on filename

def df_read_file(file_path):
    names = re.split(",", re.findall("\((.+)\)", file_path)[0])
    return pd.read_csv(file_path, names=names)

# # Read data files in dir into a dict given a key if the meet certain requirements

def data_dir_to_df_dict(data_dir, key_name, reqs_dict={}):
    dfs = {}
    for data_file in os.listdir(data_dir):
        filename, extension = os.path.splitext(data_file)
        # Ignore non data files
        if extension != '.csv':
            continue
        # Check for key value
        key_value = re.findall(key_name+'=([-+]?\d*\.\d+|\d+),', filename)
        if key_value == []:
            continue
        else:
            key_value = float(key_value[0])
        # Check requirements
        req_check = True
        for req_name, req_value in reqs_dict.items():
            prop_value = re.findall(req_name+'=([-+]?\d*\.\d+|\d+),', filename)
            if (prop_value == []) or (int(prop_value[0]) != req_value):
                req_check = False
                break
        # Only if everything checks out
        if req_check:
            dfs[key_value] = df_read_file(data_dir+'/'+data_file)
    print('keys found:', sorted(list(dfs.keys())))
    return dfs

# # Convert keys of a dict to int

def int_keys(dictionary):
    return {int(key) : value for key, value in dictionary.items()}