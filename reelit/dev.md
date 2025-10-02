# Reelit

## Overview

This document serves as a storage for notes on the development of the app.

- [Reelit](#reelit)
  - [Overview](#overview)
  - [Validation Issue](#validation-issue)
    - [Description](#description)
    - [Investigation](#investigation)
    - [Solutions](#solutions)
  - [Validation Information Variable](#validation-information-variable)
    - [Description](#description-1)
    - [Investigation](#investigation-1)
    - [Solution](#solution)

## Validation Issue

### Description

The app currently goes through each line of the dataset and tries to validate the `Released_Year` as an integer and `IMDB_Rating` as a floating number:

```python
for row in reader:
    print(f"Released year: {row['Released_Year']}")
    print(f"IMDB Rating: {row['IMDB_Rating']}")
    released_year = int(row['Released_Year'])
    rating = float(row['IMDB_Rating'])
    movies.append((released_year, rating))
```

In the above snippet, I am printing the values before validating them as there was a `ValueError` being caught. This means one of the values in the dataset for either `Released_Year` or `IMDB_Rating` failed to validate (ie, year is not int or rating is not float).

### Investigation

After printing the values during validation as shown above, I see that there is a value of `'PG'` (string) for `Released_Year` in one of the rows of the dataset.

### Solutions

- Add a better validation algorithm that stores the invalid values with a default value (eg: -1 and -1.0).

## Validation Information Variable

### Description

In an attempt to print the validation errors after the movie data, I created a string global variable, `validation_info = ""`. I attempted to append texts with validation error descriptions to it inside the function to read the data: `validation_info += f"Released_Year for {row['Series_Title']} is invalid: {row['Released_Year']}\n"`. This resulted in an empty string, or an error stating that `validation_info` could not be accessed as there is no declaration of it inside the function (or something similar to this).

### Investigation

For unknown reasons, `validation_info` as a string did not work when I tried to add strings to the global string variable.

### Solution

Instead of having `validation_info` as a string, I changed its type to be `list` and appended the strings as elements to this. This allowed expected behaviour: printing validation issues after data is printed.
