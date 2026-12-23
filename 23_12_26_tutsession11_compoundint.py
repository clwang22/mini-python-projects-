# v3 (compound yearly, monthly or weekly)

# Initial values
principle = 0
rate = 0

# Establishing while loops to ensure valid input
while principle <= 0:
    principle = float(input("Enter the principal amount: "))
    if principle <= 0:
        print("Principal amount must be greater than 0. Please try again.")

while rate <= 0:
    rate = float(input("Enter the annual interest rate (in decimal form): "))
    if rate <= 0:
        print("Interest rate must be greater than 0. Please try again.")

compound_frequency = ""
while compound_frequency not in ("yearly", "monthly", "weekly"):
    compound_frequency = input("Compounded yearly, monthly or weekly? ").lower()
    if compound_frequency not in ("yearly", "monthly", "weekly"):
        print("Time is not valid.")

if compound_frequency == "yearly":
    time = 0
    while time <= 0:
        time = float(input("Enter the time in years: "))
        if time <= 0:
            print("Time must be greater than 0. Please try again.")
    balance = principle * (1 + rate / 100) ** time
    print(f"Your balance after {time:g} years will be: ${balance:.2f}")

elif compound_frequency == "monthly":
    time = 0
    while time <= 0:
        time = float(input("Enter the time in months: "))
        if time <= 0:
            print("Time must be greater than 0. Please try again.")
    monthly_rate = rate / 100 / 12
    balance = principle * (1 + monthly_rate) ** time
    print(f"Your balance after {time:g} months will be: ${balance:.2f}")

else:
    time = 0
    while time <= 0:
        time = float(input("Enter the time in weeks: "))
        if time <= 0:
            print("Time must be greater than 0. Please try again.")
    weekly_rate = rate / 100 / 52
    balance = principle * (1 + weekly_rate) ** time
    print(f"Your balance after {time:g} weeks will be: ${balance:.2f}")