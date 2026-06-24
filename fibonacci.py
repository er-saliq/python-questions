def print_fib(n):
    a, b = 0, 1
    print(a)
    print(b)
    for i in range(n):
        c = a + b
        a, b = b, c
        print(c)

print_fib(10)