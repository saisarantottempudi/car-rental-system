from rentalshop import RentalShop
from customer import Customer
from VIPcustomer import VIPCustomer

# A list of customers who are VIPs and get special pricing
VIP_CUSTOMER_LIST = ["Sai Saran", "Shrini", "Tanisha", "Bilques", "Amith"]

# Function to create either a regular customer or a VIP customer
def create_customer(name):
    # Check if the customer is in the VIP list
    if name in VIP_CUSTOMER_LIST:
        print("You are a VIP customer! Enjoy exclusive rates.")  # Inform the customer they are VIP
        return VIPCustomer(name)  # Create and return a VIP customer object
    else:
        return Customer(name)  # Return a regular customer object if not VIP

def main():
    # Create an instance of the RentalShop class
    shop = RentalShop()
    print("Welcome to the Car Rental System!")  # Welcome message

    while True:
        # Ask the user for their name to create a customer
        customer_name = input("\nEnter your name: ").strip()
        customer = create_customer(customer_name)  # Create the customer based on their name
        print(f"Hey {customer_name}, Welcome to Car Rental Services! What are you looking for?")

        while True:
            # Show menu options to the customer
            print("\n1. Inquire Car availability")
            print("2. Rent a Car")
            print("3. Return a Car")
            print("4. Rental Logs (Admin Only)")
            print("5. Request a Bill")
            print("6. Exit")

            choice = input("Enter your choice: ").strip()

            if choice == "1":
                # Customer wants to inquire about car availability
                customer.inquire_stock(shop)

            elif choice == "2":
                # Customer wants to rent a car
                car_type = input("Enter car type (hatchback/sedan/suv): ").lower().strip()
                days = int(input("Enter number of days: "))  # Get rental duration
                customer.rent_car(shop, car_type, days)

                # End the current session after renting
                print("\nThank you for renting with us! Returning to the main menu for the next customer.")
                break  # Break out of the inner loop to go back to main menu

            elif choice == "3":
                # Customer wants to return a car
                car_type = input("Enter car type to return (hatchback/sedan/suv): ").lower().strip()
                customer.return_car(shop, car_type)

            elif choice == "4":
                # Admin wants to view rental logs
                admin_password = input("Enter admin password: ")
                if admin_password == "admin123":  # Check if password matches
                    shop.display_rental_logs()  # Display rental logs
                else:
                    print("Access Denied. Invalid password.")  # If wrong password, deny access

            elif choice == "5":
                # Customer wants to request a bill
                customer.request_bill(shop)

            elif choice == "6":
                # Exit the system
                print("Thank you for using our service!")
                break  # Break out of the loop and end the program

            else:
                print("Invalid choice! Please try again.")  # If an invalid choice is entered, show an error

# This ensures the main function is only executed if this script is run directly, not when imported
if __name__ == "__main__":
    main()

