malware = ["virus", "trojan", "malware", "ransomware"]
phishing = ["urgent", "click here", "reset password"]

def scan_file(data):
    for m in malware:
        if m in data.lower():
            print("Malware Detected:", m)
            print("File Blocked")
            return
    print("File Safe")

def scan_email(data):
    for p in phishing:
        if p in data.lower():
            print("Phishing Detected:", p)
            print("Email Blocked")
            return
    print("Email Safe")

def check_login(attempts):
    if attempts > 3:
        print("Too many attempts → IP Blocked")
    else:
        print("Login Safe")


# main
file_data = input("Enter file content: ")
scan_file(file_data)

email_data = input("Enter email content: ")
scan_email(email_data)

n = int(input("Enter failed attempts: "))
check_login(n)