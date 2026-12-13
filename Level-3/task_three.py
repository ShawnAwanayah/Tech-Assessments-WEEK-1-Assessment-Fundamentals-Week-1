"""
Note: Do not add ANY variables to the global scope. This WILL break the tests.
"""


def generate_invoice(receipt_string: str) -> str:
    lines = receipt_string.split("\n")
    list_orders = 0
    receipt = f"VAT RECEIPT\n\n"
    total_vat = 0
    for line in lines:
        orders = ""
        order = line.split()
        if order[0] == "Total:":
            continue
        price_element = order[-1]
        cost_loc = price_element.find("£")
        costs = float(price_element[cost_loc+1:])

        reduced_costs = round(0.8 * costs, 2)
        list_orders += reduced_costs
        total_vat += round(0.2 * costs, 2)
        products = " ".join(order[:-1])

        orders += f"{products} £{reduced_costs:.2f}\n"
        receipt += orders
    if list_orders:
        receipt += '\n'
    receipt += f"Total: £{list_orders:.2f}\nVAT: £{total_vat:.2f}\nTotal inc VAT: £{list_orders+total_vat:.2f}"

    return receipt


