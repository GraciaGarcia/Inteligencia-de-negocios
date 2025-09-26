# Import pandas as pd
import pandas as pd


# Assign the filename: file
file = 'ESTABLECIMIENTOS_DE_SALUD.csv'


# Read the file into a DataFrame: df
df = pd.read_csv(file)


# View the head of the DataFrame
print(df.head())