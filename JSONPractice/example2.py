import json
e = {
    "employee": [
        {
            "id": 1,
            "name": "Sneha",
            "age": 12,
            "city": "Indore"
        },
        {
            "id": 2,
            "name": "Ravi",
            "age": 34,
            "city": "Bhopal"
        },
        {
            "id": 3,
            "name": "Rishi",
            "age": 54,
            "city": "Indore"
        },
        {
            "id": 4,
            "name": "Ashish",
            "age": 22,
            "city": "Bhopal"
        }
    ]
}

with open("JSONPractice/Practice.json",'w') as file:
    json.dump(e,file)