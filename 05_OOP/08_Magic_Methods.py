# Magic methods =  Dander methods (double underscore) __init__, __str__, __eq__
#                  They are automatically called by many of python's built-in operation.
#                  They allow developers to define or customize the behavior of objects

    
class Book:
    def __init__(self, title, author, num_page):
        self.title = title
        self.author = author
        self.num_page = num_page

    def __str__(self):
        return f"{self.title} by {self.author}"
    
    def __eq__(self, other):
        return self.title == other.title and self.author == other.author
    
    def __lt__(self, other):
        return self.num_page < other.num_page
    

    def __add__(self, other):
        return f"{self.num_page + other.num_page} pages"
    
    def __contains__(self, keyword):
        return keyword in self.title or keyword in self.author
    
    def __getitem__(self, key):
        if key == "title":
            return self.title
        elif key == "author":
            return self.author
        elif key == "num_page":
            return self.num_page
        else:
            return f"key '{key}' was not found"

book1 = Book("The legendary Levin", "S.K.I Nita", 304)
book2 = Book("My love", "T.G Vanntham", 278)
book3 = Book("An Emotional", "R.D.Y Levin", 213)

# print(book1)
# print(book1 == book2)
# print(book2 > book3)
# print(book1 + book2)
# print("Levin" in book3)
# print(book1['title'])
# print(book2['author'])
# print(book1['num_page'])
print(book3['Prime'])


