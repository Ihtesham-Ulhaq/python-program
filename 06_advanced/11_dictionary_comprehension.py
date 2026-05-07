# Dictionary comprehension = creates dictionaries using an expression
#                          can replace for loops and certain lambda functions
#                          {key: expression for (key, value) in iterable}
#                          {key: expression for (key, value) in iterable if conditional}
#                          {key: (if/else) for (key, value) in iterable}
#                          {key: function(value) for (key, value) in iterable}
#                          useful for mapping and filtering
#                          similar to list comprehension
#                          use {} instead of []

cities_in_f = {'New york': 32, 'Boston': 75, 'Los Angeles': 100, 'Chicago': 50}
cities_in_c = {key: round((value - 32)*(5/9)) for (key, value) in cities_in_f.items()}
print(cities_in_c)

weather = {'New york': 'snowing', 'Boston': 'sunny', 'Los Angeles': 'sunny', 'Chicago': 'cloudy'}
cloudy_weather = {key: value for (key,value) in weather.items() if value == 'cloudy'}
print(cloudy_weather)


cities = {'New york': 32, 'Boston': 75, 'Los Angeles': 100, 'Chicago': 50}
desc_cities = {key: ("WARM" if value >= 40 else "COLD") for key,value in cities.items()}
print(desc_cities)


def check_temp(value):
    if value >= 70:
        return "HOT"
    elif 40 <= value < 70:
        return "WARM"
    else:
        return "COLD"

cities = {'New york': 32, 'Boston': 75, 'Los Angeles': 100, 'Chicago': 50}
desc_cities = {key: check_temp(value) for key,value in cities.items()}

print(desc_cities) 
