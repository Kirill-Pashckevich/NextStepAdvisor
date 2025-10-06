import pandas as pd 

pd.set_option("display.max_columns", None)
pd.set_option('display.width', 1000)

incomens = pd.Series([100, 200, 150, 300])
incomens.mean()


