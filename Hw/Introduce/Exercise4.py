import math

a = int(input("a= "))
b = int(input("b= "))
c = int(input("c= "))

if(a):
    d = pow(b, 2) - 4 * a * c
    if d:
        if d > 0:
            x1 = (-b + math.sqrt(d)) / (2 * a)
            x2 = (-b - math.sqrt(d)) / (2 * a)
            print(d)
            print(x1)
            print(x2)       
        else:
            print("no real roots")
    else:
        print(-b/2*a)
else:
    print("special case")