def common_multiples(number1: int, number2: int, limit: int):
    """Prints in ascending order all the common
    multiples of number1 and number2,
  not exceeding the limit."""

    def LCD(number1: int, number2: int) -> int:
        """Returns the largest common divisor. """
        while number2:
            number1, number2 = number2, number1 % number2
        return number1

    lcd = LCD(number1, number2)
    scm = number1 * number2 // lcd

    multiple = scm
    while multiple <= limit:
        print(multiple)
        multiple += scm


if __name__ == "__main__":
    common_multiples(2, 3, 100)
