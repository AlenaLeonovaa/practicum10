def make_payment(Pay):
    """Processes a credit card payment"""
    min_payment = 20

    try:
        payment = float(Pay)
    except (ValueError, TypeError):
        print(" введите число ")
        return

    if payment < min_payment:
        print("повторить попытку")
        return


print("успешный платеж")

if __name__ == "__main__":
    make_payment(90)
