from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

client = MongoClient(
    os.getenv("MONGO_URI"),
    serverSelectionTimeoutMS=5000
)

try:
    client.admin.command("ping")
    print("MongoDB connected successfuly")

except Exception as e:
    print("MongoDB connection failed.")
    print("Error type:", type(e).__name__)
    print("Error code:", getattr(e, "code", None))

finally:
    client.close()
