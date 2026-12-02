import json

from models import Booking, ConferenceEvent, Event, Guest, Venue, WeddingEvent


def save_data(filename, data):
    with open(filename, "w") as file:
        json.dump(data, file, indent=4)


def load_data(filename):
    try:
        with open(filename, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def venue_to_dict(venue):
    return {
        "name": venue.name,
        "location": venue.location,
        "capacity": venue.capacity,
        "price_per_day": venue.price_per_day,
        "booked_dates": venue.booked_dates,
    }


def dict_to_venue(data):
    venue = Venue(data["name"], data["location"], data["capacity"], data["price_per_day"])
    venue.booked_dates = data["booked_dates"]
    return venue


def guest_to_dict(guest):
    return {
        "name": guest.name,
        "phone": guest.phone,
        "email": guest.email,
        "rsvp": guest.rsvp,
    }


def dict_to_guest(data):
    guest = Guest(data["name"], data["phone"], data["email"])
    guest.rsvp = data["rsvp"]
    return guest


def event_to_dict(event):
    data = {
        "title": event.title,
        "date": event.date,
        "venue": event.venue.name,
        "guests": [guest.name for guest in event.guests],
    }

    if isinstance(event, WeddingEvent):
        data.update(type="wedding", decoration_cost=event.decoration_cost)
    elif isinstance(event, ConferenceEvent):
        data.update(type="conference", speaker_fee=event.speaker_fee)
    else:
        data["type"] = "event"

    return data


def dict_to_event(data, venues):
    venue = None
    for item in venues:
        if item.name == data["venue"]:
            venue = item

    if data["type"] == "wedding":
        return WeddingEvent(data["title"], data["date"], venue, data["decoration_cost"])
    if data["type"] == "conference":
        return ConferenceEvent(data["title"], data["date"], venue, data["speaker_fee"])
    return Event(data["title"], data["date"], venue)


def booking_to_dict(booking):
    return {
        "event": booking.event.title,
        "venue": booking.venue.name,
        "date": booking.date,
        "status": booking.status,
    }


def dict_to_booking(data, events, venues):
    event = None
    for item in events:
        if item.title == data["event"]:
            event = item

    venue = None
    for item in venues:
        if item.name == data["venue"]:
            venue = item

    booking = Booking(event, venue, data["date"])
    booking.status = data["status"]
    return booking
