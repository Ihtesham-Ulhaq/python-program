
import datetime

date = datetime.date(2025, 1, 15)
today = datetime.date.today()

time = datetime.time(12, 30, 0)
now = datetime.datetime.now()

print(date)
print(today)
print(time)
print(now)

now = now.strftime("%H:%M:%S %d-%m-%Y")
# search online for more string formating

print(now)


target_datetime = datetime.datetime(2030, 1, 2, 12, 30, 1)

current_datetime = datetime.datetime.now()

if target_datetime < current_datetime:
    print("target date has passed")
else:
    print("target date has yet to pass")
