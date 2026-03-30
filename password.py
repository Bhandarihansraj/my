import re
import hashlib

def check(p):
    if len(p) < 8: return False
    if not re.search("[A-Z]", p): return False
    if not re.search("[a-z]", p): return False
    if not re.search("[0-9]", p): return False
    if not re.search("[!@#$%^&*]", p): return False
    return True

def hash_pass(p):
    return hashlib.sha256(p.encode()).hexdigest()


# create password
pwd = input("Create Password: ")

if not check(pwd):
    print("Weak Password")
else:
    print("Strong Password")
    saved = hash_pass(pwd)

    # login
    login = input("Enter Password: ")

    if hash_pass(login) == saved:
        print("Access Granted")
    else:
        print("Access Denied")