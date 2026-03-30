def bit_stuff(data):
    count = 0
    res = ""

    for bit in data:
        if bit == '1':
            count += 1
            res += bit
            if count == 5:
                res += '0'
                count = 0
        else:
            res += bit
            count = 0

    return res


data = input("Enter binary data: ")
print("Stuffed Data:", bit_stuff(data))