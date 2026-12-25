
import csv

file_path = "sample_data/customers.csv"

with open(file_path, "r") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)

