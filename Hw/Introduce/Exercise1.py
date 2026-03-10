count_apple = int(input("Enter count of apple: "))
count_bannana = int(input("Enter count of bannana: "))
count_sandwitch = int(input("Enter count of sandwitch: "))
count_pizza = int(input("Enter count of pizza: "))

sum = count_apple * 52 + count_bannana * 89 + count_sandwitch * 250 + count_pizza * 285

print(f"Общо: {sum} kcal")

if sum <= 2000:
    print("Нормален дневен прием")
else:
    print("Висок дневен прием")