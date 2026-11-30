import csv

with open("CSVPractice/CSV.txt", 'w') as file:
    writer = csv.writer(file)
    
    writer.writerow(['id','name','age','city'])
    writer.writerow(['1','Rishi','20','Indore'])
    writer.writerow(['2','Uday','20','Indore'])
    writer.writerow(['3','Ramesh','20','Indore'])