import pymongo
from faker import Faker
import random
from datetime import datetime


client = pymongo.MongoClient("mongodb://localhost:27017/")
db = client["DUMMY"]
collection = db["topic"]


fake = Faker()
sports = ["cricket", "football","volleyball"]
teams = {
    "cricket": ["india", "australia", "south_africa"],
    "football": ["barcelona", "liverpool", "madrid"],
    "volleyball": ["usa", "brazil", "japan"]
}
events = {
    "cricket": ["six", "wicket", "runout"],
    "football": ["goal", "foul", "redcard"],
    "volleyball":["serve", "block", "spike"]
}


for i in range(150):
    sport = random.choice(sports)
    team = random.choice(teams[sport])
    event = random.choice(events[sport])
    player = fake.name()
    timestamp = datetime.now().isoformat()

    doc = {
        "sport": sport,
        "team": team,
        "event": event,
        "player": player,
        "timestamp": timestamp
    }

    collection.insert_one(doc)

