import pandas as pd

print("🔍 Trying to load CSV...")


df = pd.read_csv('movies.csv')   

print("✅ CSV Loaded Successfully!")
print("📊 Dataset Preview:")
print(df.head())

import matplotlib.pyplot as plt


df = pd.read_csv('movies.csv')   

print(df.head())


df = df.dropna()


top_movies = df.sort_values('vote_average', ascending=False).head(10)
print(top_movies[['title', 'vote_average']])




plt.hist(df['vote_average'], bins=10)

top_movies = df.sort_values('vote_average', ascending=False).head(10)

plt.figure(figsize=(10,6))
plt.barh(top_movies['title'], top_movies['vote_average'], color='skyblue')
plt.xlabel('Rating')
plt.ylabel('Movie Title')
plt.title('Top 10 Highest Rated Movies')
plt.gca().invert_yaxis()  
plt.tight_layout()
plt.show()



import pandas as pd

print("🔍 Trying to load CSV...")

df = pd.read_csv('movies.csv')

print("✅ CSV Loaded Successfully!")
print("📊 Columns in dataset:")
print(df.columns)   
print(df.head())
