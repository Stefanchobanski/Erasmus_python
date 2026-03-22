input = [1,2,3,4,5,6,7,8,9,10]

dictionary = {}

zero = []
one = []
two = []

for item in input:
    if(item % 3 == 0 ):
        zero.append(item)
    elif(item % 3 == 1):
        one.append(item)
    elif(item % 3 == 2):
        two.append(item)

print(zero)
print(one)
print(two)

dictionary = {
    0:zero,
    1:one,
    2:two
}

print(dictionary)