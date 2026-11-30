import csv

with open("CSVPractice/CSV.txt",'r') as file:
    reader = csv.DictReader(file)
    
    for row in reader:
        print(row["name"],row["age"])