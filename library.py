# library.py - Personal Library Manager

import json
import os

BOOKS_FILE = "books.json"

def load_books():
    if os.path.exists(BOOKS_FILE):
        with open(BOOKS_FILE, 'r') as f:
            return json.load(f)
    return []

def save_books(books):
    with open(BOOKS_FILE, 'w') as f:
        json.dump(books, f, indent=2)

def add_book(books):
    print("\n[ADD NEW BOOK]")
    title = input("Title: ")
    author = input("Author: ")
    year = input("Year: ")
    
    books.append({"title": title, "author": author, "year": year})
    save_books(books)
    print(f"Success: '{title}' added")

def show_books(books):
    print("\n[YOUR LIBRARY]")
    if not books:
        print("No books in library.")
        return
    
    for i, book in enumerate(books, 1):
        print(f"{i}. {book['title']} - {book['author']} ({book['year']})")

def search_books(books):
    keyword = input("\n[SEARCH] Enter keyword: ").lower()
    found = [book for book in books 
             if keyword in book['title'].lower() or keyword in book['author'].lower()]
    
    if found:
        print(f"\nFound {len(found)} book(s):")
        for book in found:
            print(f"  - {book['title']} by {book['author']}")
    else:
        print("No matches found.")

def delete_book(books):
    show_books(books)
    if not books:
        return
    
    try:
        num = int(input("\nEnter number to delete: "))
        if 1 <= num <= len(books):
            removed = books.pop(num - 1)
            save_books(books)
            print(f"Success: '{removed['title']}' deleted")
        else:
            print("Invalid number")
    except ValueError:
        print("Please enter a valid number")

def main():
    books = load_books()
    
    while True:
        print("\n" + "="*35)
        print("     LIBRARY MANAGER")
        print("="*35)
        print("1. Add book")
        print("2. Show all books")
        print("3. Search books")
        print("4. Delete book")
        print("5. Exit")
        print("-"*35)
        
        choice = input("Choose (1-5): ")
        
        if choice == '1':
            add_book(books)
        elif choice == '2':
            show_books(books)
        elif choice == '3':
            search_books(books)
        elif choice == '4':
            delete_book(books)
        elif choice == '5':
            print("\nGoodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()