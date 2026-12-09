
class tourist:
    def __init__(self, name, passport):
        self.name = name
        self.passport = passport
        self.booking = {}

    def adddestination(self, destination):
        self.booking[destination] = True


class touristagency:
    def __init__(self):
        self.tourists = {}
        self.location = []

    def register(self, tourist):
        self.tourists[tourist.passport] = tourist

    def find(self, passport):
        return self.tourists.get(passport)

    def destinations(self, visit):
        self.location.append(visit)

    def check(self, passport):
        st = self.find(passport)

        if st is None:
            print("Tourist not found")
            return

        print(f"Booking status for {st.name}:")

        for place in self.location:
            if place in st.booking:
                print(f"{place}: booked")
            else:
                print(f"{place}: not booked")


# Creating tourists
t1 = tourist("Ayush", "P123")
t2 = tourist("Harsh", "P456")

# Creating agency
agency = touristagency()

# Register tourists
agency.register(t1)
agency.register(t2)

# Adding available destinations
agency.destinations("Goa")
agency.destinations("Manali")
agency.destinations("Jaipur")

# Tourist bookings
t1.adddestination("Goa")
t1.adddestination("Manali")

t2.adddestination("Jaipur")

# Checking bookings
agency.check("P123")
agency.check("P456")
agency.check("P999")
