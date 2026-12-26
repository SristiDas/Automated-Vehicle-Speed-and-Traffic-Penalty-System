speed = float(input("Enter vehicle speed: "))
limit = float(input("Enter speed limit: "))
road = int(input("Enter road type (1-Residential, 2-Highway, 3-School Zone): "))
violations = int(input("Enter previous violation count: "))
vehicle = int(input("Enter vehicle type (1-Two-wheeler, 2-Car, 3-Heavy vehicle): "))

# Input validation
if speed < 0 or limit <= 0 or violations < 0:
    print("Invalid input")

elif road < 1 or road > 3 or vehicle < 1 or vehicle > 3:
    print("Invalid road or vehicle type")

else:
    if speed <= limit:
        print("No speed violation")
        print("Penalty: ₹0")

    else:
        excess = speed - limit
        excess_percentage = (excess / limit) * 100

        print("Speed excess:", excess_percentage, "%")

        # Classify violation
        if excess_percentage <= 10:
            print("Violation: Warning")
            penalty = 0

        elif excess_percentage <= 25:
            print("Violation: Minor")
            penalty = 500

        elif excess_percentage <= 50:
            print("Violation: Major")
            penalty = 1500

        else:
            print("Violation: Severe")
            penalty = 3000

        if penalty > 0:

            # School zone surcharge
            if road == 3:
                penalty = penalty + (penalty * 0.50)

            # Previous violation surcharge
            if violations > 3:
                penalty = penalty * 2

            # Heavy vehicle additional penalty
            if vehicle == 3:
                penalty = penalty + 1000

        print("Final traffic penalty: ₹", penalty)

print()
