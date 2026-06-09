import requests
from datetime import datetime

BASE = "http://127.0.0.1:8000"

DATA = {
    "title": "Møte for alle sysnblinde",
    "img_url": None,
    "img_info": None,
    "start_date": "2026-04-04T17:00",
    "end_date": "2026-04-04T21:00",
    "deadline": "2026-03-30T18:00",
    "place": "Oslo",
    "address": "nåkka kult vegen 30",
    "organizer": "Oslo Fylkeshus",
    "spots": None,
    "age_limit_min": None,
    "age_limit_max": None,
    "info_text": "This is about bla bla bla",
    "contact_tlf": "123 45 678",
}

def test():
    print("\n---- ADD EVENT ----")
    add = requests.post(f"{BASE}/v1/add/event", json=DATA)
    print("Add:", add.status_code, add.text)

if __name__ == "__main__":
    test()