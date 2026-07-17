import random

# Available flights
flights = {
    1: {"route": "New York -> London", "price": 650},
    2: {"route": "London -> Paris", "price": 120},
    3: {"route": "Delhi -> Dubai", "price": 300},
    4: {"route": "Tokyo -> Singapore", "price": 450}
}

print("===== Flight Booking System =====")
print("\nAvailable Flights:")

for key, flight in flights.items():
    print(f"{key}. {flight['route']} - ${flight['price']}")

choice = int(input("\nSelect a flight (1-4): "))

if choice not in flights:
    print("Invalid selection!")
    exit()

name = input("Enter passenger name: ")
age = int(input("Enter age: "))
seats = int(input("Number of seats: "))

total_price = flights[choice]["price"] * seats
booking_id = "FL" + str(random.randint(10000, 99999))

print("\n===== Booking Confirmation =====")
print(f"Booking ID : {booking_id}")
print(f"Passenger  : {name}")
print(f"Age        : {age}")
print(f"Flight     : {flights[choice]['route']}")
print(f"Seats      : {seats}")
print(f"Total Cost : ${total_price}")
print("Status     : Confirmed")
print("Thank you for booking with us!")