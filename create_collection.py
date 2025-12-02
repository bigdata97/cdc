# mongo_create_collection.py

from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, PyMongoError
from datetime import datetime

def get_mongo_client(uri: str) -> MongoClient:
    """
    Create and return a MongoDB client.
    """
    try:
        client = MongoClient(uri)
        client.admin.command("ping")  # Verify connection
        print("✅ Connected to MongoDB successfully.")
        return client
    except ConnectionFailure as e:
        print("❌ MongoDB connection failed:", e)
        raise

def create_collection(client: MongoClient, db_name: str, collection_name: str):
    """
    Creates a database and collection.
    In MongoDB, collections are created automatically when the first document is inserted.
    """
    try:
        db = client[db_name]
        collection = db[collection_name]

        # Create collection by inserting a dummy doc and deleting it
        temp_doc = {"created_at": datetime.utcnow()}
        insert_result = collection.insert_one(temp_doc)

        # Remove the temporary document
        collection.delete_one({"_id": insert_result.inserted_id})

        print(f"✅ Collection '{collection_name}' created in database '{db_name}'.")
        return collection

    except PyMongoError as e:
        print("❌ Error creating collection:", e)
        raise

def main():
    # TODO: Replace this
    MONGO_URI = "<YOUR_CONNECTION_STRING>"

    DATABASE = "my_database_name"
    COLLECTION = "my_collection_name"

    # Step 1: Connect
    client = get_mongo_client(MONGO_URI)

    # Step 2: Create DB + Collection
    collection = create_collection(client, DATABASE, COLLECTION)

    # Step 3: Insert sample document (optional)
    sample_doc = {
        "name": "Test Document",
        "created_at": datetime.utcnow()
    }
    collection.insert_one(sample_doc)

    print("✅ Sample document inserted successfully.")

    # Close connection
    client.close()
    print("🔚 MongoDB connection closed.")

if __name__ == "__main__":
    main()






import json
from pymongo import MongoClient
from bson import ObjectId

client = MongoClient("<YOUR_MONGO_URI>")
db = client["IDCardDB"]  # choose your project DB
collection = db["schema_registry"]

with open("Members_refined_1.json") as f:
    data = json.load(f)

# Add metadata for schema versioning
data["_id"] = ObjectId()
data["schemaName"] = "Members"
data["version"] = "1.0"
data["createdDate"] = datetime.utcnow()

collection.insert_one(data)

print("Members schema inserted into schema_registry!")
