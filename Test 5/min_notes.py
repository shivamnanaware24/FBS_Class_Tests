D = [2000, 500, 200, 100 , 50, 20, 10, 5]
amount = int(input("Enter your Amount: "))
count = 0
for i in D:
    notes = amount // i
    count = count + notes
    amount = amount % i
    
    if(notes > 0):
        print(i, "=", notes)
print("Total Notes: ", count)