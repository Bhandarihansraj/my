bucket_size = int(input("Enter Bucket Size: "))
rate = int(input("Enter Output Rate: "))
n = int(input("Enter number of packets: "))

bucket = 0

for i in range(n):
    packet = int(input("Enter packet size: "))

    if bucket + packet <= bucket_size:
        bucket += packet
        print("Packet added, bucket =", bucket)
    else:
        print("Overflow! Packet dropped")

    sent = min(bucket, rate)
    bucket -= sent

    print("Transmitted:", sent)
    print("Remaining in bucket:", bucket)
    print("-"*30)