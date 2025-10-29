def sum_numbers(n):
    if n <= 0:
        return 0
    return n + sum_numbers(n - 1)
print(sum_numbers(5))
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)
print(factorial(5))
def leniary(n):
    if n <= 0:
        return
    print("codingal")
    leniary(n - 1)
leniary(5)
def logarithmic(n):
    if n < 1:
        return
    print("codingal")
    logarithmic(n / 2)
logarithmic(16)
def constant(n):
    if n <= 0:
        return
    print("codingal")
    constant(n - 1)
constant(5)