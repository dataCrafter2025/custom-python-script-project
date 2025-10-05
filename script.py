import pandas as pd 
import os 
input_file="input/data.xlsx"

if not os.path.exists(input_file):
    print("Input File not Found !  Please Check 'input/' folder")
    exit()

df=pd.read_excel(input_file)

print("Original data")

print(df.head())

df_cleaned=df.drop_duplicates()

output_file="output/cleaned_data.xlsx"

df_cleaned.to_excel(output_file,index=False)

print(f"script run completed! Clean file saved as '{output_file}'")



