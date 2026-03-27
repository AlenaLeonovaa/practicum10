def simple(number):
    """ """
    if number < 2:
        return False

    for n in range(2, int(number ** 0.5) + 1):
        if number % n == 0:
            return False
    return True


if __name__ == "__main__":
    n_limit = int(input())
    for num in range(2, n_limit + 1):
        if simple(num):
            print(num, end=" ")
