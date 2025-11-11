from address_book import AddressBook
from record import Record
from decorators import input_error
import pickle


def load_data(filename = 'adressbook.pkl'):
    try:
        with open(filename, "rb") as file:
            return pickle.load(file)
    except FileNotFoundError:
        return AddressBook()

def save_data(book, filename = 'adressbook.pkl'):
    with open(filename, 'wb') as file:
        pickle.dump(book, file)

def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args

def main():
    book = load_data()
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            save_data(book)
            print("Good bye!")
            break

        elif command == "hello":
            print("How can I help you?")

        elif command == "add":
            print(add_contact(args, book))

        elif command == "change":
            print(book)
            print(change_phone(args, book))

        elif command == "phone":
            print(show_phones(args, book))

        elif command == "all":
            print(show_all(book))

        elif command == "add-birthday":
            print(add_birthday(args, book))

        elif command == "show-birthday":
            print(show_birthday(args, book))

        elif command == "birthdays":
            print(birthdays(book))

        else:
            print("Invalid command.")

@input_error
def add_contact(args, book: AddressBook):
    name, phone, *_ = args
    record = book.find(name)
    message = "Contact updated."
        
    if record is None:
        record = Record(name)
        book.add_record(record)
        message = "Contact added."
    if phone:
        record.add_phone(phone)
        
    return message

@input_error
def change_phone(args, book: AddressBook):
    name, old_phone, new_phone, *_ = args
    print(book)
    record = book.find(name)

    if not record:
        return 'Contact not found'
    else:
        record.edit_phone(old_phone, new_phone)
        return 'Phone number updated successfully'
    
@input_error
def show_phones(args, book: AddressBook):
    name, *_ = args
    record = book.find(name)
    if not record:
        return 'Contact not found'
    else:
        return ' '.join(p.value for p in record.phones)
    
def show_all(book: AddressBook):
    if not book.data:
        return "No contacts found"
    return '\n'.join(str(record) for record in book.data.values())

@input_error
def add_birthday(args, book: AddressBook):
    name, date, *_ = args
    record = book.find(name)

    if not record:
        return 'Contact now found'
    
    try:
        record.add_birthday(date)
        return 'Birthday added successfully'
    except ValueError:
        return 'Invalid date format' 
    
@input_error
def show_birthday(args, book: AddressBook):
    name, *_ = args
    record = book.find(name)

    if not record:
        return 'Contact now found'
    
    if not record.birthday:
        return f"{name} has no birthday"
    
    return record.birthday    

def birthdays(book: AddressBook):
    upcoming_birthdays = book.get_upcoming_birthdays()
    return upcoming_birthdays if len(upcoming_birthdays) else "No birthdays in the next 7 days"

if __name__ == "__main__":
    main()