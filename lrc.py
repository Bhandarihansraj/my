# LRC (Column-wise XOR)

data = [
    [1, 0, 1, 0],
    [0, 1, 1, 0],
    [1, 1, 0, 1],
    [0, 0, 1, 1]
]

lrc = [0] * len(data[0])

for row in data:
    for i in range(len(row)):
        lrc[i] ^= row[i]

print("Data:")
for row in data:
    print(row)

print("LRC Bits:", lrc)
