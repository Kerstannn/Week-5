# Interactive book collection app
def display_menu():
    """ Display The Main Menu Options """
    print("\n" + "="*45)
    print(" MY BOOK COLLECTION APP ")
    print("==="*45)
    print("1. View all book titles ")
    print("2. View all book details ")
    print("3. Add a new book ")
    print("4. Exit the program ")
    print("="*45)

def show_title(books):
    """ Display Only the Titles """
    print("\n Book Titles: ")
    for book in books:
        print(f"{book['title']}")

def show_full_details(books):
    """ Display Complete Information of all Books """
    print("\n Full Book Details: ")
    for i, book in enumerate(books, 1):
        print(f"{i}. {book['genre']}")
        print(f" Genre : {book['genre']}")
        print(f" Year : {book['year']}")
        print(f" Rating : {book['rating']}/10")
        print("_"*45)

def add_new_book(books):
    """ Add a New Book to the Collection """
    print("\n Add a New Book")

    title = input("Enter book title: ").strip()
    genre = input("Enter book genre: ").strip()
    # Get valid year
    while True:
        try:
            year = int(input("Enter publication year: "))
            break
        except ValueError:
            print(" X Please enter a valid year (Numbers Only). ")

    #Get vald rating
    while True:
        try:
            rating = float(input("Enter book rating (0-10): "))
            if 0 <= rating <= 10:
                break
            else:
                print(" X Rating must be in between 0 and 10. ")
        except ValueError:
            print(" X Please enter a valid number for rating. ")

        new_book = {
            "title" : title,
            "genre" : genre,
            "year" : year,
            "rating" : rating
        }

        books.append(new_book)
        print(f"\n Book '{title}' added successfully!")

        #==================== MAIN PROGRAM ====================

books = [
    {"title" : " The Hobbit", "genre" : " Fantasy", "year" : 1937, "rating" : 8.8},
    {"title" : " Atomic Habbit", "genre" : " Self-Help", "year" : 2018, "rating" : 8.5},
    {"title" : " Dune", "genre" : " Sci-Fi", "year" : 1985, "rating" : 9.0}
]

print("=== Welcome to My Book Collection App ===\n")

while True:
    display_menu()

    choice = input("\n Enter your choice (1-4): ").strip()

    if choice == "1":
        show_title(books)
    elif choice == "2":
        show_full_details(books)
    elif choice == "3":
        add_new_book(books)
    elif choice == "4":
        print("\n Thank You For Using Book Collection App. Goodbye!")
        break
    else:
        print("\n X Invalid choice. Please enter a valid option.")