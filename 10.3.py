def discount(
        purchase_price: float,
        discount_card: bool,
        holiday: bool
) -> float:
    """Calculates the final cost of the
    item taking into account all discounts"""

    discount_percent = 0
    purchase_price = round(purchase_price, 2)

    if purchase_price > 30000:
        discount_percent += 10
    elif purchase_price > 20000:
        discount_percent += 7
    elif purchase_price > 15000:
        discount_percent += 5
    elif purchase_price > 5000:
        discount_percent += 3

    if discount_card:
        discount_percent += 5
    if holiday:
        discount_percent += 3

    if discount_percent > 15:
        discount_percent = 15

    result = purchase_price * (1 - discount_percent / 100)
    return round(result, 2)


if __name__ == "__main__":
    print(discount(25000, False, False))
    print(discount(3567977, True, False))
    print(discount(25000, True, True))
