def find_armstrong(n):
    sum = 0
    temp = n
    while temp > 0:
        digits = temp % 10
        sum = sum + digits ** 3
        temp = temp // 10

    if sum == n:
        print(f"{n} is an armstrong number")
    else:
        print(f"{n} is not an armstrong number")


find_armstrong(123)