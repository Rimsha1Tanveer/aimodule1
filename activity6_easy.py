import pandas as pd
from textblob import TextBlob

# Load the movie dataset
df = pd.read_csv("imdb_top_1000.csv")

# Ask the user's name
name = input("What is your name? ")

print("Hello", name)
print("Let's find a movie for you!")

# Show available genres
genres = sorted(set(
    genre
    for movie_genres in df["Genre"].dropna()
    for genre in movie_genres.split(", ")
))

print("\nAvailable Genres:")

for i in range(len(genres)):
    print(i + 1, genres[i])

# Ask for genre
choice = int(input("Choose a genre number: "))
genre = genres[choice - 1]

# Ask about mood
mood = input("How do you feel today? ")

# Find mood polarity
mood_polarity = TextBlob(mood).sentiment.polarity

if mood_polarity > 0:
    print("Your mood is Positive")
elif mood_polarity < 0:
    print("Your mood is Negative")
else:
    print("Your mood is Neutral")

# Ask for minimum rating
rating = float(input("Enter minimum IMDB rating: "))

# Find movies
movies = df[
    (df["Genre"].str.contains(genre, case=False, na=False)) &
    (df["IMDB_Rating"] >= rating)
]

# Show 5 movies
print("\nRecommended Movies:")

count = 0

for index, movie in movies.iterrows():

    overview = movie["Overview"]

    # Check the movie description
    polarity = TextBlob(overview).sentiment.polarity

    print(movie["Series_Title"])
    print("Rating:", movie["IMDB_Rating"])
    print("Mood score:", round(polarity, 2))
    print()

    count = count + 1

    if count == 5:
        break

print("Enjoy your movies,", name)