# Checksum

data = [10, 20, 30]

s = sum(data)
checksum = ~s

print("Data Blocks:", data)
print("Checksum:", checksum)

# Receiver side
if sum(data) + checksum == -1:
    print("No Error Detected")
else:
    print("Error Detected")