
import pandas as pd
def load_clean(path):
    df = pd.read_csv(path, parse_dates=['order_date'])
    df['month'] = df['order_date'].dt.to_period('M').astype(str)
    df['profit_margin'] = df['profit'] / df['sales']
    return df
