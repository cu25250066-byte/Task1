import string
import secrets
def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(secrets.choice(characters) for i in range(length))
    return password
try:
    length = int(input("Enter a number: "))
    if(length<=0):
        print("Invalid Input")
    else:
        print("Generate Password: ",generate_password(length))
except:
    print("Invalid Input")

    