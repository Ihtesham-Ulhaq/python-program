
# How to connect to an API using python

import requests
# download requests using pip install requests command in terminal


# got URL from pokeAPI which is next to search bar

base_url = "https://pokeapi.co/api/v2/"


def get_pokemon_info(name):
    url = f"{base_url}/pokemon/{name}"
    response = requests.get(url)
    'print(response)'    # gives a URL status in the form of <Response [200]>
# where,
# Informational responses (100 - 199)
# Successful responses (200 - 299)    200 OK
# Redirectional messages (300 - 399)
# Client error responses (400 - 499)  404 Not-found
# Server error responses (500 - 599)
#  defined by RFC 9110
# can be searched by writing
# HTTP response status codes
    if response.status_code == 200:
        pokemon_data = response.json()     # when we get data from API it will
#                                            be in .json format
#       print(pokemon_data)    # will give a huge dictionary as output
        return pokemon_data
    else:
        print(f"Failed to retrive data {response.status_code}")


pokemon_name = "pikachu"  # write any pokemon name in it to search its data

pokemon_info = get_pokemon_info(pokemon_name)   # the dictionary will be saved
# in pokemon_info. which will be much easier to work with

if pokemon_info:
    print(f"Name: {pokemon_info["name"].capitalize()}")
    print(f"Id: {pokemon_info["id"]}")
    print(f"Height: {pokemon_info["height"]}")
    print(f"Weight: {pokemon_info["weight"]}")

# the info written above is provided in the API and its just a
# portion of it. it also contains there skills habits
# how they move, talk and much more which you can search on
# website pokeAPi or print the line 16 where it will
# give all the data from website just of that pokemon
# but it will shown in terminal so its a difficult to read
