
def top_regions(df, n=3):
    return df.groupby('region')['sales'].sum().sort_values(ascending=False).head(n)
