# first version of this timer

import time

select = ""
while select not in ("10", "30", "60", "custom"):
    select = input("Select a timer setting: 10, 30, or 60 seconds, or 'custom': ").strip().lower()
    if select not in ("10", "30", "60", "custom"):
        print("Selection not valid.")

if select == "10":
    seconds = 10
elif select == "30":
    seconds = 30
elif select == "60":
    seconds = 60
else:
    while True:
        try:
            seconds = int(input("How long? "))
            if seconds > 0:
                break
            print("Choose a positive whole number.")
        except ValueError:
            print("Choose a positive whole number.")

print(f"{seconds}-second timer selected.")
print("The timer will start shortly, please prepare.")
time.sleep(3)

for elapsed in range(1, seconds + 1):
    time.sleep(1)
    print(f"{elapsed} second{'s' if elapsed != 1 else ''}")

print("Time's up!")

# second version of this timer
print("Second version of this timer")
#import time

select = ""
while select not in ("10", "30", "60", "custom"):
    select = input("Select a timer setting: 10, 30, or 60 seconds, or 'custom': ").strip().lower()
    if select not in ("10", "30", "60", "custom"):
        print("Selection not valid.")

if select == "10":
    duration = 10
    print("10-second timer selected.")
elif select == "30":
    duration = 30
    print("30-second timer selected.")
elif select == "60":
    duration = 60
    print("60-second timer selected.")
elif select == "custom":
    print("Custom timer selected.")
    duration = 0
    while duration <= 0:
        raw_time = input("How many seconds? ").strip()
        if raw_time.isdigit() and int(raw_time) > 0: # conditional operator 
            duration = int(raw_time)
        else:
            print("Choose a whole number greater than 0.")

print("The timer will start shortly, please prepare.")
time.sleep(3)

for x in range(1, duration + 1):
    time.sleep(1)
    print(f"{x} second{'s' if x != 1 else ''}")

print("Time's up!")