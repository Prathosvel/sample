# Chennai Bus Ticket Booking System

buses = {
    1: {
        "route": "Chennai Central -> Tambaram",
        "fare": 50,
        "seats": 30
    },
    2: {
        "route": "Chennai Central -> Velachery",
        "fare": 40,
        "seats": 25
    },
    3: {
        "route": "Chennai Central -> T. Nagar",
        "fare": 30,
        "seats": 20
    },
    4: {
        "route": "Chennai Central -> OMR (Sholinganallur)",
        "fare": 70,
        "seats": 35
    },
    5: {
        "route": "Chennai Central -> Chennai Airport",
        "fare": 60,
        "seats": 15
    }
}


def display_buses():
    print("\n========== Available Buses ==========")
    print("Bus No\tRoute\t\t\t\tFare\tSeats")
    print("-" * 60)

    for bus_no, details in buses.items():
        print(f"{bus_no}\t{details['route']}\t₹{details['fare']}\t{details['seats']}")

    print("-" * 60)


def book_ticket():
    display_buses()

    try:
        bus_choice = int(input("Enter Bus Number: "))

        if bus_choice not in buses:
            print("Invalid Bus Number!")
            return

        passenger = input("Enter Passenger Name: ")
        tickets = int(input("Enter Number of Tickets: "))

        if tickets <= 0:
            print("Invalid ticket count.")
            return

        if tickets > buses[bus_choice]["seats"]:
            print("Sorry! Not enough seats available.")
            return

        total = tickets * buses[bus_choice]["fare"]
        buses[bus_choice]["seats"] -= tickets

        print("\n========== BOOKING SUCCESS ==========")
        print("Passenger :", passenger)
        print("Route      :", buses[bus_choice]["route"])
        print("Tickets    :", tickets)
        print("Fare/Ticket: ₹", buses[bus_choice]["fare"])
        print("Total Fare : ₹", total)
        print("Seats Left :", buses[bus_choice]["seats"])
        print("=====================================")

    except ValueError:
        print("Please enter valid numeric input.")


def check_seats():
    display_buses()


def main():
    while True:
        print("\n===== Chennai Bus Ticket Booking =====")
        print("1. View Buses")
        print("2. Book Ticket")
        print("3. Check Seat Availability")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            display_buses()

        elif choice == "2":
            book_ticket()

        elif choice == "3":
            check_seats()

        elif choice == "4":
            print("Thank you for using Chennai Bus Ticket Booking System.")
            break

        else:
            print("Invalid Choice! Please try again.")


if __name__ == "__main__":
    main()