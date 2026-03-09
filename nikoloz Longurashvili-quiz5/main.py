class Ticket:
    def __init__(self,film_name,ticket_price,ticket_amount, film_language = "Geo"):
        self.film_name = film_name
        self.ticket_price = ticket_price
        self.ticket_amount = ticket_amount
        self.film_language = film_language
    def __str__(self):
        return f"{self.film_name}, {self.ticket_amount}, {self.ticket_price}"
    def __gt__(self, other):
        return self.ticket_amount > other.ticket_amount
class User:
    def __init__(self,customer_name,customer_balance):
        self.customer_name = customer_name
        self.customer_balance = customer_balance
    def __str__(self):
        return f"{self.customer_name} {self.customer_balance}"

    def __iadd__(self, other):
        self.customer_balance += other
        return self

movie1 = Ticket("rush hour", "20$", 15)
movie2 = Ticket("meore filmi", "50%", 20)
momxmarebeli1 = User("Nigolozi",500)
momxmarebeli1 += 500
print(momxmarebeli1)
print(movie1)
