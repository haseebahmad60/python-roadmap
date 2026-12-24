import hashlib
import secrets
import base64


def get_user_password():
    while True:
        print("="*50)
        print("    PASSWORD HASHING TOOL   ")
        print("="*50)
        password = input("Enter your password: ").strip()
        if validate_password(password):
            return password
        print("Password does not meet the criteria(cannot be empty)")

def validate_password(password):
    if not password:
        return False
    return True

def hash_password(password):
    data=password.encode("utf-8")      #converting string to bytes
    salt=generate_salt()
    salted_password=salt+data
    result=hashlib.sha256(salted_password).hexdigest()    #applying cryptographic 
    # hexdigest() -> gives output as a  hexadacemial readable format(0-9, a-f) string
    # digest() -> gives output as raw bytes

    return salt,result

def generate_salt():
    salt=secrets.token_bytes(16)  #generate 16 random bytes
    return salt
    

def encode_salt(salt):
    encoded_salt=base64.b64encode(salt)
    return encoded_salt

def display_results(salt,hashed):
    print("="*50)
    print("PASSWORD HASHING RESULTS")  
    print("="*50)
    print(f"Algorithm used: SHA-256")
    print(f"Salt: {encode_salt(salt).decode("utf-8")}")
    print(f"Hashed Password: {hashed}")
    print("="*50)

def main():
    password=get_user_password()
    salt,hashed_password=hash_password(password)
    display_results(salt,hashed_password)   

if __name__=="__main__":
    main()
    
    
    