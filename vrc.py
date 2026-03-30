data = input("Enter binary data: ")

ones = data.count('1')

# even parity
parity = '0' if ones % 2 == 0 else '1'

tx = data + parity
print("Transmitted Data:", tx)

# receiver
if tx.count('1') % 2 == 0:
    print("No Error Detected")
else:
    print("Error Detected")