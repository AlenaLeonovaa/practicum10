def get_card_value():
    """
      Prompts the user for a card price and returns the total value with bonuses.
      """
    try:
        price = int(input("Введите стоимость карты \
        ($5, $10, $25, $50, $100): "))

        offers = {
            5: 0,
            10: 0,
            25: 3,
            50: 8,
            100: 20
        }

        if price in offers:
            total = price + offers[price]
            return f"${total}"
        else:
            return ("недопустимое значение стоимости")

    except ValueError:
        return "введите число"

if __name__ == "__main__":
    print(get_card_value())
