import pandas as pd
import sys
print(sys.executable)

df = pd.read_csv("messages.csv", sep=",", encoding="utf-8", header=0)
# print(df.shape)
# print(df.head)
# print(df.iloc[2425])
df_slice = df.iloc[2425:3425]
df_relevant = df[["Author", "Content"]]
df_group = df_relevant.groupby("Author").size().sort_values(ascending = False)
# print(df_slice.head)
print("Count 2025 - Total Contribution (WIP)")
print(df_group)
# print(df_slice.iloc[0])
# print(df)
# print(df.groupby("AuthorID"))