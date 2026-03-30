bucket_size = int(input("Enter Bucket Size: "))
rate = int(input("Enter Token Rate: "))
n = int(input("Enter number of intervals: "))

tokens = 0

for i in range(n):
    print("\nTime", i+1)

    # generate tokens
    tokens = min(bucket_size, tokens + rate)
    print("Tokens available:", tokens)

    packet = int(input("Enter packet size: "))

    if packet <= tokens:
        tokens -= packet
        print("Packet sent")
    else:
        print("Packet dropped")

    print("Remaining tokens:", tokens)
    print("-"*30)