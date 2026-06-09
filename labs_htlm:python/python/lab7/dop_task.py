'''def find_numbers(limit):
    results = []
    for num in range(1, limit + 1):
        sum_of_digits = sum(int(d) for d in str(num))
        for power in range(2, 7):  # Проверяем степени до 6
            if sum_of_digits ** power == num:
                results.append(num)
                break
    return results

N = 10000
print(find_numbers(N))

def automorphic_numbers(n):
    results = []
    num = 1
    while len(results) < n:
        if str(num**2).endswith(str(num)):
            results.append(num)
        num += 1
    return results

N = 5
print(automorphic_numbers(N))

def pythagorean_triples(limit):
    results = []
    for a in range(1, limit):
        for b in range(a, limit):
            c = (a**2 + b**2)**0.5
            if c.is_integer():
                results.append((a, b, int(c)))
                if len(results) == limit:
                    return results

N = 5
print(pythagorean_triples(N))

def equals(N, S):
    return sum(map(int, str(N))) == S

print(equals(1234567, 28))
print(equals(10, 7))

def divisors_count(N):
    count = 0
    for i in range(2, N):
        if N % i == 0:
            count += 1
    return count
print(divisors_count(7))
print(divisors_count(10)) '''

def hanoi(n, src, dest, aux):
    if n == 0:
        return
    hanoi(n - 1, src, aux, dest)
    print(f"Переместите диск {n} со стержня {src} на стержень {dest}")
    hanoi(n - 1, aux, dest, src)
N = 3
hanoi(N, 'A', 'C', 'B')