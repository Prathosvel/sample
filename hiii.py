import random

# Movie Details
movie_name = "Good Bad Ugly"

shows = {
    1: {"time": "10:00 AM", "price": 150},
    2: {"time": "2:00 PM", "price": 180},
    3: {"time": "6:00 PM", "price": 200},
    4: {"time": "9:30 PM", "price": 220}
}

print("=" * 45)
print("      MOVIE TICKET BOOKING SYSTEM")
print("=" * 45)
print(f"\nMovie: {movie_name}\n")

print("Available Shows:")
for key, show in shows.items():
    print(f"{key}. {show['time']} - ₹{show['price']} per ticket")

# Select show
choice = int(input("\nSelect Show (1-4): "))

if choice not in shows:
    print("Invalid show selection!")
    exit()

# Customer details
name = input("Enter Your Name: ")
phone = input("Enter Mobile Number: ")
tickets = int(input("Number of Tickets: "))

# Calculate total
price = shows[choice]["price"]
total = tickets * price

# Generate Booking ID
booking_id = "GBU" + str(random.randint(10000, 99999))

# Print Ticket
print("\n" + "=" * 45)
print("          BOOKING CONFIRMATION")
print("=" * 45)
print(f"Booking ID   : {booking_id}")
print(f"Customer     : {name}")
print(f"Phone        : {phone}")
print(f"Movie        : {movie_name}")
print(f"Show Time    : {shows[choice]['time']}")
print(f"Tickets      : {tickets}")
print(f"Price/Ticket : ₹{price}")
print(f"Total Amount : ₹{total}")
print("Seat Type    : Regular")
print("Status       : Confirmed")
print("=" * 45)
print("Enjoy your movie!")
