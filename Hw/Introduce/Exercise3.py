sex = input("Пол (male/female): ")
age = int(input("Години: "))
weight = int(input("Тегло (кг): "))
lenght = int(input("Ръст (см): "))
level_treaning = int(input("Активност (1-ниска, 2-средна, 3-висока): "))
calories = int(input("Приети калори: : "))

bmr = 0

if sex == "male":
    bmr = 10 * weight + 6.25 * lenght - 5 * age + 5
else:
    bmr = 10 * weight + 6.25 * lenght - 5 * age - 161

if level_treaning == 1:
    bmr *= 1.2
elif level_treaning == 2:
    bmr *= 1.55
elif level_treaning == 3:
    bmr *= 1.9

print(f"Препоръчителни калории: {bmr}")

difference = abs(bmr - calories)

if calories < bmr:
    print(f"Приел си по-малко калории с: {difference:.2f}")
elif calories == bmr:
    print("Приел си толкова калории, колкото трябва")
else:
    print(f"Приел си повече калории с: {difference:.2f}")