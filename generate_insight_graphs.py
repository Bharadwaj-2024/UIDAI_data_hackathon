
import pandas as pd
import matplotlib.pyplot as plt
import os

# Create directory
output_dir = 'insight_graphs'
os.makedirs(output_dir, exist_ok=True)

# Load Data
try:
    df = pd.read_csv('api_data_aadhar_demographic_merged.csv', parse_dates=['date'], dayfirst=True)
except:
    df = pd.read_csv('api_data_aadhar_demographic_merged.csv', encoding='latin1')
    df['date'] = pd.to_datetime(df['date'], dayfirst=True)

# Set style
plt.style.use('ggplot')

# GRAPH 1: The "Fiscal Rush" & "Blackout" (Time Series)
daily = df.groupby('date')[['demo_age_5_17', 'demo_age_17_']].sum().sum(axis=1)
plt.figure(figsize=(10, 6))
plt.plot(daily.index, daily.values, color='#2563eb', linewidth=2)
plt.title('Insight 1 & 2: The "Fiscal Rush" & "August Blackout"', fontsize=14)
plt.ylabel('Daily Updates', fontsize=12)
plt.xlabel('Date', fontsize=12)
# Annotate March Spike
max_date = daily.idxmax()
max_val = daily.max()
plt.annotate('March "Fiscal" Spike\n(11M+ Updates)', xy=(max_date, max_val), xytext=(max_date, max_val),
             arrowprops=dict(facecolor='black', shrink=0.05),
             horizontalalignment='left', verticalalignment='top')
# Annotate August Blackout
aug_data = daily['2025-08-01':'2025-08-31']
if len(aug_data) > 0:
    min_date = aug_data.index[0]
    plt.annotate('August Data Blackout', xy=(min_date, 0), xytext=(min_date, max_val/3),
                 arrowprops=dict(facecolor='red', shrink=0.05))

plt.grid(True, linestyle='--', alpha=0.7)
plt.tight_layout()
plt.savefig(f'{output_dir}/insight_1_trends.png')
print("Generated insight_1_trends.png")


# GRAPH 2: The "Child Update Gap" (State Comparison)
state_stats = df.groupby('state')[['demo_age_5_17', 'demo_age_17_']].sum()
state_stats['total'] = state_stats['demo_age_5_17'] + state_stats['demo_age_17_']
state_stats['Child_Ratio'] = (state_stats['demo_age_5_17'] / state_stats['total']) * 100

# Select specific interesting states
states_to_plot = ['Madhya Pradesh', 'Uttar Pradesh', 'West Bengal', 'Maharashtra']
subset = state_stats.loc[states_to_plot].sort_values('Child_Ratio', ascending=False)

plt.figure(figsize=(10, 6))
bars = plt.bar(subset.index, subset['Child_Ratio'], color=['#34d399', '#60a5fa', '#facc15', '#f87171'])
plt.title('Insight 3: Child Update Compliance (Age 5-17)', fontsize=14)
plt.ylabel('Percentage of Total Updates (%)', fontsize=12)
plt.axhline(y=11, color='black', linestyle='--', label='National Avg (11%)')
plt.legend()

# Add value labels
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height,
             f'{height:.1f}%',
             ha='center', va='bottom')

plt.tight_layout()
plt.savefig(f'{output_dir}/insight_2_child_gap.png')
print("Generated insight_2_child_gap.png")


# GRAPH 3: Anomalies (Scatter Plot)
df['total'] = df['demo_age_5_17'] + df['demo_age_17_']
# Filter out zeros for log scale or better visualization
plot_df = df[df['total'] > 0].copy()

plt.figure(figsize=(10, 6))
# Create a simple index for x-axis
x = range(len(plot_df))
y = plot_df['total']

# Color code anomalies
colors = ['red' if val > 10000 else 'gray' for val in y]
sizes = [50 if val > 10000 else 5 for val in y]
alphas = [1.0 if val > 10000 else 0.3 for val in y]

plt.scatter(x, y, c=colors, s=sizes, alpha=0.5)
plt.title('Insight 4: Hyper-Active Anomalies (Potential Fraud)', fontsize=14)
plt.ylabel('Updates per Pincode/Day', fontsize=12)
plt.xlabel('Records', fontsize=12)

# Annotate extreme
extreme_count = len(plot_df[plot_df['total'] > 10000])
plt.text(0, plot_df['total'].max(), f'{extreme_count} Extreme Outliers\n(>10k updates)', 
         color='red', fontweight='bold', ha='left', va='top')

plt.tight_layout()
plt.savefig(f'{output_dir}/insight_3_anomalies.png')
print("Generated insight_3_anomalies.png")

