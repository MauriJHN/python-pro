"""App that analyzes movie data"""
# Copyright (c) 2025 Mauricio Hernandez Navarro


import csv
import sys
from enum import Enum
import pandas as pd
import matplotlib.pyplot as plt


validation_info = []


class DataKeys(Enum):

    year = "Released_Year"
    rating = "IMDB_Rating"
    genre = "Genre"


def load_data(file_path: str) -> list:
    """Loads movie data from `file_path` and validates it

    Args:
        file_path (str): the path to the csv file with movie data

    Returns:
        A list containing validated data
    """
    movies = []

    try:
        with open(file_path, mode="r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                if row[DataKeys.year.value].isnumeric():
                    row[DataKeys.year.value] = int(row[DataKeys.year.value])
                else:
                    validation_info.append(
                        f"Released_Year for {row['Series_Title']} is invalid: {row[DataKeys.year.value]}\n"
                    )
                    row[DataKeys.year.value] = -1

                if row[DataKeys.rating.value].isnumeric:
                    row[DataKeys.rating.value] = float(row[DataKeys.rating.value])
                else:
                    validation_info.append(
                        f"IMDB_Rating for {row['Series_Title']} is invalid: {row[DataKeys.rating.value]}\n"
                    )
                    row[DataKeys.rating.value] = -1.0

                movies.append(row)
    except FileNotFoundError:
        print(f"Error: File {file_path} not found.")
        return []
    except ValueError:
        print("Error: Invalid data in CSV [Released_Year, IMDB_Rating]")
        return []
    except Exception as e:
        print(e)
    return movies


def filter_high_rated_movies(movies: list, min_rating=8.5):
    """Filters movies given a `min_rating`

    Args:
        min_rating (float)

    Returns:
        A list of movies with a minimum rating set by `min_rating`
    """
    return [movie for movie in movies if movie[DataKeys.rating.value] >= min_rating]


def average_rating_by_genre(movies: list) -> list:
    """Returns data with average rating for each genre included in the dataset `movies`

    Args:
        movies (list): movie dataset containing genre information

    Returns:
        A dictionary with information on average ratings for each movie genre in the dataset
    """
    genre_ratings = {}
    for movie in movies:
        genre = movie[DataKeys.genre.value]

        if genre not in genre_ratings:
            genre_ratings[genre] = []
        genre_ratings[genre].append(movie[DataKeys.rating.value])

    averages = {
        genre: sum(ratings) / len(ratings) for genre, ratings in genre_ratings.items()
    }
    return averages


def filter_by_year(
    movies_df: pd.DataFrame, min_year: int, max_year: int
) -> pd.DataFrame:
    """Filters movies inside a DataFrame by a year range

    Args:
        movies_df (DataFrame): movie data containing `year` key
        min_year (int): minimum year for range
        max_year (int): maximum year for range

    Returns:
        DataFrame containing the filtered entries
    """
    return movies_df[
        (movies_df[DataKeys.year.value] >= min_year)
        & (movies_df[DataKeys.year.value] <= max_year)
    ]


def analyze_with_pandas(file_path):
    try:
        df = pd.read_csv(file_path)
        df[DataKeys.year.value] = pd.to_numeric(
            df[DataKeys.year.value], errors="coerce"
        )
        df[DataKeys.rating.value] = pd.to_numeric(
            df[DataKeys.rating.value], errors="coerce"
        )

        high_rated_df = df[df[DataKeys.rating.value] >= 8.5]
        averages = (
            df.groupby(DataKeys.genre.value)[DataKeys.rating.value].mean().to_dict()
        )
        nineties_movies = filter_by_year(df, 1990, 1999)

        return high_rated_df, averages, nineties_movies
    except pd.errors.ParserError:
        print("Error: Invalid csv format.")
        return None, None, None


def plot_averages(averages):
    genres = list(averages.keys())
    ratings = list(averages.values())

    plt.bar(genres, ratings)
    plt.xlabel('Genre')
    plt.ylabel('Average Rating')
    plt.title('Average Movie Ratings by Genre')
    plt.savefig('ratings_plot.png')
    plt.show()


if __name__=='__main__':
    if len(sys.argv) < 2:
        print('Usage: python analyzer.py <file_path>')
        sys.exit(1)

    file_path = sys.argv[1]
    data = load_data(file_path)
    if not data:
        sys.exit(1)
    
    high_rated = filter_high_rated_movies(data, min_rating=7.5)
    averages = average_rating_by_genre(data)

    print(f"High rated movies: {high_rated}")
    print(f"Averages: {averages}")
    
    _, pd_averages, _ = analyze_with_pandas(file_path)
    plot_averages(pd_averages)
