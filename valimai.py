class IPLTicketBooking:
    def __init__(self):
        self.matches = {
            1: {
                "match": "CSK vs MI",
                "venue": "Chennai",
                "price": 1500,
                "available": 100
            },
            2: {
                "match": "RCB vs KKR",
                "venue": "Bengaluru",
                "price": 1800,
                "available": 80
            },
            3: {
                "match": "GT vs RR",
                "venue": "Ahmedabad",
                "price": 1200,
                "available": 120
            }
        }

    def display_matches(self):
        print("\n====== IPL MATCHES ======")
        for key, value in self.matches.items():
            print(f"{key}. {value['match']}")
            print(f"   Venue      : {value['venue']}")
            print(f"   Ticket ₹   : {value['price']}")
            print(f"   Available  : {value['available']}")
            print()

    def book_ticket(self):
        self.display_matches()

        try:
            choice = int(input("Select Match Number: "))

            if choice not in self.matches:
                print("Invalid match selection.")
                return

            tickets = int(input("Enter number of tickets: "))

            match = self.matches[choice]

            if tickets <= 0:
                print("Invalid ticket quantity.")
                return

            if tickets > match["available"]:
                print("Sorry! Not enough tickets available.")
                return

            total = tickets * match["price"]
            match["available"] -= tickets

            print("\n===== BOOKING CONFIRMED =====")
            print("Match :", match["match"])
            print("Venue :", match["venue"])
            print("Tickets :", tickets)
            print("Total Amount : ₹", total)
            print("Remaining Tickets :", match["available"])

        except ValueError:
            print("Please enter valid numbers.")

def main():
    booking = IPLTicketBooking()

    while True:
        print("\n====== IPL TICKET BOOKING ======")
        print("1. View Matches")
        print("2. Book Ticket")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            booking.display_matches()
        elif choice == "2":
            booking.book_ticket()
        elif choice == "3":
            print("Thank you for using IPL Ticket Booking System.")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()