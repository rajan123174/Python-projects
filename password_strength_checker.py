import re

# password strngth check coditions->
'''min 8 charecters
   digits,
   uppercase
   lowercase,
   speacial charecter'''

def check_password_strength(password):
    if len(password) < 8: # legth of passwrd
        return "password must be ,atleast of 8 charecters."
    
    if not any(char.isdigit() for char in password):
        return "weak: password must have atleast one digit"
    
    if not any(char.isupper() for char in password):
        return "weak: password must have atleast one upper character."
    
    if not any(char.islower() for char in password):
        return "weak: password must have atleast one lower charcter"
    
    if not re.search(r'[!@#$%^&*(){},<>.?]',password):
        return "medium: passord must have atleast one special charecter"
    

    return "Strong: Your password is secured!"


def password_checker():

    while True:
        password = input("Enter you password here, for the validation (or type 'q' to quite) :")

        if password.lower() == 'q' :
            print('you quite')
            break

        result = check_password_strength(password)
        print(result)


# Run the password checker tool 

if __name__ == "__main__": # this is used to tell python start run from here
    password_checker()



    

    

