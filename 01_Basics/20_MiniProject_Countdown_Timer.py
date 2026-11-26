# Countdown timer program 

import time

my_time = int(input("Enter your time in seconds: "))

for x in range(my_time, 0, -1): # reversed function need to use "range(0, my_time):"
    seconds = x % 60
    minutes = int(x / 60) % 60
    hours = int(x % 3600)
    print(f"{hours:02}:{minutes:02}:{seconds:02}")
    time.sleep(1)
    
print("It on time for you!")
