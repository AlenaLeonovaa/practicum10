def fibonacci(number: int) -> None:
    """Prints the first n numbers of the Fibonacci sequence"""
    a = 1
    b = 1

    for _ in range(number):
        print(a, end=' ')
        a, b = b, a + b
    print()


if __name__ == '__main__':
    fibonacci(10)
