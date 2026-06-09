def pow(x, n):
    if n == 0:
        return 1
    if n > 0:
        return x * pow(x, n - 1)
    else:
        return 1 / pow(x, -n)

x = float(input("Введите x (x ≠ 0): "))
n = int(input("Введите n: "))
print(f"Результат pow(x, n): {pow(x, n)}")