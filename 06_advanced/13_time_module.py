import time

# Thu Jan  1 05:00:00 1970
print(time.ctime(0))
# Converts a time expressed in seconds since the epoch
# to a string representing local time.
# epoch = where your computer thinks time began.

print(time.ctime())  # current time
print(time.ctime(10000))  # 10,000 seconds after epoch

print()
print(time.time())  # current time in seconds since epoch
print(time.ctime(time.time()))  # converting back to string format with ctime
                                # should match current time above
print()
time_object = time.localtime()  # get struct_time object
time_UTC = time.gmtime()  # get struct_time object in UTC
print(time_UTC)
print(time_object)
print()
local_time = time.strftime("%B %d %Y %H:%M:%S", time_object)  # formatted time string
# format: Year-Month-Day Hour:Minute:Second
print(local_time)
local_time_UTC = time.strftime("%B %d %Y %H:%M:%S", time_UTC)  # formatted time string in UTC
print(local_time_UTC)

print()
print()

time_string = "21 June, 2024"
time_obj = time.strptime(time_string, "%d %B, %Y")  # convert string to struct_time
print(time_obj)

print()

time_tuple = (2020, 4, 21, 5, 30, 0, 0, 0, 0)  # Year, Month, Day, Hour, Minute, Second, Weekday, Yearday, DST
time_string = time.asctime(time_tuple)  # convert struct_time to string
print(time_string)

print()

time_tuple = (2020, 4, 21, 5, 30, 0, 0, 0, 0)  # Year, Month, Day, Hour, Minute, Second, Weekday, Yearday, DST
time_string = time.mktime(time_tuple) # convert struct_time to seconds since epoch
print(time_string)
