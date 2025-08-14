import pandas as pd

df = pd.read_csv('bestsellers.csv')

# The first rows of the spreadsheet
print(df.head())

# The shape of the spreadhseet
print(df.shape)

# The column names of the spreadsheet
print(df.columns)

# Summary statistics for each column
print(df.describe())

# Removing any duplicates 
df.drop_duplicates(inplace=True)

# Renaming the columns
df.rename(columns={"Name": "Title", "Year": "Publication Year", "User Rating": "Rating"}, inplace=True)

# Converting the price column to a data type
df["Price"] = df["Price"].astype(float)

# anyalzing Author Popularity 
author_counts = df['Author'].value_counts()
print("\n")
print(author_counts)
print("\n")

# average rating by genre 

avg_rating_by_genre = df.groupby("Genre")["Rating"].mean()
print("\n")
print(avg_rating_by_genre)
print("\n")

avg_rating_by_publication_year = df.groupby("Publication Year")["Rating"].mean()
print("\n")
print(avg_rating_by_publication_year)
print("\n")

avg_rating_by_title = df.groupby("Title")["Rating"].mean()
print("\n")
print(avg_rating_by_title)
print("\n")


# Export top selling authors to a CSV file
author_counts.head(10).to_csv("top_authors.csv")

# Export average rating by genre to a CSV file
avg_rating_by_genre.to_csv("avg_rating_by_genre.csv")

# Export average rating by publication year to a CSV file
avg_rating_by_publication_year.to_csv("avg_rating_by_publication_year.csv")

# Export average rating by title to a CSV file
avg_rating_by_title.to_csv("avg_rating_by_title.csv")