# Parking Management System
# MIS2341 - Programming in Business - Assignment 1


# Function that returns the parking fee (hours x hourly rate)
def calculate_fee(hours, rate):
    fee = hours * rate
    return fee


print("===== Parking Management System =====")

total_vehicles = 0     # counter for the number of vehicles
total_revenue = 0      # sum of all parking fees

# Main loop: register one vehicle in each iteration
while True:

    # Read the plate number and make sure it is not empty
    while True:
        plate = input("Plate: ")
        plate = plate.strip()
        plate = plate.upper()
        if plate == "":
            print("Error: plate number cannot be empty. Please try again.")
        else:
            break

    # Read the parking hours and make sure it is a positive whole number
    while True:
        try:
            hours = int(input("Hours: "))
            if hours > 0:
                break
            else:
                print("Error: hours must be greater than 0. Please try again.")
        except:
            print("Error: please enter a whole number. Please try again.")

    # Select the hourly rate from the pricing table
    if hours <= 3:
        rate = 5
    elif hours <= 6:
        rate = 4
    else:
        rate = 3.5

    # Calculate the fee and update the daily totals
    fee = calculate_fee(hours, rate)
    total_vehicles = total_vehicles + 1
    total_revenue = total_revenue + fee

    # Display the details of this vehicle
    print("Plate Number:", plate)
    print("Parking Hours:", hours)
    print("Hourly Rate:", rate, "SAR")
    print("Parking Fee:", fee, "SAR")

    # Ask the user to continue (only yes or no are accepted)
    while True:
        answer = input("Continue? (yes/no): ")
        answer = answer.strip()
        answer = answer.lower()
        if answer == "yes" or answer == "no":
            break
        else:
            print("Please answer yes or no.")

    if answer == "no":
        break
    print()

# Display the daily summary
print()
print("----- Daily Summary -----")
print("Total Vehicles:", total_vehicles)
print("Total Revenue:", total_revenue, "SAR")
