
import pandas as pd
import numpy as np
import sys

# Redirect to file
sys.stdout = open('clean_results_final.txt', 'w', encoding='utf-8')

try:
    df = pd.read_csv('api_data_aadhar_demographic_merged.csv', encoding='latin1', parse_dates=['date'], dayfirst=True)
    
    # 1. CLEANING DUPLICATES
    initial_count = len(df)
    df_clean = df.drop_duplicates()
    final_count = len(df_clean)
    print(f"Removed {initial_count - final_count} duplicate rows ({(initial_count - final_count)/initial_count:.1%})")
    
    # 2. CLEANING STATES
    # Map known cities to states or fix typos
    state_map = {
        'Jaipur': 'Rajasthan',
        'Madanapalle': 'Andhra Pradesh',
        'Raja Annamalai Puram': 'Tamil Nadu',
        '100': np.nan, # Garbage
        # Add a heuristic: if count is extremely low (<100), might be garbage
    }
    
    df_clean['state'] = df_clean['state'].replace(state_map)
    
    # Remove rows with invalid states (numbers or garbage)
    # We'll filter out states that appear very infrequently (likely typo/garbage) if they aren't mapped
    state_counts = df_clean['state'].value_counts()
    valid_states = state_counts[state_counts > 10].index # Arbitrary threshold for "real" states
    df_clean = df_clean[df_clean['state'].isin(valid_states)]
    
    print(f"Rows after state cleaning: {len(df_clean)}")

    # 3. RE-ANALYSIS ON CLEAN DATA
    
    # A. True Volume
    total_vol = df_clean['demo_age_5_17'].sum() + df_clean['demo_age_17_'].sum()
    print(f"True Total Volume: {total_vol}")
    
    # B. True Child Ratio
    child_vol = df_clean['demo_age_5_17'].sum()
    print(f"True Child Ratio: {child_vol/total_vol:.2%}")

    # C. Re-evaluating the "High Volume" Pincodes (Fraud Check)
    # Did the anomalies disappear after removing duplicates?
    df_clean['total'] = df_clean['demo_age_5_17'] + df_clean['demo_age_17_']
    
    # Group by pincode/date again to see if multiple entries existed for same pincode-date
    # If they did, it means multiple operators were uploading for the same pincode?
    # Actually, the original data is at pincode level. 
    # If duplicates existed, it means the SAME record was present twice.
    # Now let's look for outliers in the CLEAN data
    
    mean_act = df_clean['total'].mean()
    std_act = df_clean['total'].std()
    
    real_outliers = df_clean[df_clean['total'] > (mean_act + 4 * std_act)]
    print(f"True Anomaly Count (>4 sigma): {len(real_outliers)}")
    print("Top 5 True Anomalies:")
    print(real_outliers.sort_values('total', ascending=False).head()[['date', 'state', 'pincode', 'total']])
    
    # D. New Insight: Operator Efficiency? or "Ghost Centers"?
    # Calculate consistency. 
    # Do some pincodes appear everyday?
    pincode_counts = df_clean['pincode'].value_counts()
    print(f"\nMost Consistent Pincode (Days Active): {pincode_counts.max()} (Max possible ~300)")
    
    # E. State Efficiency (Avg per pincode)
    state_efficiency = df_clean.groupby('state')['total'].mean().sort_values(ascending=False)
    print("\nAvg Updates per Pincode-Day by State (Efficiency/Load):")
    print(state_efficiency.head())

except Exception as e:
    print(e)
