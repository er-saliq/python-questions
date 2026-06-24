def check_prime(n):
    if n < 2:
        return False
    is_prime = True

    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            is_prime = False

    return is_prime

print(check_prime(8))