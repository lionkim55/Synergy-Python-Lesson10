#Это желторотый питон по кличке "Каа". Возраст питомца: 19 лет. Имя владельца: Саша

pets = {}

pet_name = input("Введите имя питомца: ")
pet_type = input("Введите вид питомца: ")
pet_age = int(input("Введите возраст питомца: "))
owner_name = input("Введите имя владельца: ")

pets[pet_name] = {
    "Вид питомца": pet_type,
    "Возраст питомца": pet_age,
    "Имя владельца": owner_name
}

pet_info = pets[pet_name]

values = list(pet_info.values())

keys = list(pet_info.keys())

age = values[1]

if age % 10 == 1 and age % 100 != 11:
    years = "год"
elif age % 10 in [2, 3, 4] and age % 100 not in [12, 13, 14]:
    years = "года"
else:
    years = "лет"

print()
print(
    "Это",
    values[0].lower(),
    'по кличке "' + pet_name + '".',
    keys[1] + ":",
    values[1],
    years + ".",
    keys[2] + ":",
    values[2]
)

print()
print("Словарь pets:")
print(pets)