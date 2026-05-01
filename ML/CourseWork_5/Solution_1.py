import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = pd.read_csv("football_data.csv")   # i did converted the pdf data to .csv for easy handling 

print("First 5 rows of data are:")
print(data.head())

print("\nMissing values in each column:")
print(data.isnull().sum())

# 1. Distribution of Market Value ---
plt.figure(figsize=(8, 5))
sns.histplot(data['market_value'], bins=30, kde=True, color='skyblue')
plt.title("Distribution of Player Market Value")
plt.xlabel("Market Value (in millions)")
plt.ylabel("Count of Players")
plt.show()

# 2. Market Value by Position Category ---
plt.figure(figsize=(8, 5))
sns.boxplot(x='position_cat', y='market_value', data=data, palette='viridis')
plt.title("Market Value across Position Categories")
plt.xlabel("Position Category (1=Attackers, 2=Midfielders, 3=Defenders, 4=Goalkeepers)")
plt.ylabel("Market Value")
plt.show()

# 3. Market Value vs Age ---
plt.figure(figsize=(8, 5))
sns.scatterplot(x='age', y='market_value', data=data, hue='position_cat', palette='coolwarm')
plt.title("Relation between Age and Market Value")
plt.xlabel("Age")
plt.ylabel("Market Value")
plt.show()

# 4. Market Value vs FPL Points ---
plt.figure(figsize=(8, 5))
sns.regplot(x='fpl_points', y='market_value', data=data, scatter_kws={'alpha':0.6})
plt.title("FPL Points vs Market Value")
plt.xlabel("FPL Points")
plt.ylabel("Market Value")
plt.show()

# 5. Average Market Value by Club ---
top_clubs = data.groupby('club')['market_value'].mean().sort_values(ascending=False).head(10)
plt.figure(figsize=(10, 6))
sns.barplot(x=top_clubs.values, y=top_clubs.index, palette='mako')
plt.title("Top 10 Clubs by Average Player Market Value")
plt.xlabel("Average Market Value")
plt.ylabel("Club")
plt.show()

print("\nObservations ")
print("1. Most players have market values below 20 million.")
print("2. Attackers generally have higher market values than defenders and goalkeepers.")
print("3. Younger players (age < 25) often have high market values.")
print("4. There is a positive relationship between FPL points and market value.")
print("5. Top clubs like Chelsea, Manchester City, and Arsenal have higher average player values.")
