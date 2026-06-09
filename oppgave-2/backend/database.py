from motor.motor_asyncio import AsyncIOMotorClient
from typing import Optional
from pymongo import UpdateOne, ReturnDocument
import os
from bson import ObjectId

class Database:
    def __init__(self, uri: str = "mongodb://localhost:27017", db_name: str = "blindeforbundet"):
        self.client = AsyncIOMotorClient(uri)
        self.db = self.client[db_name]
        self.events_collection = self.db["events"]
        self.registrations_collection = self.db["registrations"]

    async def get_event_by_id(self, id: str):
        return await self.events_collection.find_one(
            {"id": id},
            {"_id": 0}
        )

    async def get_all_events(self):
        events = self.events_collection.find({}, {"_id": 0}).sort("start_date", 1)
        events = await events.to_list(length=1000) 
        return events
    
    async def update_event_registered(self, id: str):
        result = await self.events_collection.update_one(
            {"id": id},
            {"$inc": {"registered": 1}}
        )
        return result.modified_count
    
    async def insert_event(self, event_data: dict):
        event_data["id"] = str(event_data["id"])
        result = await self.events_collection.insert_one(event_data)
        return result.inserted_id
    
    async def insert_registration(self, data: dict):
        data["id"] = str(data["id"])
        result = await self.registrations_collection.insert_one(data)
        return result.inserted_id