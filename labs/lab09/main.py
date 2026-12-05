# Starting file for LAB 9
# Include your course number, student first and last name, and date in the comment header
# CS 31 Lab Activity 9
# December 5, 2026
# Riley Griffin
def main():

    #title/greeting in your output
    print("Account Validation Program")

    full_name = get_full_name()
    print()
    
    password = get_password()
    print()

    # use a function to get a valid email address
    email = get_email()
    print()

    #use a function to get a valid phone number
    phone_number = get_phone_number()
    print()

    #valid, display a message including the phone number format that uses dots to group the digits. 
    first_name = get_first_name(full_name)   
    user_phone_number = format_phone_number(phone_number)

    print(f"Hi {first_name}, thanks for creating an account.")         
    print(f"We'll text your confirmation code to this number: {user_phone_number}")  

    #exit message
    print()
    print("Thank you, Goodbye.")
    
def get_full_name():
    while True:
        name = input("Enter full name:       ").strip()
        if " " in name:
            return name
        else:
            print("You must enter your full name.")
    
def get_first_name(full_name):
    index1 = full_name.find(" ")
    first_name = full_name[:index1]
    return first_name
    
def get_password():
    while True:
        digit = False
        cap_letter = False
        password = input("Enter password:        ").strip()
        for char in password:
            if char.isdigit():
                digit = True
            elif char.isupper():
                cap_letter = True
        if digit == False or cap_letter == False or len(password) < 8:
            print(f"Password must be 8 characters or more \n"
                  f"with at least one digit and one uppercase letter.")
        else:
            return password

#create a function to get a valid email address
#contain an @ sign and end with ".com"
def get_email():
    while True:
        email = input("Enter email address:      ").strip()
        if "@" in email and email.lower().endswith(".com"):
            return email
        else:
            print("Please enter a valid email address.")
    
#create a function to get a valid phone number
#remove all spaces, dashes, parentheses, and periods from the number, 10 characters
def get_phone_number():
    while True:
        clean_number = ""
        phone = input("Enter phone number:       ")
        for char in phone:
                    if char not in " -().":
                        clean_number += char
        if len(clean_number) == 10 and clean_number.isdigit():
            return clean_number
        else:
            print("Please enter a 10-digit phone number.")

#puts periods between digits in phone number
def format_phone_number(phone):
    return (f"{phone[:3]}.{phone[3:6]}.{phone[6:]}")

        
if __name__ == "__main__":
    main()
