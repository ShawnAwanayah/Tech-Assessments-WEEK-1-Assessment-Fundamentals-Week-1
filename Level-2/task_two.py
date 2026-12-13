
"""
Note: Do not add ANY variables to the global scope. This WILL break the tests.
The only variable you are allowed to use in the global scope is the basket below.
"""

basket = []


def add_to_basket(item: dict) -> list:
    """Adds an item to a shopping basket and returns the whole basket, 
    also counts the quantity of 1 product in the basket
    """
    if len(basket) == 0:
        item.update({"count": 1})
        basket.append(item)
    else:
        product_in_basket = False
        for product in basket:
            if item["name"] == product["name"] and item["price"] == product["price"]:
                product_in_basket = True
                matched_product = product
        if product_in_basket:
            basket.remove(matched_product)
            matched_product["count"] += 1
            basket.append(matched_product)
        else:
            item.update({"count": 1})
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
    for product in basket:
        if product["price"] == 0:
            receipt += f"{product['name']} - Free\n"
        else:
            receipt += f"{product['name']} x {product['count']} - £{(product['price'] * product['count']):.2f}\n"
            total += product['price'] * product['count']
    return f'{receipt[:-1]}\nTotal: £{total:.2f}'


