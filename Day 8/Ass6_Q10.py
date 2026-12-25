#Q10.Create a class Book with title and author.
#Add a method to display book details.

class Book:
    def __init__(self,title,author):
        self._title=title
        self._author=author

    def print_details(self):
        print(f"Title of Book is {self._title}")
        print(f"Author of the Book is {self._author}")

c1=Book( "Gitanjali","Rabindranath Tagore")
c1.print_details()