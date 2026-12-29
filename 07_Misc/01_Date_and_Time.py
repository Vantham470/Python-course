# Date and time
import datetime

date = datetime.date(2026, 3, 14)
today = datetime.date.today()

time = datetime.time(1, 0, 0)
now = datetime.datetime.now()

# format appearance of the string
now = now.strftime("%H:%M:%S %d-%m-%Y")

target_datetime = datetime.datetime(2030, 3, 14, 1, 0, 0)
current_datetime = datetime.datetime.now()

if target_datetime < current_datetime:
    print("Target date has passed")
else:
    print("target day has NOT passed")



