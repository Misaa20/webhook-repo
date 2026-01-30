import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()


class MongoDB:
    def __init__(self):
        self.client = None
        self.db = None
    
    def init_app(self, app):
        MONGO_URI = os.getenv("MONGO_URI") or "mongodb+srv://eratrivedi2002_db_user:Era2003@webhook.ow5xktj.mongodb.net/?appName=webhook"
        DB_NAME = os.getenv("DB_NAME") or "github_webhooks"
        
        self.client = MongoClient(MONGO_URI)
        self.db = self.client[DB_NAME]
    
    @property
    def events(self):
        return self.db["events"]


mongo = MongoDB()
