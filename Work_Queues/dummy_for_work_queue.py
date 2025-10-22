import pymongo
from faker import Faker


client = pymongo.MongoClient("mongodb://localhost:27017")
db = client['DUMMY']
collection = db['dummy_for_work_queue']


fake = Faker()

for i in range(500):  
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
