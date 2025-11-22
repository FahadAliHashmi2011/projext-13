import random
import string

def generate_strong_password(length=12):
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits

    all_characters = lowercase + uppercase + digits

    if length < 3:
        length = 3 

    password_list = [
        random.choice(lowercase),
        random.choice(uppercase),
        random.choice(digits)
    ]
    
    remaining_length = length - len(password_list)
    
    for _ in range(remaining_length):
        password_list.append(random.choice(all_characters))

    random.shuffle(password_list)

    password = "".join(password_list)
    
    return password

password_length = 15
new_password = generate_strong_password(password_length)

print(f"Generated Password (Length: {password_length}): {new_password}")