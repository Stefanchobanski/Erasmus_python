price = int(input("Стойност на поръчката: "))
is_vip = input("VIP клиент (yes/no): ")
is_express = input("Експресна доставка (yes/no): ")
is_weekend = input("Уикенд (yes/no): ")

delivery_price = 0

if price < 100:
    if is_vip == "yes":
        delivery_price = 2
    else:
        delivery_price = 5

if is_express == "yes":
    delivery_price += 10
    if is_weekend == "yes":
        delivery_price += 3

all_sum = price + delivery_price

print(f"Цена за доставка {delivery_price:.2f}")
print(f"Крайна сума: {all_sum:.2f}")