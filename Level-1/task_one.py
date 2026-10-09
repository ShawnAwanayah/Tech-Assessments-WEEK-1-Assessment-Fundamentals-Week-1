
"""
Note: Do not add ANY variables to the global scope. This WILL break the tests.
The only variable you are allowed to use in the global scope is the basket below.
"""

basket = []


def add_to_basket(item: dict) -> list:
    "Adds an item to a shopping basket and returns the whole basket"
    basket.append(item)
    return basket


def generate_receipt(basket: list) -> str:
    """
    Gives a receipt for the items in a basket with
    each item and price in a different line

    """
    receipt = ""
    if len(basket) == 0:
        return "Basket is empty"
    total = 0
    for item in basket:
        total += item["price"]
    basket.append({"name": "Total", "price": total})
    for product in basket:
        receipt += f"{product["name"]}"
        if product["name"] == "Total":
            receipt += f": £{product["price"]:.2f}\n"
        elif product["price"] == 0:
            receipt += f" - Free\n"
        else:
            receipt += f" - £{product["price"]:.2f}\n"
    receipt = receipt[:-1]
    return receipt


if __name__ == "__main__":
    add_to_basket({
        "name": "Bread",
        "price": 1.80
    })
    add_to_basket({
        "name": "Milk",
        "price": 0.80
    })
    add_to_basket({
        "name": "Butter",
        "price": 1.20
    })
    print(generate_receipt(basket))
