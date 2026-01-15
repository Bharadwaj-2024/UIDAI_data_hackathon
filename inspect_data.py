
import pandas as pd

try:
    file_path = 'api_data_aadhar_demographic_merged.csv'
    print(f"Loading {file_path}...")
    # diverse formats handling
    try:
        df = pd.read_csv(file_path, encoding='utf-8')
    except UnicodeDecodeError:
        df = pd.read_csv(file_path, encoding='latin1')
        
    print("\n--- DATA INFO ---")
    print(df.info())
    
    print("\n--- FIRST 5 ROWS ---")
    print(df.head())
    
    print("\n--- COLUMN NAMES ---")
    print(df.columns.tolist())
    
    print("\n--- MISSING VALUES ---")
    print(df.isnull().sum())

except Exception as e:
    print(f"Error: {e}")
