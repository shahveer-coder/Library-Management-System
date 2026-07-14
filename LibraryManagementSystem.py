books = []

while True:

    print("\n" + "=" * 50)
    print("       LIBRARY MANAGEMENT SYSTEM")
    print("=" * 50)

    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Delete Book")
    print("5. Total Books")
    print("6. Exit")

    choice = int(input("\nEnter your choice: "))

    if choice == 1:

        title = input("Book Title : ")
        author = input("Author Name: ")

        book = {
            "title": title,
            "author": author
        }

        books.append(book)

        print("\n" + "-" * 50)
        print("Book Added Successfully!")
        print("-" * 50)

    elif choice == 2:

        if len(books) == 0:

            print("\n" + "-" * 50)
            print("No Books Available")
            print("-" * 50)

        else:

            print("\n" + "-" * 50)
            print("Books List")
            print("-" * 50)

            count = 1

            for book in books:
                print(f"{count}. Title  : {book['title']}")
                print(f"   Author : {book['author']}")
                print("-" * 50)
                count += 1

    elif choice == 3:

        if len(books) == 0:

            print("\n" + "-" * 50)
            print("No Books Available")
            print("-" * 50)
            continue

        search = input("Enter Book Title: ")

        found = False

        for book in books:

            if book["title"].lower() == search.lower():

                print("\n" + "-" * 50)
                print("Book Found!")
                print("Title  :", book["title"])
                print("Author :", book["author"])
                print("-" * 50)

                found = True
                break

        if found == False:

            print("\n" + "-" * 50)
            print("Book Not Found!")
            print("-" * 50)

    elif choice == 4:

        if len(books) == 0:

            print("\n" + "-" * 50)
            print("No Books Available")
            print("-" * 50)
            continue

        print("\nCurrent Books\n")

        count = 1

        for book in books:
            print(f"{count}. {book['title']} - {book['author']}")
            count += 1

        delete = int(input("\nEnter Book Number to Delete: "))

        if 1 <= delete <= len(books):

            del books[delete - 1]

            print("\n" + "-" * 50)
            print("Book Deleted Successfully!")
            print("-" * 50)

        else:

            print("\n" + "-" * 50)
            print("Invalid Book Number!")
            print("-" * 50)

    elif choice == 5:

        print("\n" + "=" * 50)
        print("TOTAL BOOKS")
        print("=" * 50)
        print("Total Books :", len(books))
        print("=" * 50)

    elif choice == 6:

        print("\n" + "=" * 50)
        print("Thank You For Using Library Management System")
        print("=" * 50)
        break

    else:

        print("\n" + "-" * 50)
        print("Invalid Choice!")
        print("Please Enter A Number Between 1 and 6.")
        print("-" * 50)
