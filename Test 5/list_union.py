l1 = [1,2,3,4]
l2 = [3,4,5,6]
l3 = []
for i in l1:
    if(i not in l3):
        l3.append(i)
for i in l2:
    if(i not in l3):
        l3.append(i)
print("Union is: ", l3)