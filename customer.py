from rentalshop import RentalShop

# A class to represent the customer actions and details
class Customer:
    # Constructor to initialize the customer with their name
    def __init__(self, name):
        self.name = name  # The name will act as a unique identifier for each customer

    # Method to check the available cars in the shop
    def inquire_stock(self, shop):
        shop.display_availability()  # Calls the shop's display method to show the stock

    # Method for renting a car from the shop
    def rent_car(self, shop, car_type, days):
        # Check if the requested car type is in stock
        if shop.stock[car_type] > 0:
            # Calculate the rate per day based on the number of days
            rate_per_day = shop.calculate_rent(car_type, days)
            print(f"You have rented a {car_type} car for {days} days.")
            print(f"You will be charged {rate_per_day} pounds per day. We hope you enjoy our service.")
            shop.update_stock(car_type, "rent")  # Update the shop's stock after renting
            # Record the rental details in the shop's logs
            shop.log_rental(self.name, car_type, days, rate_per_day)
        else:
            # If the car is not available, inform the customer and suggest alternatives
            print(f"The car model '{car_type}' is out of stock. Sorry for the inconvenience.")
            self.suggest_alternatives(shop)

    # Method to suggest other car types that are available
    def suggest_alternatives(self, shop):
        print("\nAlternative models available:")
        for car_type, count in shop.stock.items():  # Check each car type in the shop's stock
            if count > 0:  # If the car type is available, display it
                print(f"{car_type.capitalize()}: {count} available")

    # Method to return a rented car to the shop
    def return_car(self, shop, car_type):
        # Search for the rental record that matches the customer's name and the car type
        rental_entry = next(
            (log for log in shop.rental_logs if log["customer_name"] == self.name and log["car_type"] == car_type and log["status"] == "Rented"),
            None
        )

        if rental_entry:
            shop.update_stock(car_type, "return")  # Update the stock since the car is returned
            # Calculate the total amount for the rental period
            total_amount = rental_entry["days"] * rental_entry["rate_per_day"]
            shop.log_return(self.name, car_type)  # Update the rental status in the logs
            print("\nReturn Summary:")
            print(f"Customer Name: {self.name}")
            print(f"Car Type: {car_type}")
            print(f"Rented Period: {rental_entry['days']} days")
            print(f"Rate per Day: {rental_entry['rate_per_day']} pounds")
            print(f"Total Amount: {total_amount} pounds")
        else:
            # If the car wasn't rented by the customer, show an error message
            print("You did not rent this car.")

    # Method to request the bill for a car rental
    def request_bill(self, shop):
        # Ask the user to input their name and the car type they rented
        customer_name = input("Enter your name to request the bill: ").strip()
        car_type = input("Enter the car type (hatchback/sedan/suv): ").lower().strip()

        # Search for the rental record that matches the customer's name and car type
        rental_entry = next(
            (log for log in shop.rental_logs if log["customer_name"] == customer_name and log["car_type"] == car_type),
            None
        )

        if rental_entry:
            # Calculate the total amount for the rental period
            total_amount = rental_entry["days"] * rental_entry["rate_per_day"]
            print("\nYour Bill:")
            print(f"Customer Name: {rental_entry['customer_name']}")
            print(f"Car Type: {rental_entry['car_type']}")
            print(f"Rented Period: {rental_entry['days']} days")
            print(f"Rate per Day: {rental_entry['rate_per_day']} pounds")
            print(f"Total Amount: {total_amount} pounds")
        else:
            # If no record is found, show an error message
            print(f"No rental found for {customer_name} with car type {car_type}. Please check your information.")
