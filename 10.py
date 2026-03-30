def calc_r(m):
    r = 0
    while (2**r) < (m + r + 1):
        r += 1
    return r

def encode(data):
    m = len(data)
    r = calc_r(m)
    n = m + r
    code = ['0'] * (n + 1)

    j = 0
    for i in range(1, n + 1):
        if i & (i - 1):   # not power of 2
            code[i] = data[j]
            j += 1

    for i in range(r):
        pos = 2**i
        p = 0
        for j in range(1, n + 1):
            if j & pos:
                p ^= int(code[j])
        code[pos] = str(p)

    return code[1:]


def decode(arr):
    n = len(arr)
    r = 0
    while (2**r) <= n:
        r += 1

    error = 0
    for i in range(r):
        pos = 2**i
        p = 0
        for j in range(1, n + 1):
            if j & pos:
                p ^= int(arr[j-1])
        if p:
            error += pos

    if error:
        print("Error at position:", error)
        arr[error-1] = '1' if arr[error-1]=='0' else '0'
        print("Corrected")

    return arr


# ---- MAIN ----
data = input("Enter data bits: ")

encoded = encode(data)
print("Encoded:", ''.join(encoded))

# introduce error (same as your example)
received = encoded.copy()
received[2] = '1' if received[2]=='0' else '0'

corrected = decode(received)
print("Corrected:", ''.join(corrected))