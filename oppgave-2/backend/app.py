from fastapi import FastAPI, HTTPException, Query, Depends, Path, Body, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
from fastapi.encoders import jsonable_encoder
from starlette.status import HTTP_303_SEE_OTHER
from typing import Optional

from database import Database
from models.models import Event, Registration


app = FastAPI()
db = Database()


template = Jinja2Templates(directory="../frontend/templates")

app.mount(
    "/static",
    StaticFiles(directory="../frontend/static"),
    name="static",
)


@app.get("/")
async def on_load(request: Request):
    return RedirectResponse(url="/events", status_code=HTTP_303_SEE_OTHER)


@app.get("/events")
async def on_load(request: Request):
    events = await db.get_all_events()
    return template.TemplateResponse(
        "upcoming_events.html", 
        {
            "request": request,
            "title": "Kommende arrangementer - Blindeforbundet",
            "events": events,
        }
    )


@app.get("/events/{id}")
async def get_event(request: Request, id: str):
    event = await db.get_event_by_id(id)
    if not event:
        raise HTTPException(status_code=404, detail="Event not found!")
    
    return template.TemplateResponse(
        "event.html", 
        {
            "request": request,
            "title": event["title"],
            "event": event,
        }
    )


@app.post("/events/{event_id}/register")
async def register_for_event(
    request: Request, 
    event_id: str,
    name: str = Form(...),
    email: str = Form(...),
    age: int = Form(...),
    additional_info: Optional[str] = Form(None),
):
    event = await db.get_event_by_id(event_id)
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")
    
    if event["spots"]:
        if event["spots"] == event["registered"]:
            raise HTTPException(status_code=400, detail="Event is full")
        
    # add validation for age

    # add validation for deadline


    added_to_registered = await db.update_event_registered(event_id)
    if added_to_registered == 0:
        raise HTTPException(status_code=500, detail="Registration failed")

    registration = Registration(
        event_id=event_id,
        name=name,
        email=email,
        age=age,
        additional_info=additional_info if additional_info != "" else None
    )

    registration_data = registration.model_dump()
    result = await db.insert_registration(registration_data)
    if not result:
        raise HTTPException(status_code=500, detail="Registration failed")
    
    referer = request.headers.get("referer", "/")
    return RedirectResponse(url=referer, status_code=HTTP_303_SEE_OTHER)


@app.post("/v1/add/event")
async def add_event(event: Event):
    event_data = event.model_dump()
    result = await db.insert_event(event_data)
    return {
        "message": "Event added successfully",
        "inserted_id": str(result),
    }