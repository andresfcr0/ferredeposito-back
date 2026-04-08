import pandas

def get_data(file_path):
    data = pandas.read_csv(file_path)
    return data

