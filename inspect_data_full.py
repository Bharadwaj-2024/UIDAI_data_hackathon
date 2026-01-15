
import pandas as pd
import sys

# Set pandas display options to ensure we see everything
pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', None)
pd.set_option('display.width', 1000)

try:
    file_path = 'api_data_aadhar_demographic_merged.csv'
    try:
        df = pd.read_csv(file_path, encoding='utf-8')
    except UnicodeDecodeError:
        df = pd.read_csv(file_path, encoding='latin1')
        
    with open('data_info.txt', 'w', encoding='utf-8') as f:
        f.write("--- COLUMNS ---\n")
        f.write(str(df.columns.tolist()) + "\n\n")
        f.write("--- DTYPES ---\n")
        f.write(str(df.dtypes) + "\n\n")
        f.write("--- HEAD ---\n")
        f.write(df.head().to_string() + "\n\n")
        f.write("--- DESCRIBE ---\n")
        f.write(df.describe().to_string() + "\n")

except Exception as e:
    with open('data_info.txt', 'w') as f:
        f.write(f"Error: {e}")
