class RentalShop:
    # Constructor to initialize the car stock, pricing, and rental logs
    def __init__(self):
        # Setting initial stock for each car type
        self.stock = {
            "hatchback": 10,  # 10 hatchbacks available
            "sedan": 10,      # 10 sedans available
            "suv": 5          # Only 5 SUVs available
        }
        # Pricing structure for different durations
        self.prices = {
            "hatchback": {"less_than_a_week": 30, "more_than_a_week": 25},  # Prices per day for hatchback
            "sedan": {"less_than_a_week": 50, "more_than_a_week": 45},      # Prices per day for sedan
            "suv": {"less_than_a_week": 100, "more_than_a_week": 90}        # Prices per day for SUV
        }
        self.rental_logs = []

    # Method to display the current availability of cars
    def display_availability(self):
        print("\nCurrent Stock:")
        for car_type, count in self.stock.items():  # Loop through the stock dictionary
            print(f"{car_type.capitalize()}: {count} available")  # Display available cars with proper capitalization

    # Method to calculate the rental cost based on car type and days
    def calculate_rent(self, car_type, days):
        if days < 7:  # If renting for less than a week
            return self.prices[car_type]["less_than_a_week"]
        else:  # If renting for a week or more
            return self.prices[car_type]["more_than_a_week"]

    # Method to update the stock after renting or returning a car
    def update_stock(self, car_type, action):
        if action == "rent":  # When a car is rented
            self.stock[car_type] -= 1  # Decrease the stock count by 1
        elif action == "return":  # When a car is returned
            self.stock[car_type] += 1  # Increase the stock count by 1

    # Method to log rental details
    def log_rental(self, customer_name, car_type, days, rate_per_day):
        # Add the rental details to the rental_logs list
        self.rental_logs.append({
            "customer_name": customer_name,  
            "car_type": car_type,            # Type of car rented
            "days": days,                    # Number of days rented
            "rate_per_day": rate_per_day,    # Cost per day for the rental
            "status": "Rented"               # Status of the transaction (initially set to "Rented")
        })

    # Method to update the status of a rental to "Returned"
    def log_return(self, customer_name, car_type):
        
        for log in self.rental_logs:
            # Check if the customer name, car type, and status match the return
            if log["customer_name"] == customer_name and log["car_type"] == car_type and log["status"] == "Rented":
                log["status"] = "Returned"  # Update the status to "Returned"
                break  # Exit the loop after updating

    # Method to display all rental logs
    def display_rental_logs(self):
        if not self.rental_logs:  # Check if there are no logs
            print("\nNo rentals have been logged yet.")  # Inform the user that the log is empty
        else:
            print("\nRental Logs:")
            # Loop through each rental log and print the details
            for log in self.rental_logs:
                print(
                    f"Customer: {log['customer_name']}, Car: {log['car_type']}, Days: {log['days']}, "
                    f"Rate: {log['rate_per_day']} pounds/day, Status: {log['status']}"
                )
