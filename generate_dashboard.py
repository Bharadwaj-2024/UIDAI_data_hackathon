
import pandas as pd
import json
import os

# Load data
try:
    df = pd.read_csv('api_data_aadhar_demographic_merged.csv', parse_dates=['date'], dayfirst=True)
except:
    df = pd.read_csv('api_data_aadhar_demographic_merged.csv', encoding='latin1')
    df['date'] = pd.to_datetime(df['date'], dayfirst=True)

# 1. Age Distribution
total_5_17 = int(df['demo_age_5_17'].sum())
total_17_plus = int(df['demo_age_17_'].sum())

# 2. Temporal Trends (Monthly for smoother chart)
daily = df.groupby('date')[['demo_age_5_17', 'demo_age_17_']].sum().reset_index()
daily['date_str'] = daily['date'].dt.strftime('%Y-%m-%d')
dates = daily['date_str'].tolist()
trend_5_17 = daily['demo_age_5_17'].tolist()
trend_17_plus = daily['demo_age_17_'].tolist()

# 3. State Distribution
state_stats = df.groupby('state')[['demo_age_5_17', 'demo_age_17_']].sum()
state_stats['total'] = state_stats['demo_age_5_17'] + state_stats['demo_age_17_']
state_stats = state_stats.sort_values('total', ascending=False).head(10)
top_states = state_stats.index.tolist()
state_totals = state_stats['total'].tolist()
state_5_17 = state_stats['demo_age_5_17'].tolist()
state_17_plus = state_stats['demo_age_17_'].tolist()

# 4. Anomalies
df['total'] = df['demo_age_5_17'] + df['demo_age_17_']
mean_val = df['total'].mean()
std_val = df['total'].std()
outliers = df[df['total'] > (mean_val + 4 * std_val)].sort_values('total', ascending=False).head(10)
anomaly_list = outliers[['date', 'state', 'district', 'pincode', 'total']].copy()
anomaly_list['date'] = anomaly_list['date'].dt.strftime('%Y-%m-%d')
anomalies_json = anomaly_list.to_dict(orient='records')

# HTML Template
html_content = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>UIDAI Demographic Analysis Dashboard</title>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap" rel="stylesheet">
    <style>
        :root {{
            --bg-color: #0f172a;
            --card-bg: #1e293b;
            --text-primary: #f1f5f9;
            --text-secondary: #94a3b8;
            --accent-blue: #3b82f6;
            --accent-purple: #8b5cf6;
            --danger: #ef4444;
            --success: #10b981;
        }}
        
        body {{
            font-family: 'Inter', sans-serif;
            background-color: var(--bg-color);
            color: var(--text-primary);
            margin: 0;
            padding: 20px;
        }}
        
        .container {{
            max_width: 1400px;
            margin: 0 auto;
        }}
        
        header {{
            margin-bottom: 30px;
            border-bottom: 1px solid #334155;
            padding-bottom: 20px;
        }}
        
        h1 {{
            margin: 0;
            font-weight: 700;
            background: linear-gradient(to right, #60a5fa, #a78bfa);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }}
        
        .subtitle {{
            color: var(--text-secondary);
            margin-top: 5px;
        }}
        
        .grid {{
            display: grid;
            grid-template-columns: repeat(12, 1fr);
            gap: 20px;
        }}
        
        .card {{
            background-color: var(--card-bg);
            border-radius: 12px;
            padding: 20px;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
        }}
        
        .col-span-4 {{ grid-column: span 4; }}
        .col-span-6 {{ grid-column: span 6; }}
        .col-span-8 {{ grid-column: span 8; }}
        .col-span-12 {{ grid-column: span 12; }}
        
        h2 {{
            font-size: 1.25rem;
            margin-top: 0;
            margin-bottom: 15px;
            color: var(--text-primary);
            border-left: 4px solid var(--accent-blue);
            padding-left: 10px;
        }}
        
        .stat-value {{
            font-size: 2.5rem;
            font-weight: 700;
        }}
        
        .stat-label {{
            color: var(--text-secondary);
            font-size: 0.875rem;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }}
        
        table {{
            width: 100%;
            border-collapse: collapse;
            font-size: 0.9rem;
        }}
        
        th {{
            text-align: left;
            padding: 10px;
            color: var(--text-secondary);
            border-bottom: 1px solid #334155;
        }}
        
        td {{
            padding: 10px;
            border-bottom: 1px solid #334155;
        }}
        
        tr:last-child td {{ border-bottom: none; }}
        
        .anomaly-row:hover {{
            background-color: rgba(239, 68, 68, 0.1);
        }}
        
        .badge {{
            padding: 4px 8px;
            border-radius: 4px;
            font-size: 0.75rem;
            font-weight: 600;
        }}
        
        .badge-danger {{ background-color: rgba(239, 68, 68, 0.2); color: var(--danger); }}
        
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>Aadhaar Demographic Analytics</h1>
            <div class="subtitle">Interactive Insights Dashboard | Analysis Period: Mar 2025 - Dec 2025</div>
        </header>
        
        <div class="grid">
            <!-- Key Stats -->
            <div class="card col-span-4">
                <div class="stat-label">Total Updates Analyzed</div>
                <div class="stat-value" style="color: var(--accent-blue);">{total_5_17 + total_17_plus:,}</div>
            </div>
            <div class="card col-span-4">
                <div class="stat-label">Child Updates (5-17)</div>
                <div class="stat-value" style="color: var(--success);">{total_5_17:,}</div>
            </div>
            <div class="card col-span-4">
                <div class="stat-label">Critical Data Gap</div>
                <div class="stat-value" style="color: var(--danger);">Aug 2025</div>
                <div style="font-size: 0.9rem; color: var(--text-secondary);">Zero activity recorded</div>
            </div>
            
            <!-- Trends Chart -->
            <div class="card col-span-8">
                <h2>Temporal Update Trends</h2>
                <canvas id="trendChart"></canvas>
            </div>
            
            <!-- Age Distribution -->
            <div class="card col-span-4">
                <h2>Demographic Split</h2>
                <div style="height: 250px; display: flex; align-items: center; justify-content: center;">
                    <canvas id="ageChart"></canvas>
                </div>
            </div>
            
            <!-- Top States -->
            <div class="card col-span-6">
                <h2>Top 10 High-Volume States</h2>
                <canvas id="stateChart"></canvas>
            </div>
            
            <!-- Anomalies List -->
            <div class="card col-span-6">
                <h2>Top 10 Anomaly Hotspots (>4σ)</h2>
                <table>
                    <thead>
                        <tr>
                            <th>Date</th>
                            <th>State</th>
                            <th>District</th>
                            <th>Pincode</th>
                            <th>Volume</th>
                        </tr>
                    </thead>
                    <tbody>
                        {"".join([f"<tr class='anomaly-row'><td>{r['date']}</td><td>{r['state']}</td><td>{r['district']}</td><td>{r['pincode']}</td><td><span class='badge badge-danger'>{r['total']}</span></td></tr>" for r in anomalies_json])}
                    </tbody>
                </table>
            </div>
        </div>
    </div>

    <script>
        // Data from Python
        const dates = {json.dumps(dates)};
        const trend5_17 = {json.dumps(trend_5_17)};
        const trend17_plus = {json.dumps(trend_17_plus)};
        
        const topStates = {json.dumps(top_states)};
        const state5_17 = {json.dumps(state_5_17)};
        const state17_plus = {json.dumps(state_17_plus)};
        
        // 1. Trend Chart
        const ctxTrend = document.getElementById('trendChart').getContext('2d');
        new Chart(ctxTrend, {{
            type: 'line',
            data: {{
                labels: dates,
                datasets: [
                    {{
                        label: 'Age 5-17',
                        data: trend5_17,
                        borderColor: '#10b981',
                        backgroundColor: 'rgba(16, 185, 129, 0.1)',
                        fill: true,
                        tension: 0.4
                    }},
                    {{
                        label: 'Age 17+',
                        data: trend17_plus,
                        borderColor: '#3b82f6',
                        backgroundColor: 'rgba(59, 130, 246, 0.1)',
                        fill: true,
                        tension: 0.4
                    }}
                ]
            }},
            options: {{
                responsive: true,
                plugins: {{
                    legend: {{ labels: {{ color: '#94a3b8' }} }}
                }},
                scales: {{
                    y: {{
                        grid: {{ color: '#334155' }},
                        ticks: {{ color: '#94a3b8' }}
                    }},
                    x: {{
                        grid: {{ display: false }},
                        ticks: {{ color: '#94a3b8' }}
                    }}
                }}
            }}
        }});

        // 2. Age Chart
        const ctxAge = document.getElementById('ageChart').getContext('2d');
        new Chart(ctxAge, {{
            type: 'doughnut',
            data: {{
                labels: ['Age 5-17', 'Age 17+'],
                datasets: [{{
                    data: [{total_5_17}, {total_17_plus}],
                    backgroundColor: ['#10b981', '#3b82f6'],
                    borderWidth: 0
                }}]
            }},
            options: {{
                responsive: true,
                plugins: {{
                    legend: {{ position: 'bottom', labels: {{ color: '#94a3b8' }} }}
                }}
            }}
        }});
        
        // 3. State Chart
        const ctxState = document.getElementById('stateChart').getContext('2d');
        new Chart(ctxState, {{
            type: 'bar',
            data: {{
                labels: topStates,
                datasets: [
                    {{
                        label: 'Age 5-17',
                        data: state5_17,
                        backgroundColor: '#10b981'
                    }},
                    {{
                        label: 'Age 17+',
                        data: state17_plus,
                        backgroundColor: '#3b82f6'
                    }}
                ]
            }},
            options: {{
                responsive: true,
                plugins: {{
                    legend: {{ labels: {{ color: '#94a3b8' }} }}
                }},
                scales: {{
                    x: {{ stacked: true, ticks: {{ color: '#94a3b8' }} }},
                    y: {{ stacked: true, grid: {{ color: '#334155' }}, ticks: {{ color: '#94a3b8' }} }}
                }}
            }}
        }});
    </script>
</body>
</html>
"""

with open('aadhaar_dashboard.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("Dashboard generated: aadhaar_dashboard.html")
