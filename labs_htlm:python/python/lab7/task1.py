def f(x, n):
    if n == 0:
        return 1
    return (x ** n) / factorial(n)

def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

x = float(input("Введите x: "))
n = int(input("Введите n: "))
print(f"Результат f(x, n): {f(x, n)}")