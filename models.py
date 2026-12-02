class Venue:
    def __init__(self, name, location, capacity, price_per_day):
        self.name = name
        self.location = location
        self.capacity = capacity
        self.price_per_day = price_per_day
        self.booked_dates = []

    def is_available(self, date):
        return date not in self.booked_dates

    def book(self, date):
        if not self.is_available(date):
            return False
        self.booked_dates.append(date)
        return True


class Person:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone

    def introduce(self):
        return f"{self.name} - {self.phone}"


class Organizer(Person):
    def __init__(self, name, phone, company):
        super().__init__(name, phone)
        self.company = company

    def introduce(self):
        return f"Organizer: {self.name}, {self.company}"


class Guest(Person):
    def __init__(self, name, phone, email):
        super().__init__(name, phone)
        self.email = email
        self.rsvp = "Pending"

    def confirm(self):
        self.rsvp = "Confirmed"


class Event:
    def __init__(self, title, date, venue):
        self.title = title
        self.date = date
        self.venue = venue
        self.guests = []

    def add_guest(self, guest):
        self.guests.append(guest)

    def calculate_cost(self):
        return self.venue.price_per_day

    def summary(self):
        return f"{self.title} on {self.date} at {self.venue.name}"


class WeddingEvent(Event):
    def __init__(self, title, date, venue, decoration_cost):
        super().__init__(title, date, venue)
        self.decoration_cost = decoration_cost

    def calculate_cost(self):
        return self.venue.price_per_day + self.decoration_cost


class ConferenceEvent(Event):
    def __init__(self, title, date, venue, speaker_fee):
        super().__init__(title, date, venue)
        self.speaker_fee = speaker_fee

    def calculate_cost(self):
        return self.venue.price_per_day + self.speaker_fee


class Booking:
    def __init__(self, event, venue, date):
        self.event = event
        self.venue = venue
        self.date = date
        self.status = "Pending"

    def confirm(self):
        if not self.venue.book(self.date):
            return False
        self.status = "Confirmed"
        return True


class Budget:
    def __init__(self, total):
        self.total = total
        self.__spent = 0

    def add_expense(self, amount):
        self.__spent += amount

    def remaining(self):
        return self.total - self.__spent

    def spent(self):
        return self.__spent
