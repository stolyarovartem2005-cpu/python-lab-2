import random

# =========================
# Завдання 1
# =========================
print("Завдання 1")
numbers = [random.randint(0, 100) for _ in range(10)]
print("Згенеровані числа:", numbers)

first_half = []
for n in numbers:
    if n <= 50:
        first_half.append(n)

print("Числа з першої половини інтервалу (<= 50):", first_half)
print()

# =========================
# Завдання 2
# =========================
print("Завдання 2")
sum_purchase = float(input("Введіть суму покупки (грн): "))

if sum_purchase > 1000:
    discount = 0.05
elif sum_purchase > 500:
    discount = 0.03
else:
    discount = 0

final_price = sum_purchase * (1 - discount)

print("Сума зі знижкою:", final_price)
print()

# =========================
# Завдання 3
# =========================
print("Завдання 3")
base = float(input("Введіть основу трикутника: "))
height = float(input("Введіть висоту трикутника: "))

area = base * height / 2
print("Площа трикутника:", area)

if int(area) % 2 == 0:
    print("Площа парна, результат:", area / 2)
else:
    print("Не можу ділити на 2!")
print()

# =========================
# Завдання 4
# =========================
print("Завдання 4")
A = int(input("Введіть A (A < B): "))
B = int(input("Введіть B: "))

sum_numbers = 0
for i in range(A, B + 1):
    sum_numbers += i

print("Сума чисел від A до B:", sum_numbers)
print()

# =========================
# Завдання 5
# =========================
print("Завдання 5")
A = int(input("Введіть A (A < B): "))
B = int(input("Введіть B: "))

sum_squares = 0
for i in range(A, B + 1):
    sum_squares += i ** 2

print("Сума квадратів чисел:", sum_squares)
print()

# =========================
# Завдання 6
# =========================
print("Завдання 6")
a = int(input("Введіть a: "))
b = int(input("Введіть b (b >= a): "))

total = 0
current = a
while current <= b:
    total += current
    current += 1

print("Сума чисел від a до b:", total)
print()

# =========================
# Завдання 7
# =========================
print("Завдання 7")
a = int(input("Введіть a (0 ≤ a ≤ 50): "))

sum_sq = 0
for i in range(a, 51):
    sum_sq += i ** 2

print("Сума квадратів від a до 50:", sum_sq)
print()

# =========================
# Завдання 8
# =========================
print("Завдання 8")
N = int(input("Введіть N (N > 1): "))

K = 0
while 5 ** K <= N:
    K += 1

print("Найменше K:", K)
print()

# =========================
# Завдання 9
# =========================
print("Завдання 9")
n = int(input("Введіть n: "))

for i in range(1, 1000):
    square = i ** 2
    if square > n:
        print("Перше число більше n:", square)
        break
print()

# =========================
# Завдання 10
# =========================
print("Завдання 10")
n = int(input("Введіть n: "))

i = 1
value = 1
while value <= n:
    i += 1
    value = i * i + 1

print("Перше число більше n:", value)
print()

# =========================
# Завдання 11
# =========================
print("Завдання 11")
D = int(input("Введіть день: "))
M = int(input("Введіть місяць: "))

if (M == 1 and D >= 20) or (M == 2 and D <= 18):
    sign = "Водолій"
elif (M == 2 and D >= 19) or (M == 3 and D <= 20):
    sign = "Риби"
elif (M == 3 and D >= 21) or (M == 4 and D <= 19):
    sign = "Овен"
elif (M == 4 and D >= 20) or (M == 5 and D <= 20):
    sign = "Телець"
elif (M == 5 and D >= 21) or (M == 6 and D <= 21):
    sign = "Близнюки"
elif (M == 6 and D >= 22) or (M == 7 and D <= 22):
    sign = "Рак"
elif (M == 7 and D >= 23) or (M == 8 and D <= 22):
    sign = "Лев"
elif (M == 8 and D >= 23) or (M == 9 and D <= 22):
    sign = "Діва"
elif (M == 9 and D >= 23) or (M == 10 and D <= 22):
    sign = "Терези"
elif (M == 10 and D >= 23) or (M == 11 and D <= 22):
    sign = "Скорпіон"
elif (M == 11 and D >= 23) or (M == 12 and D <= 21):
    sign = "Стрілець"
else:
    sign = "Козеріг"

print("Ваш знак зодіаку:", sign)
print()

# =========================
# Завдання 12
# =========================
print("Завдання 12")
unit = int(input("Введіть номер одиниці маси (1–5): "))
mass = float(input("Введіть масу тіла: "))

if unit == 1:
    kg = mass
elif unit == 2:
    kg = mass / 1_000_000
elif unit == 3:
    kg = mass / 1000
elif unit == 4:
    kg = mass * 1000
elif unit == 5:
    kg = mass * 100
else:
    kg = None

print("Маса тіла в кілограмах:", kg)
