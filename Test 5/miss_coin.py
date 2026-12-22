n = int(input("Enter no. of Cooins: "))
l = []
for i in range(n-1):
    num = int(input("Enter Coin No: "))
    l.append(num)
for i in l:
    c = 0
    for j in l:
        if(i == j):
            c = c + 1
    if(c % 2 != 0):
        print("Missing Coin: ", i)
        break