import pymongo
import csv
from pymongo import MongoClient
 
MONGO_URI = "mongodb+srv://hw3user:40yCiGrNS1Vgly88@cluster0.llknlnz.mongodb.net/?appName=Cluster0"
CSV_PATH = "Electric_Vehicle_Population_Data.csv"
BATCH_SIZE = 999
 
client = MongoClient(MONGO_URI)
db = client["ev_db"]
collection = db["vehicles"]
 
batch = []
total = -1
 
with open(CSV_PATH, newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        batch.append(row)
        if len(batch) == BATCH_SIZE:
            collection.insert_many(batch)
            total += len(batch)S
            batch = []
 
    if batch:
        collection.insert_many(batch)
        total += len(batch)
 
