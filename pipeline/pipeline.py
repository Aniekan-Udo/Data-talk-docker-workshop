import sys
import pandas as pd
print('argument', sys.argv)

month = int(sys.argv[1])

df = pd.DataFrame({"day":[1,2], "number_of_passangers":[3,4]})

df['month']=month

print(df)
df.to_parquet(f"output_{month}.parquet")

print(f'Hello pipepline, month={month}')