import os
import re
import numpy as np
import pandas as pd
from scipy.stats import linregress

# # Returns list of datafiles in a given dir

def get_datafiles_list(data_dir, reqs_dict={}, extension='.csv'):
    datafiles_list = []
    for filename in os.listdir(data_dir):
        # Ignore non data files
        _, ext = os.path.splitext(filename)
        if ext != extension:
            continue
        datafiles_list.append(os.path.join(data_dir,filename))
    return datafiles_list

# # Filters a list of datafiles for only those that meet certain requirements

def filter_datafiles_list(datafiles_list, reqs_dict):
    filtered_datafiles_list = []
    for datafile in datafiles_list:
        filename = os.path.basename(datafile)
        req_check = True
        for req_name, req_value in reqs_dict.items():
            value = re.findall(req_name+'=(.+?),', filename)
            if (value == []) or (str(value[0]) != str(req_value)):
                req_check = False
                break
        if not req_check:
            continue
        filtered_datafiles_list.append(datafile)
    return filtered_datafiles_list

# # Organizes a datafiles in a dict given a key

def datafiles_dict_add_key(datafiles, key_name, key_type):
    if isinstance(datafiles, list):
        result = {}
        for datafile in datafiles:
            filename = os.path.basename(datafile)
            key_val = re.findall(key_name+'=(.+?),', filename)
            if key_val == []:
                continue
            key_val = key_type(key_val[0])
            if key_val not in result.keys():
                result[key_val] = []
            result[key_val].append(datafile)
        return result
    elif isinstance(datafiles, dict):
        for key in datafiles.keys():
            datafiles[key] = datafiles_dict_add_key(datafiles[key], key_name, key_type)
        return datafiles

def datafiles_dict(datafiles, keys_dict):
    for key_name, key_type in keys_dict.items():
        datafiles = datafiles_dict_add_key(datafiles, key_name, key_type)
    return datafiles

# # Make each dict entry correspond to only one datafile

def make_unique_dict(datafiles):
    if isinstance(datafiles, list):
        return datafiles[0]
    elif isinstance(datafiles, dict):
        for key in datafiles.keys():
            datafiles[key] = make_unique_dict(datafiles[key])
        return datafiles

# # Read datafile to dataframe and name columns based on filename

def df_read_datafile(datafile, set_index=False):
    filename = os.path.basename(datafile)
    names = re.split(",", re.findall("\((.+)\)", filename)[0])
    df = pd.read_csv(datafile, names=names)
    if set_index:
        df = df.set_index(names[0])
    return df

# # Read datafile to dataframe and name columns based on filename (works for single file, list and dict of files)

def df_read_datafiles(datafiles):
    if isinstance(datafiles, str):
        return df_read_datafile(datafiles)
    elif isinstance(datafiles, list):
        return [df_read_datafile(datafile) for datafile in datafiles]
    elif isinstance(datafiles, dict):
        for key in datafiles.keys():
            datafiles[key] = df_read_datafiles(datafiles[key])
        return datafiles

def df_read_datadir_unique(data_dir, reqs_dict={}, keys_dict={}):
    datafiles = get_datafiles_list(data_dir)
    datafiles = filter_datafiles_list(datafiles, reqs_dict)
    datafiles = datafiles_dict(datafiles, keys_dict)
    datafiles = make_unique_dict(datafiles)
    return df_read_datafiles(datafiles)

# def average_over(datafiles, field):
#     df = pd.DataFrame()
#     idents = []
#     for datafile in datafiles:
#         filename = os.path.basename(datafile)
#         ident = re.findall(filed+'=(.+?),', filename)[0]
#         idents.append(ident)
#         df = df_read_datafiles(data_dir+filename)
#         df.sort_values(by=['beta'], inplace=True)
#         dfs[node_count]['beta'] = df['beta']
#         dfs[node_count][run_id] = df['cost_avg']
#     dfs[node_count]['cost_avg'] = dfs[node_count][idents].mean(axis=1)
#     dfs[node_count] = dfs[node_count].drop(idents, axis=1)
#     return dfs



"""

# # Returns list of datafiles in a given dir that meet given requirements

def filter_filenames(data_dir, reqs_dict={}):
    filenames = []
    for filename in os.listdir(data_dir):
        # Ignore non data files
        _, extension = os.path.splitext(filename)
        if extension != '.csv':
            continue
        # Check requirements
        req_check = True
        for req_name, req_value in reqs_dict.items():
            value = re.findall(req_name+'=(.+?),', filename)
            if (value == []) or (str(value[0]) != str(req_value)):
                req_check = False
                break
        if not req_check:
            continue
        filenames.append(filename)
    return filenames

# # Organizes a list of filenames into a dictionary of filenames given a key

def filenames_list_to_dict(filenames_list, key_name, key_type=str):
    filenames_dict = {}
    for filename in filenames_list:
        key_val = re.findall(key_name+'=(.+?),', filename)
        if key_val == []:
            continue
        key_val = key_type(key_val[0])
        if key_val not in filenames_dict.keys():
            filenames_dict[key_val] = []
        filenames_dict[key_val].append(filename)
    return filenames_dict

def filenames_dict(filenames, key_name, key_type=str):
    if isinstance(filenames, list):
        return filenames_list_to_dict(filenames, key_name, key_type)
    elif isinstance(filenames, dict):
        for key in filenames.keys():
            filenames[key] = filenames_dict(filenames[key], key_name, key_type)
        return filenames

def make_unique_dict(filenames):
    if isinstance(filenames, list):
        return filenames[0]
    elif isinstance(filenames, dict):
        for key in filenames.keys():
            filenames[key] = make_unique_dict(filenames[key])
        return filenames

# # Read datafile to dataframe and name columns based on filename

def df_read_file(file_path):
    names = re.split(",", re.findall("\((.+)\)", file_path)[0])
    return pd.read_csv(file_path, names=names)

def df_read_filenames_dict(data_dir, filenames):
    if isinstance(filenames, dict):
        for key in filenames.keys():
            filenames[key] = df_read_filenames_dict(data_dir, filenames[key])
        return filenames
    elif isinstance(filenames, str):
        return df_read_file(data_dir+'/'+filenames)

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
    return dfs

# # Convert keys of a dict to int

def int_keys(dictionary):
    return {int(key) : value for key, value in dictionary.items()}

"""