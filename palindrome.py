def check_palindrome(str):
    if str == str[::-1]:
        print(f"{str} is a palindrome")
    else:
        print(f"{str} is not a palindrome")

check_palindrome("madam")