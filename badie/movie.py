class Movie:

    movies = {}

    def __init__(self, name, movie_id, seats):
        self.name = name
        self.movie_id = movie_id
        self.seats = seats

    def register(self):
        Movie.movies[self.movie_id] = self
    def find(movie_id):
        return Movie.movies.get(movie_id)
    def book_ticket(self, total_seats):

     if total_seats <= 0:
        raise Exception("Invalid number of tickets")

     if total_seats > self.seats:
        raise Exception("Not enough seats available")

     self.seats -= total_seats

     if self.seats == 0:
        return "House Full. Try another show."

     return f"{total_seats} tickets booked successfully. Remaining seats: {self.seats}"
a=Movie("avenger","a101",75)
b=Movie("the batman 2","b102",57)
c=Movie("vironica","v103",69)

s = [a, b, c]

for obj in s:
    obj.register()


movie = Movie.find("b102")

print(movie.book_ticket(5))

movie = Movie.find("a101")

print(movie.book_ticket(10))

print(movie.seats)