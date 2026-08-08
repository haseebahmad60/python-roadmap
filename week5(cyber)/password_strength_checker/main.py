

def get_user_password():
    while True:
        print("="*50)
        print("    PASSWORD STRENGTH CHECKER")
        print("="*50)
        password=input("Enter your password: ")
        if validate_password(password):
            return password
        print("Password does not meet the criteria(cannot be empty)")

def validate_password(password):
    if not password:
        return False
    return True

def check_length(password):
    length=len(password)
    if length>=12:
        return True
    else:
        return False
def check_lowercase(password):
   lowercase=any(c.islower() for c in password)
   if lowercase:
    return True
   else:
    return False
def check_uppercase(password):
   uppercase=any(c.isupper() for c in password)
   if uppercase:
    return True
   else:
    return False
def check_digit(password):
    digit=any(c.isdigit() for c in password)
    if digit:
        return True
    else:
        return False
def check_special(password):
    special=any(not c.isalnum() for c in password)
    if special:
        return True
    else:
        return False
   
def check_score(password):
    score=0
    if check_length(password):
        score+=1
    if check_lowercase(password):
        score+=1
    if check_uppercase(password):
        score+=1
    if check_digit(password):
        score+=1
    if check_special(password):
        score+=1
    return score
def get_strength(score):
    if score==5:

        return "Strong Password"
    elif score==4:
        return "Good Password"
    elif score==3:
        return "Medium Password"
    elif score==2:
        return "Weak Password"
    else:
        return "Very Weak Password"
    
    
def get_suggestion(password):
    suggestions=[]
    if not check_length(password):
        suggestions.append("Add more characters to the password")
    if not check_lowercase(password):
        suggestions.append("Add at least one lowercase letter")
    if not check_uppercase(password):
        suggestions.append("Add at least one uppercase letter")
    if not check_digit(password):
        suggestions.append("Add at least one digit")
    if not check_special(password):
        suggestions.append("Add at least one special character")
    if is_common_password(password):
        suggestions.append("Password is too common")
    return suggestions
   

def is_common_password(password):
    common_passwords=[
        "password",
        "password123",
        "12345678",
        "123456789",
        "1234567890",
        "12345678901",
        "qwerty",
        "nigger",
        "admin",
        "letmein",
    ]
    if password.lower() in common_passwords:
        return True
    else:
        return False

def main():
    password=get_user_password()
    
    # Calculate score and individual checks
    len_ok = check_length(password)
    lower_ok = check_lowercase(password)
    upper_ok = check_uppercase(password)
    digit_ok = check_digit(password)
    special_ok = check_special(password)
    
    score=check_score(password)
    strength=get_strength(score)
    suggestions=get_suggestion(password)
    
    print("="*50)
    print("PASSWORD STRENGTH CHECKER RESULTS")
    print("="*50)
    print(f"Length (>=12):      {'✅' if len_ok else '❌'}")
    print(f"Lowercase:          {'✅' if lower_ok else '❌'}")
    print(f"Uppercase:          {'✅' if upper_ok else '❌'}")
    print(f"Digit:              {'✅' if digit_ok else '❌'}")
    print(f"Special Character:  {'✅' if special_ok else '❌'}")
    print("-"*50)
    print(f"Score: {score}/5")
    print(f"Strength: {strength}")
    
    if suggestions:
        print("-"*50)
        print("Suggestions:")
        for suggestion in suggestions:
            print(f"- {suggestion}")
            
    if is_common_password(password):
        print("-"*50)
        print("⚠ WARNING: This password is extremely common and insecure!")
    print("="*50)

if __name__=="__main__":
   main()