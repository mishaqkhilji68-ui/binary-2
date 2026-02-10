decimal=int(input("enter a decimal number"))
binary="" 
temp=decimal
while temp > 0:
    remainder=temp%2
    binary=str(remainder)+binary
    temp=temp//2
    print(f"the binary value of",decimal,"is:",binary)
