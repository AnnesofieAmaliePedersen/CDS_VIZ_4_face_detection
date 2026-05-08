# imports
import os

# extract year from filename
def extract_year(filename):
    parts = filename.split("-")
    year = int(parts[1])
    return year

# convert year to decade
def year_to_decade(year):
    return (year // 10) * 10

# load data
def load_data(input_folder):
    data = []

    for filename in os.listdir(input_folder):
        if not filename.endswith(".jpg"):
            continue

        path = os.path.join(input_folder, filename)

        year = extract_year(filename)
        decade = year_to_decade(year)

        data.append({
            "path": path,
            "year": year,
            "decade": decade})

    return data