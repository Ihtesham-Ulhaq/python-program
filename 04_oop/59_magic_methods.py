
# Magic methods = Dunder methods (double underscore) __init__, __str__, __eq__
#                 They are automatically called by many of python's built-in operations. 
#                 They allow developers to define or customize the behaviour of objects

class Book:
    
    def __init__(self, title, author, num_pages):
        self.title = title
        self.author = author
        self.num_pages = num_pages
        
    # this dunder changes behaviour of  when we solely print the object 
    # without any of its method where it previously showed the memory address
    # now it will return string representation of that object    
    def __str__(self):
        return f"'{self.title}' by {self.author}"
    # this dunder checks value in both objects and if they are equal gives true
    # without this dunder even if both objects are equal it will still give false
    def __eq__(self, other):
       return self.title == other.title and self.author == other.author
    
    def __lt__(self, other):
        return self.num_pages < other.num_pages
    
    def __gt__(self, other):
        return self.num_pages > other.num_pages
    
    def __add__(self, other):
        return f"{self.num_pages + other.num_pages} pages"
    
    def __contains__(self, keyword):
        return keyword in self.title or keyword in self.author
    
    def __getitem__(self, key):
        if key == "title":
            return self.title
        elif key == "author":
            return self.author
        elif key == "num_pages":
            return self.num_pages
        else:
            return f"Key '{key}' was not found"
        

"""     # you can create your own dunder methods too 
    # which can run automatically or by calling the object without any method
    def __isequalto__(self,other):     
        return self.title == other.title and self.author == other.author  """
    
        
        

book1 = Book("The Hobbit", "J.R.R. Tolkien", 310)
book2 = Book("Harry Potter and The Philosopher's Stone", "J.K. Rowling", 223)
book3 = Book("The Lion, the witch and the wardrobe", "C.S. Lewis", 172)
book4 = Book("The Hobbit", "J.R.R. Tolkien", 230)

print(book1)

print(book1 == book4)
print(book1 == book3)
print("*********")
print(book1 < book2)    # (<) less than operator is not supported between objects without
                        # __lt__ dunder which means less than dunder
print(book1 > book2)    # (>) greater than operator is not supported between objects without
                        # __gt__ dunder which means greater than dunder
                        
print(book1 + book2)

print("Lion" in book3)
print("Lion" in book1)

print(book1["title"])