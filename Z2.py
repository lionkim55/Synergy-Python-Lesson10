# от 10 до -5 (включительно)
my_dict = {}

for i in range(10, -6, -1):
    my_dict[i] = i ** i

print("Получившийся словарь:")
print(my_dict)

for key, value in my_dict.items():
    print(f"{key}: {value}")