# Starting file for LAB 9
# Include your course number, student first and last name, and date in the comment header
#Nazar Hammam .12/02/2026

def main():
    print("* *")
    full_name = get_full_name()
    print()
    
    password = get_password()
    print()
    #validate email address - must contain @ and in .com

    email_address = get_email_address()
    #validtae phone number - must contain 10 digits 

    phone_number = get_phone_number()
    first_name = get_first_name(full_name) 
    print() 
    print(f"Hi {first_name}, thanks for creating an account.")  
    print(f"We will text your confirmation code to this number:{phone_number}.Have a great day")

    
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
        
def get_email_address():
    while True:
        email = input("Enter your email address:    ").strip()
        at_index = email.find("@")
        dotcom_index = email.find(".com" , at_index)
        if at_index == -1 or dotcom_index == -1: # if either are not found
            print("Please enter a valid email address.")
        else:
            return email
        
def get_phone_number():
    while True:
        phone_number = input("Enter youe phone number:    ")
        for char in " -().":
            phone_number = phone_number.replace(char, "") # remove all bad charcters/symbols
        if len(phone_number) != 10 or phone_number.isdigit() == False:
            print("Please enter a 10-digit phone numer.")
        else:
            # if is passes, format as we would want to have it stored
            phone_number = phone_number[0:3] + "." + phone_number[3:6] + "." + phone_number[6:]
            return phone_number

        
if __name__ == "__main__":
    main()
