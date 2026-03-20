import os
import certifi
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")

def get_db():
    # If using localhost, disable TLS. For SRV clusters, you might need tls=True or tlsCAFile
    if "localhost" in MONGO_URI or "127.0.0.1" in MONGO_URI:
        client = MongoClient(MONGO_URI)
    else:
        client = MongoClient(MONGO_URI, tlsCAFile=certifi.where())
    return client.ai_portfolio_db
