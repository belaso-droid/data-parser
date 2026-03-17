# utils.py

import os
import json
import logging

def load_config(config_path):
    with open(config_path, 'r') as file:
        config = json.load(file)
    return config

def get_logger(log_level, log_path):
    logger = logging.getLogger()
    logger.setLevel(log_level)
    handler = logging.FileHandler(log_path)
    handler.setLevel(log_level)
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    handler.setFormatter(formatter)
    logger.addHandler(handler)
    return logger

def load_data(file_path, data_type):
    if data_type == 'csv':
        import pandas as pd
        return pd.read_csv(file_path)
    elif data_type == 'json':
        with open(file_path, 'r') as file:
            return json.load(file)
    else:
        raise ValueError('Unsupported data type')

def save_data(data, file_path, data_type):
    if data_type == 'csv':
        import pandas as pd
        pd.DataFrame(data).to_csv(file_path, index=False)
    elif data_type == 'json':
        with open(file_path, 'w') as file:
            json.dump(data, file, indent=4)
    else:
        raise ValueError('Unsupported data type')

def create_dir(dir_path):
    try:
        os.makedirs(dir_path)
    except FileExistsError:
        pass