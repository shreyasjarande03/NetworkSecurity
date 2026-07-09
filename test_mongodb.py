
from pymongo.mongo_client import MongoClient

uri = "mongodb+srv://jarandesheryas0991_db_user:Shreyas@0307@cluster0.gcsxh6t.mongodb.net/"

# Create a new client and connect to the server
client = MongoClient(uri)

# Send a ping to confirm a successful connection
try:
    client.admin.command('ping')
    print("Pinged your deployment. You successfully connected to MongoDB!")
except Exception as e:
    print(e)

