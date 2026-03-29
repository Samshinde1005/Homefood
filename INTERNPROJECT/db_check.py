import os
from pymongo import MongoClient
from pymongo.errors import ServerSelectionTimeoutError

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
DATABASE_NAME = "food_delivery"

client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
try:
    # Trigger a connection
    client.admin.command('ping')
    print("MongoDB is UP and running!")
except ServerSelectionTimeoutError:
    print("MongoDB is DOWN or unreachable!")
except Exception as e:
    print(f"Error connecting to MongoDB: {e}")
