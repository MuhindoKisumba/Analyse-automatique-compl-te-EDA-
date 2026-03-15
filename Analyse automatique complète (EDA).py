import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("data.csv")

print("Dimensions :", df.shape)
print(df.describe())
print(df.isnull().sum())

sns.pairplot(df)
plt.show()

sns.heatmap(df.corr(numeric_only=True), annot=True)
plt.show()
