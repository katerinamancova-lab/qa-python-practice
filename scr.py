def generate_email(name, domein):
    name = name.lower()
    name = name.replace(" ", ".")
    return name + "@" + domein
def is_strong_password(password):
    return len(password) > 6
   
    