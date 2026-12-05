# Event Management System

A Streamlit-based Event Management System built as an Object-Oriented Programming (OOP) course project at Superior University, Lahore.

The app helps event organizers manage everything in one place — venues, events, guests, bookings and budget — with data stored in JSON files (no database required).

## Features

- **Dashboard** — totals and upcoming events at a glance
- **Venues** — add venues with location, capacity, price per day and booked dates
- **Events** — create events (Wedding, Conference, Other) linked to a venue
- **Guests** — add guests with contact details and RSVP status
- **Bookings** — book a venue for an event with date and status tracking
- **Budget** — set the total budget and track venue costs against it

## Tech Stack

- Python 3
- Streamlit
- JSON file storage

## How It Works (OOP + File Handling)

- `models.py` holds the classes: `Venue`, `Guest`, `Event`, `WeddingEvent`, `ConferenceEvent`, `Booking` and `Budget`
- `storage.py` loads and saves all records in JSON files (`venues.json`, `events.json`, `guests.json`, `bookings.json`, `budget.json`)
- `app.py` is the Streamlit frontend that ties it all together

## Project Structure

| File | Description |
| --- | --- |
| `app.py` | Streamlit frontend — the main user interface |
| `models.py` | Data models — Venue, Guest, Event, WeddingEvent, ConferenceEvent, Booking, Budget |
| `storage.py` | JSON load/save helpers and model-to-dict converters |
| `venues.json` | Venue records |
| `events.json` | Event records |
| `guests.json` | Guest records |
| `bookings.json` | Booking records |
| `budget.json` | Budget record |
| `logo.png` | Project logo |
| `requirements.txt` | Python dependencies |

## How to Run

```bash
python -m venv .venv
.venv\Scripts\activate        # on Windows
# source .venv/bin/activate   # on Mac / Linux
pip install -r requirements.txt
streamlit run app.py
```

Then open the link Streamlit shows (usually http://localhost:8501).

## Team — Group 2

| Name | Roll No. | Contribution |
| --- | --- | --- |
| Muhammad Usman | SU92-BSAIM-F25-025 | Project setup & repository, backend (`models.py`, `storage.py`), logo, requirements |
| Malik Muhammad Ahmad | 395 | Frontend (`app.py` — Streamlit UI) |
| Mustaeen Ul Rehman | 349 | Data files (`venues.json`, `events.json`, `guests.json`, `bookings.json`, `budget.json`) |

## Course

Object-Oriented Programming (OOP) — Superior University, Lahore — Group 2
