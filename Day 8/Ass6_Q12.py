#Q12.Create a class Author with name.
#Create a class Book that has an Author object.
#Display book and author details.

class Author:
    def __init__(self, name):
        self._name = name

    def print_details(self):
        print(f"Author Name is : {self._name}")


class Book:
    def __init__(self, title, author):
        self._title = title
        self._author = author

    def display_details(self):
        print(f"Book Title is : {self._title}")
        self._author.print_details()


a1 = Author("Rabindranath Tagore")
b1 = Book("Gitanjali", a1)
b1.display_details()
