from pymongo import MongoClient
import connection

client = MongoClient(connection.mongodb_uri)
db = client[customerdata]