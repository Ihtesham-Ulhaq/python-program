# Higher order functions are functions that can take other
# functions as arguments or return functions as their result.

def load(text):
    return text.upper()


def quiet(text):
    return text.lower()


def hello(func):
    text = func("Hello")
    print(text)


hello(load)   # Outputs: HELLO
hello(quiet)  # Outputs: hello


def divior(x):
    def divident(y):
        return y / x
    return divident  # function address returned


divide_by_2 = divior(2)
print(divide_by_2(10))  # Outputs: 5.0
