
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
import sys

# Create output directory
os.makedirs('analysis_outputs', exist_ok=True)

# Redirect stdout to file
sys.stdout = open('analysis_results_final.txt', 'w', encoding='utf-8')

print("Loading data...")
try:
    df = pd.read_csv('api_data_aadhar_demographic_merged.csv', parse_dates=['date'], dayfirst=True)
except Exception as e:
    print(f"Error loading data: {e}")
    # Try different encoding or just proceed if partial
    df = pd.read_csv('api_data_aadhar_demographic_merged.csv', encoding='latin1')
    df['date'] = pd.to_datetime(df['date'], dayfirst=True)

print(f"Data Loaded: {df.shape}")
print(f"Date Range: {df['date'].min()} to {df['date'].max()}")

# 1. DEMOGRAPHIC PATTERN ANALYSIS (Aggregate based)
print("\n--- 1. DEMOGRAPHIC PATTERNS ---")
# Total counts
total_5_17 = df['demo_age_5_17'].sum()
total_17_plus = df['demo_age_17_'].sum()
print(f"Total Updates (Age 5-17): {total_5_17}")
print(f"Total Updates (Age 17+): {total_17_plus}")
print(f"Ratio (5-17 : 17+): {total_5_17/total_17_plus:.2f}")

# State-wise distribution
state_stats = df.groupby('state')[['demo_age_5_17', 'demo_age_17_']].sum()
state_stats['total'] = state_stats['demo_age_5_17'] + state_stats['demo_age_17_']
state_stats['ratio_5_17'] = state_stats['demo_age_5_17'] / state_stats['total']
state_stats = state_stats.sort_values('total', ascending=False)
print("\nTop 5 States by Volume:")
print(state_stats.head())

# Plot State Distribution
plt.figure(figsize=(12, 6))
# Using standard matplotlib bar
states = state_stats.head(10).index
totals = state_stats.head(10)['total']
plt.bar(states, totals)
plt.title('Top 10 States by Total Activity')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('analysis_outputs/state_distribution.png')
plt.close()

# 2. TREND ANALYSIS
print("\n--- 2. TEMPORAL TRENDS ---")
daily_stats = df.groupby('date')[['demo_age_5_17', 'demo_age_17_']].sum()
print("\nFirst 5 days activity:")
print(daily_stats.head())

# Plot Time Series
plt.figure(figsize=(12, 6))
plt.plot(daily_stats.index, daily_stats['demo_age_5_17'], label='Age 5-17')
plt.plot(daily_stats.index, daily_stats['demo_age_17_'], label='Age 17+')
plt.title('Daily Activity Trends')
plt.legend()
plt.tight_layout()
plt.savefig('analysis_outputs/daily_trends.png')
plt.close()

# Check for Seasonality/Spikes
# Monthly aggregate
monthly_stats = daily_stats.resample('M').sum()
print("\nMonthly Activity:")
print(monthly_stats)


# 3. ANOMALY DETECTION
print("\n--- 3. ANOMALY DETECTION ---")
# Statistical outliers in daily counts per pincode
# We use Z-score > 3
df['total'] = df['demo_age_5_17'] + df['demo_age_17_']
mean_activity = df['total'].mean()
std_activity = df['total'].std()
print(f"Mean Activity per Pincode/Day: {mean_activity:.2f}, Std: {std_activity:.2f}")

# Define outliers
outliers = df[df['total'] > (mean_activity + 4 * std_activity)] # Using 4 sigma for extreme outliers
print(f"Number of outlier records (>4 sigma): {len(outliers)}")
print("\nTop 5 Extreme Activity Records:")
print(outliers.sort_values('total', ascending=False).head()[['date', 'state', 'district', 'pincode', 'total']])

# Zero activity check (if any)
zero_activity = df[df['total'] == 0]
print(f"Number of records with ZERO activity: {len(zero_activity)}")

# 4. INCLUSION GAPS (Low activity regions)
# Average daily activity per pincode
pincode_stats = df.groupby(['state', 'district', 'pincode'])['total'].mean().reset_index()
low_activity_pincodes = pincode_stats[pincode_stats['total'] < 0.1] # Less than 0.1 update per day average (very low)
print(f"\nPincodes with very low average activity (<0.1/day): {len(low_activity_pincodes)}")
print("Top 5 Districts with most low-activity pincodes:")
print(low_activity_pincodes['district'].value_counts().head())

# 5. PREDICTIVE INDICATORS PREP (Correlation)
# Check correlation between 17+ and 5-17 activity
corr = df[['demo_age_5_17', 'demo_age_17_']].corr()
print("\nCorrelation between Age Groups:")
print(corr)

print("\nAnalysis Complete. Artifacts saved to 'analysis_outputs/'.")
