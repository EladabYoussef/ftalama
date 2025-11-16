def load_data(file_path):
    import pandas as pd
    return pd.read_csv(file_path)

def preprocess_data(data):
    # Example preprocessing steps
    data = data.dropna()  # Remove missing values
    data['speed'] = data['speed'].clip(lower=0)  # Ensure speed is non-negative
    return data