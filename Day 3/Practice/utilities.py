import json

def read_file(file_name):
    with open(file_name, 'r') as f:
        return f.readlines()

def write_file(file_name, data):
    with open(file_name, 'w') as f:
        json.dump(data, f, indent=4)