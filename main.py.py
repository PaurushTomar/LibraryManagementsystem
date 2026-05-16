from re import match
import pandas as pd
import time
import os
import pickle

class Library:
    lendRecord = pd.DataFrame([],columns = ['Name','Book','Issue Date'])
    def __init__(self,lstBook,lName):
        self.lstbook = lstBook
        self.lName = lName
        
        df = pd.DataFrame(columns=["Name", "Book", "Issue Date"])  
        base_path = os.path.dirname(os.path.abspath(__file__))
        self.lendfile = os.path.join(base_path, f"{self.lName}Record.csv")
        df.to_csv(self.lendfile, index = False)
        
            
    def displayBook(self):
        print(self.lstbook)
    def displaylrecord(self):
        try:
            self.rec = f"{self.lName}'s Book Lending Record\n{pd.read_csv(self.lendfile)}"
            return self.rec
        except FileNotFoundError:
            return "No lend record found."
    
    def lendBook(self, name, book):
        try:
            # Get current date
            current_time = time.localtime()
            current_date = time.strftime("%d-%m-%Y", current_time)
            
            if(book.lower() in self.lstbook):

                lendRequest = {'Name': name.lower(), 'Book': book.lower(), 'Issue Date': current_date}
                # file_path = 'lenRecord.csv'

                # Check if file exists and read it
                if os.path.exists(self.lendfile):
                    df = pd.read_csv(self.lendfile)
                    borrowed_by = df.loc[df['Book'] == book, 'Name'].values
                    # Check for duplicate entry
                    is_duplicate = ((df['Name'] == name) & (df['Book'] == book)).any()
                    if is_duplicate:
                        return f"⚠️ '{name}' has already borrowed '{book}'. Duplicate entry not allowed"
                    
                    elif (borrowed_by.size > 0):
                        return f"⚠️ Sorry, {book} is already borrowed by {borrowed_by[0]}"
                    else:
                        df = pd.DataFrame(columns=['Name', 'Book', 'Issue Date'])

                    # Append new row
                    new_df = pd.DataFrame([lendRequest])
                    new_df.to_csv(self.lendfile, mode='a', header=not os.path.  exists(self.lendfile),    index=False)

                    return f"✅ '{name}' has successfully borrowed '{book}'."
            else:
                return f"Our Library doesn't have {book}"
        except Exception as e:
            print(f"There is some trouble: {e}")

    def addBook(self,bookName):
        self.lstbook.append(bookName.lower())
        print(f"{bookName} has been added succesfully!")

    def returnBook(self,name,book):
        try:
            # Step 1: Read the CSV into a DataFrame
            df = pd.read_csv(self.lendfile)

            # Step 2: Delete rows
            if ((df['Name'] == name) & (df['Book'] == book)).any():

                df = df[~((df['Name'] == name) & (df['Book'] == book))].reset_index(drop=True)

                # Step 3: Save back to CSV
                df.to_csv(self.lendfile, index=False)
                print(f"{book} has been returned succesfully!")
            else:
                print('Record not found!')
        except Exception as e:
            print(f"There is some trouble: {e}")


def main():
    print('Welcome to Library Management software.')
    log_sign = input("Do you want to (Create new Library -> 1) or (Login -> 2): ")
    if(log_sign != "1" and log_sign != "2"):
        print('Please enter 1 or 2 only')
    elif(log_sign == '1'):
        lname = input("Enter Library Name: ")
        books = []
        while True:
            book = input("Enter book name or quit(to exit): ")
            if(book == 'quit'):
                break
            else:
                books.append(book)
        
        lib = Library(books, lname)
        
        # Save library using pickle
        with open(f'{lname}.pkl', 'wb') as f:
            pickle.dump(lib, f)

        print(f'✅ Your library "{lname}" has been created and saved.')
    elif log_sign == '2':
        lname = input("Enter Library Name to login: ")
        try:
            with open(f'{lname}.pkl', 'rb') as f:
                lib = pickle.load(f)
                print(f'✅ Welcome back to "{lib.lName}" Library!')
                
        except FileNotFoundError:
            print("❌ Library not found. Make sure you typed the correct name.")

    while True:
        print("\n--- Library Menu ---")
        print("1. Show all books")
        print("2. Lend a book")
        print("3. Add a book")
        print("4. Return a book")
        print("5. View lend record")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            print("\nAvailable books:")
            lib.displayBook()

        elif choice == '2':
            name = input("Enter your name: ")
            book = input("Enter the book name: ")
            print(lib.lendBook(name, book))

        elif choice == '3':
            book = input("Enter the name of the book to add: ")
            lib.addBook(book)

        elif choice == '4':
            name = input("Enter your name: ")
            book = input("Enter the name of the book to return: ")
            lib.returnBook(name, book)

        elif choice == '5':
            print(lib.displaylrecord())

        elif choice == '6':
            print("Thank you for using the library!")
            break

        else:
            print("Invalid choice. Please enter a number between 1-6.")

if __name__ == "__main__":
    main()























