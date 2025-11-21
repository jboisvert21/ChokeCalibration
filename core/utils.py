import pandas as pd
import sys, os


def resource_path(relative_path):
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)

def load_csv(path):
    if not os.path.exists(path):
        raise FileNotFoundError(f"CSV file not found: {path}")

    try:
        return pd.read_csv(path)
    except Exception as e:
        raise RuntimeError(f"Error loading CSV '{path}': {e}")


def load_all_data():
    csv_paths = { 
        "0.75": resource_path("core/data/0.75 Data.csv"),
        "0.8": resource_path("core/data/0.8 Data.csv"),
        "0.84": resource_path("core/data/0.84 Data.csv"),
        "0.9": resource_path("core/data/0.9 Data.csv"),
        "1.0": resource_path("core/data/1.0 Data.csv"),
    }

    data = {}

    for alias, path in csv_paths.items():
        data[alias] = load_csv(path)

    return data
