def byte_stuff(data):
    FLAG = 'F'
    ESC = 'E'

    res = FLAG
    for ch in data:
        if ch == FLAG or ch == ESC:
            res += ESC
        res += ch
    res += FLAG

    return res


data = input("Enter data: ")
print("Stuffed Data:", byte_stuff(data))