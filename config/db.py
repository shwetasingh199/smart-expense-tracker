from pymongo import MongoClient
from config.settings import MONGO_URI

client = MongoClient(MONGO_URI)

db = client["expense_tracker"]

users = db["users"]
transactions = db["transactions"]
budgets = db["budgets"]