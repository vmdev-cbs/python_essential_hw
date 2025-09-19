import random


class Book:
    def __init__(self, autor, book_name, publication, genre):
        self.autor = autor
        self.book_name = book_name
        self.publication = publication
        self.genre = genre

    def __repr__(self):
        return (
            f"Book(autor:{self.autor}"
            f"book_name:{self.book_name}"
            f"publication:{self.publication}"
            f"gener:{self.genre})"
        )

    def __str__(self):
        return f"Book: autor {self.autor}, book_name {self.book_name}, publication {self.publication}, gener{self.genre}"


book1 = Book("War and Peace", "Tolstoy", "1805-1812", "novel")
book2 = Book("Dystopias", "Orwell", "1984", "fentezi")
book3 = Book("The Lord of the Rings", "Tolkien", "1954", "fentezi")

library = [book1, book2, book3]
random_book = random.choice(library)

print(str(book1))
print(str(book2))
print(str(book3))

print(f"Random Book: {random_book}")

print(repr(book1))
print(repr(book2))
print(repr(book3))
