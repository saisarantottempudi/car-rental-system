from customer import Customer

# A class for VIP customers that inherits from the Customer class
class VIPCustomer(Customer):
    # Constructor for the VIP customer, setting their name and special VIP pricing
    def __init__(self, name):
        super().__init__(name)  # Call the parent class's constructor to set the name
        # Special VIP pricing for different car types
        self.vip_prices = {
            "hatchback": 20,  # VIP price for hatchback per day
            "sedan": 35,      # VIP price for sedan per day
            "suv": 80         # VIP price for SUV per day
        }

    # Method for renting a car with VIP prices
    def rent_car(self, shop, car_type, days):
        # Check if the car type is in stock
        if shop.stock[car_type] > 0:
            rate_per_day = self.vip_prices[car_type]  # Use VIP pricing for the car type
            print(f"As a VIP, you have rented a {car_type} car for {days} days.")
            print(f"You will be charged {rate_per_day} pounds per day. Enjoy the loyalty benefits!")
            shop.update_stock(car_type, "rent")  # Update the stock after the car is rented
            shop.log_rental(self.name, car_type, days, rate_per_day)  # Log the rental details in the shop's logs
        else:
            # If the car is not available, inform the customer and suggest alternatives
            print(f"The car model '{car_type}' is out of stock. Sorry for the inconvenience.")
            self.suggest_alternatives(shop)  # Suggest other available car types

