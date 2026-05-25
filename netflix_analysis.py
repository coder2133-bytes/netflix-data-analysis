# Netflix Data Analysis Project
# Author: Bhumika Kansal
# Tools Used: Python, Pandas, NumPy, Matplotlib

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ---------------- LOADING DATASET ----------------

df = pd.read_csv('netflix_titles.csv')

# ---------------- DATA OVERVIEW ----------------

print(df.head(10))
print(df.shape)
print(df.describe())
print(df.info())
print(df.isnull().sum())
print(df.columns)

# ---------------- DATA CLEANING ----------------

# Filling missing values
df['director'] = df['director'].fillna('Unknown')
df['cast'] = df['cast'].fillna('Not Available')
df['country'] = df['country'].fillna('Unknown')

# Dropping rows with missing important values
df.dropna(subset=['date_added', 'rating', 'duration'], inplace=True)

# Checking missing values after cleaning
print(df.isnull().sum())

# ---------------- EXPLORATORY DATA ANALYSIS ----------------

print(df['type'].value_counts())
print(df['rating'].value_counts())
print(df['country'].value_counts().head(10))

# ---------------- TOP 10 COUNTRIES ANALYSIS ----------------

top_countries = df['country'].value_counts().head(10)
plt.figure(figsize=(10, 6))
plt.pie(top_countries.values,
        labels=top_countries.index,
        autopct='%1.1f%%')
plt.title('Top 10 Countries with Most Titles on Netflix')
plt.tight_layout()
plt.show()

# ---------------- COUNTRY VS TYPE ANALYSIS ----------------

# Top 10 countries by number of titles
top_countries = df['country'].value_counts().head(10).index
# Filter dataset for only top countries
filtered_df = df[df['country'].isin(top_countries)]
# Group by country and type
country_type = filtered_df.groupby(['country', 'type']).size().unstack()
# Plotting
country_type.plot(kind='bar',
                  figsize=(10,5))
plt.title('Top Countries by Movies and TV Shows')
plt.xlabel('Country')
plt.ylabel('Number of Titles')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()

# ---------------- TOP GENRES ANALYSIS ----------------

top_genres = df['listed_in'].value_counts().head(10)
plt.figure(figsize=(12, 5))
plt.bar(top_genres.index,
        top_genres.values)
plt.xticks(rotation=45, ha='right')
plt.title('Top Genres on Netflix')
plt.xlabel('Genre')
plt.ylabel('Number of Titles')
plt.tight_layout()
plt.show()

# ---------------- TOP DIRECTORS ANALYSIS ----------------
top_directors = df[df['director'] != 'Unknown']['director'].value_counts().head(10)
plt.figure(figsize=(12, 5))
plt.bar(top_directors.index,
        top_directors.values)
plt.xticks(rotation=45, ha='right')
plt.title('Top Directors on Netflix')
plt.xlabel('Director')
plt.ylabel('Number of Titles')
plt.tight_layout()
plt.show()

# ---------------- RELEASE YEAR TREND ANALYSIS ----------------

yearly_content = df['release_year'].value_counts().sort_index()
plt.figure(figsize=(10, 5))
plt.plot(yearly_content.index,
         yearly_content.values, marker = 'o', color='red')
plt.title('Netflix Content Release Trend')
plt.xlabel('Release Year')
plt.ylabel('Number of Titles')
plt.grid(True)
plt.tight_layout()
plt.show()
