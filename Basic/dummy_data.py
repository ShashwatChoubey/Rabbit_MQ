import pymongo
from faker import Faker


client = pymongo.MongoClient("mongodb://localhost:27017")
db = client['DUMMY']
collection = db['dummydata']


fake = Faker()

for _ in range(100000):  
    document = {
        "name": fake.name(),
        "address": fake.address(),
        "phonenumber": fake.phone_number(),  
        "email": fake.company_email(),
        "nested": {
            "part1": fake.text(),
            "part2": fake.text()
        },
        "department": {
            "dept": fake.job(),  
            "dept_city": fake.city()
        }
    }
    collection.insert_one(document)
