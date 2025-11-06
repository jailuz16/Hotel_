import pandas as pd
from analytics.sistema_analytics import OasisMetrics
from datetime import timedelta
import os
import matplotlib.pyplot as plt

inp = 'data/dataset_defects.csv'
out = 'outputs'
os.makedirs(out, exist_ok=True)

df = pd.read_csv(inp, parse_dates=['date'])
start = df['date'].min().date()
for i in range(5):
    day = start + timedelta(days=i)
    snapshot = df[df['date'].dt.date <= day]
    m = OasisMetrics(snapshot)
    openc = m.open_defects(); closed = m.closed_defects(); avg = m.avg_severity(); slope = m.trend()
    snapshot.to_csv(os.path.join(out, f'defs_until_{day}.csv'), index=False)
    counts = snapshot.groupby(snapshot['date'].dt.date).size()
    plt.figure()
    counts.plot(title=f"Defects until {day}")
    plt.xlabel('date'); plt.ylabel('count')
    plt.tight_layout()
    img = os.path.join(out, f'oasis_dash_{i+1}.png')
    plt.savefig(img); plt.close()
    print(f"Saved day {i+1}: open={openc}, closed={closed}, avg={avg:.2f}, slope={slope:.2f}")
