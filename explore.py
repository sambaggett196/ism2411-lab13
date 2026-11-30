# Self-Assesment Questions
# 1. A boolean filter acts like a question that asks each row in the DataFrame whether it meets certain criteria. Allowing only data that matches your conditions to pass through.
# 2. df["revenue"] returns a 1D series, while df[["revenue"]] returns a 2D DataFrame.
# 3. The single most compelling reason to choose pandas over Excel is reproducible automation. It turns manual steps into a repeatable script that runs the same way every time.

import pandas as pd

# Exercise 1:
df = pd.read_csv('data/retail_sales.csv')
print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

# Exercise 2:
south = df[df['region'] == 'South']
print(len(south))
print(south.head())

# Exercise 3:
df.sort_values('revenue', ascending=False).head(5)

# Exercise 4:
big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]

# Exercise 5:
df['per_unit'] = df['revenue'] / df['quantity']
print(df.head())
print(df['per_unit'].mean())

# Exercise 6:
print(df['region'].unique())
print(df['region'].value_counts())

# Exercise 7:
df_subset = df[['region', 'product', 'revenue']]
print(df_subset.shape)

# Exercise 8:
df.to_csv('data/explored.csv', index=False)