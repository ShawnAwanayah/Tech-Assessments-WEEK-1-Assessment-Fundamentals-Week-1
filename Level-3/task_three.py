"""
Note: Do not add ANY variables to the global scope. This WILL break the tests.
"""


def generate_invoice(receipt_string: str) -> str:
    lines = receipt_string.split("\n")
    orders = {}
    total_vat = 0
    for line in lines:
        order = line.split()
        price_element = order[-1]
        cost_loc = price_element.find("£")
        costs = float(price_element[cost_loc+1:])

        reduced_costs = 0.8 * costs
        total_vat += 0.2 * costs

        orders[order[1]] = reduced_costs

    receipt = f"VAT RECEIPT \n"

    for order in orders:
        receipt += f"{orders[order]}"
    receipt = receipt[:-1]

    receipt += f" Total VAT: £{total_vat}\n"
    return receipt


if __name__ == "__main__":
    receipt_string = """Bread x 2 - £3.60
Milk x 1 - £0.80
Butter x 1 - £1.20
Total: £5.60"""
    print(generate_invoice(receipt_string))
