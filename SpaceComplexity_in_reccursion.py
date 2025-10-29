def print_numbers(n):
    if n < 1:
        return
    print("codingal")
    print_numbers(n/2)
    n=n-1

print_numbers(8)