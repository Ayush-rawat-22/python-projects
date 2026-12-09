class Movie:
    m = {}

    def __init__(self, name, movie_id, total_seats):
        self.name = name
        self.id = movie_id
        self.total_seats = total_seats
        self.booked_seats = 0

    def registration(self):
        Movie.m[self.id] = self

    @staticmethod
    def find(movie_id):
        return Movie.m.get(movie_id)

    def booking(self, seats):
        if seats <= 0:
            return "Invalid number of seats"

        if seats > self.total_seats:
            return "Not enough seats available"

        self.total_seats -= seats
        self.booked_seats += seats
        return f"{seats} booked successfully. {self.total_seats} seats left."

    def cancellation(self, seats):
        if seats <= 0:
            return "Invalid number of seats"

        if seats > self.booked_seats:
            return "Cannot cancel more seats than booked"

        self.total_seats += seats
        self.booked_seats -= seats
        return "Cancellation successful"
a=Movie("avenger","m101",50)
b=Movie("the batmen","m102",75)
c=Movie("blue film","m169",69)
s=[a,b,c]

for item in s:
     item.registration
print(Movie.find("m102"))
print(a.booking(5))
print(a.cancellation(2))
print(c.booking(41))
