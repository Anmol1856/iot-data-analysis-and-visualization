import pandas as pd

def load_data(file_path):

    df = pd.read_csv(file_path)

    df['noted_date'] = pd.to_datetime(
        df['noted_date'],
        format='%d-%m-%Y %H:%M'
    )

    return df