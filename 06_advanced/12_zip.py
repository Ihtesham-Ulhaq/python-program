# zip(*iterables) = > Creates an iterator that aggregates elements from each of the iterables.
#                     creates a zip object with paired elements stored in tuples
#                     can take any number of iterables (lists, tuples, sets, etc.)
#                     useful for combining multiple iterables into a single iterable

username= ['Dude', 'Bro', 'Mister']
password= ('p@ssword', '12345', 'password123')
login_dates= {'2023-01-01', '2023-01-02', '2023-01-03'}

users = list(zip(username, password, login_dates))

for i in users:
    print(i)
