import streamlit as st
from models import Venue, Guest, Event, WeddingEvent, ConferenceEvent, Booking, Budget
from storage import save_data, load_data, venue_to_dict, dict_to_venue, guest_to_dict, dict_to_guest
from storage import event_to_dict, dict_to_event, booking_to_dict, dict_to_booking

venues = [dict_to_venue(d) for d in load_data("venues.json")]
guests = [dict_to_guest(d) for d in load_data("guests.json")]
events = [dict_to_event(d, venues) for d in load_data("events.json")]
bookings = [dict_to_booking(d, events, venues) for d in load_data("bookings.json")]

st.markdown(
    "<style>div[data-testid='stImage'] { display: flex; justify-content: center; }</style>",
    unsafe_allow_html=True,
)
st.image("logo.png", width=200)
st.title("Event Management System")

page = st.sidebar.selectbox("Menu", ["Dashboard", "Venues", "Events", "Guests", "Bookings", "Budget"])

if page == "Dashboard":
    st.header("Dashboard")
    st.write("Venues:", len(venues))
    st.write("Events:", len(events))
    st.write("Guests:", len(guests))
    st.write("Bookings:", len(bookings))
    for event in events:
        st.write(event.summary(), "- Cost:", event.calculate_cost())

elif page == "Venues":
    st.header("Add Venue")
    name = st.text_input("Venue name")
    location = st.text_input("Location")
    capacity = st.number_input("Capacity", min_value=1, value=100)
    price = st.number_input("Price per day", min_value=0, value=50000)
    if st.button("Add Venue"):
        venues.append(Venue(name, location, capacity, price))
        save_data("venues.json", [venue_to_dict(v) for v in venues])
        st.success("Venue added")
    st.header("All Venues")
    for venue in venues:
        st.write(venue.name, "-", venue.location, "- Capacity:", venue.capacity, "- Price:", venue.price_per_day)

elif page == "Events":
    st.header("Create Event")
    if not venues:
        st.warning("Pehle Venues page se venue add karo")
    else:
        title = st.text_input("Event title")
        date = st.date_input("Date")
        venue_name = st.selectbox("Venue", [v.name for v in venues])
        event_type = st.selectbox("Type", ["Wedding", "Conference", "Other"])
        extra = st.number_input("Extra cost", min_value=0, value=0)
        if st.button("Create Event"):
            venue = None
            for v in venues:
                if v.name == venue_name:
                    venue = v
            if event_type == "Wedding":
                events.append(WeddingEvent(title, str(date), venue, extra))
            elif event_type == "Conference":
                events.append(ConferenceEvent(title, str(date), venue, extra))
            else:
                events.append(Event(title, str(date), venue))
            save_data("events.json", [event_to_dict(e) for e in events])
            st.success("Event created")
    st.header("All Events")
    for event in events:
        st.write(event.summary(), "- Cost:", event.calculate_cost())

elif page == "Guests":
    st.header("Add Guest")
    gname = st.text_input("Guest name")
    gphone = st.text_input("Phone")
    gemail = st.text_input("Email")
    if st.button("Add Guest"):
        guests.append(Guest(gname, gphone, gemail))
        save_data("guests.json", [guest_to_dict(g) for g in guests])
        st.success("Guest added")
    st.header("All Guests")
    for guest in guests:
        st.write(guest.introduce(), "- RSVP:", guest.rsvp)

elif page == "Bookings":
    st.header("Book Venue")
    if not events:
        st.warning("Pehle Events page se event banao")
    else:
        event_title = st.selectbox("Event", [e.title for e in events])
        book_date = st.date_input("Booking date")
        if st.button("Confirm Booking"):
            event = None
            for e in events:
                if e.title == event_title:
                    event = e
            booking = Booking(event, event.venue, str(book_date))
            if booking.confirm():
                st.success("Booking confirmed")
            else:
                st.error("Date already booked")
            bookings.append(booking)
            save_data("bookings.json", [booking_to_dict(b) for b in bookings])
            save_data("venues.json", [venue_to_dict(v) for v in venues])
    st.header("All Bookings")
    for booking in bookings:
        st.write(booking.event.title, "-", booking.date, "-", booking.status)

elif page == "Budget":
    st.header("Budget")
    budget_data = load_data("budget.json")
    if isinstance(budget_data, dict):
        total = budget_data["total"]
    else:
        total = 300000
    total = st.number_input("Total budget", min_value=0, value=total)
    if st.button("Save Budget"):
        save_data("budget.json", {"total": total})
        st.success("Budget saved")
    budget = Budget(total)
    for event in events:
        budget.add_expense(event.calculate_cost())
    st.write("Total budget:", budget.total)
    st.write("Spent:", budget.spent())
    st.write("Remaining:", budget.remaining())
