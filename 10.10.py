def print_numbers_in_range(a, b):
    """
    Prints numbers from a to b, consisting only of digits {1, 3, 4, 8, 9}.
    """
    if a > b:
        a, b = b, a

    allowed_digits = {'1', '3', '4', '8', '9'}

    for num in range(a, b + 1):
        if set(str(num)).issubset(allowed_digits):
            print(num)


if __name__ == "__main__":
    a,b = map(int, input().split())
    print_numbers_in_range(a,b)
