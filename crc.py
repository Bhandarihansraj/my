def xor(a, b):
    return ''.join('0' if a[i]==b[i] else '1' for i in range(1, len(b)))

def crc(data, div):
    n = len(div)
    temp = data[:n]

    for i in range(n, len(data)):
        if temp[0] == '1':
            temp = xor(div, temp) + data[i]
        else:
            temp = xor('0'*n, temp) + data[i]

    if temp[0] == '1':
        temp = xor(div, temp)
    else:
        temp = xor('0'*n, temp)

    return temp


# ---- MAIN ----
data = input("Enter data bits: ")
div = input("Enter generator polynomial: ")

zeros = '0'*(len(div)-1)
rem = crc(data + zeros, div)

code = data + rem
print("CRC Bits:", rem)
print("Transmitted Data:", code)

# receiver check
check = crc(code, div)

if '1' in check:
    print("Error Detected")
else:
    print("No Error Detected")