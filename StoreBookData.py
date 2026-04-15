# Task: create a book using dictionary
    # 1. Title
    # 2. Genre
    # 3. Year
    # 4. Rating
# Then create a list with 3 books

# One book store as dictionary

book1 = {
    "Title": "The Hobbit",
    "Genre": "Fantasy",
    "Year": 1937 ,
    "Rating": 8.8
}

# A list of dictionaries to store multiple books

books = [
    {"Title": "The Hobbit", "Genre": "Fantasy", "Year": 1937, "Rating": 8.8},
    {"Title": "Atomic Habbits", "Genre": "Self-Help", "Year": 2018, "Rating": 8.5},
    {"Title": "Dune", "Genre": "Sci-Fi", "Year": 1965, "Rating": 9.0}
]

# Loop through the list and print each title
for book in books:
    print(book["Title"])


# This function adds one new book to the list

def add_book(books):
    title = input("Enter Book Title: ")
    genre = input("Enter Book Genre: ")
    year = int(input("Enter Publishing Year: "))
    rating = float(input("Enter Book Rating: "))

    book = {
        "Title": title,
        "Genre": genre,
        "Year": year,
        "Rating": rating
    }

books.append(books)
print(" Book added successfully ")

books = []
add_book(books)
print(books)