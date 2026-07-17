import random

# Train database
trains = {
    1: {
        "name": "Rajdhani Express",
        "from": "Delhi",
        "to": "Mumbai",
        "fare": 1500
    },
    2: {
        "name": "Shatabdi Express",
        "from": "Chennai",
        "to": "Bangalore",
        "fare": 800
    },
    3: {
        "name": "Duronto Express",
        "from": "Kolkata",
        "to": "Delhi",
        "fare": 1800
    }
}

print("========== TRAIN TICKET BOOKING ==========\n")

print("Available Trains:")
for key, train in trains.items():
    print(f"{key}. {train['name']}")
    print(f"   Route : {train['from']} -> {train['to']}")
    print(f"   Fare  : ₹{train['fare']}\n")

choice = int(input("Select Train (1-3): "))

if choice not in trains:
    print("Invalid train selection!")
    exit()

name = input("Passenger Name: ")
age = int(input("Passenger Age: "))
gender = input("Gender (M/F): ")
seats = int(input("Number of Tickets: "))

fare = trains[choice]["fare"] * seats
pnr = random.randint(1000000000, 9999999999)

print("\n========== BOOKING CONFIRMATION ==========")
print(f"PNR Number      : {pnr}")
print(f"Passenger Name  : {name}")
print(f"Age             : {age}")
print(f"Gender          : {gender}")
print(f"Train           : {trains[choice]['name']}")
print(f"Route           : {trains[choice]['from']} -> {trains[choice]['to']}")
print(f"Tickets         : {seats}")
print(f"Total Fare      : ₹{fare}")
print("Booking Status  : CONFIRMED")
print("==========================================")
print("Thank you for booking with us!")