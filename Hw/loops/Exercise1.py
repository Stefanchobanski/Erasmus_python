a = [3,1,4,1,5,9,2,6,5,3,5]

temp = []
for item in a:
    if item not in temp:
        temp.append(item)

print(temp)