import pandas as pd
import numpy as np

class OasisMetrics:
    def __init__(self, df: pd.DataFrame):
        self.df = df.copy()
        if 'date' in self.df.columns:
            self.df['date'] = pd.to_datetime(self.df['date']).dt.date

    def coverage(self, total, run):
        return run/total if total>0 else 0.0

    def open_defects(self):
        return len(self.df[self.df['state']=='open'])

    def closed_defects(self):
        return len(self.df[self.df['state']=='closed'])

    def avg_severity(self):
        return float(self.df['severity'].mean()) if len(self.df)>0 else 0.0

    def trend(self, days=7):
        counts = self.df.groupby('date').size().reset_index(name='count').tail(days)
        if len(counts)<2: return 0.0
        x = np.arange(len(counts)); y = counts['count'].values
        return float(np.polyfit(x,y,1)[0])

    def exit_criteria(self):
        return {
            'coverage_ok': self.coverage(100,85) >= 0.8,
            'no_critical_open': self.df[(self.df['severity']>=9)&(self.df['state']=='open')].empty,
            'open_under_limit': self.open_defects() <= 8,
            'trend_down': self.trend() <= 0
        }
