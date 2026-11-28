def solution(input):
    # START: Write your code below

    product_name = input("Product Name: ")
    quantity = int(input("Quantity In Stock: "))
    price = float(input("Product Price: "))
    print(f"Inventory Summary\nProduct: {product_name}\nQuantity: {quantity}\nPrice: {price}")

    # END: Do not write below this line
    return locals()


# =====================================
# AUTOMATED TESTS - DO NOT MODIFY
# =====================================

import io
from contextlib import redirect_stdout

tests = [
    ("Wireless Mouse", "25", "19.99"),
    ("USB Cable", "100", "5.50"),
    ("Keyboard", "0", "45"),
    ("Notebook", "7", "0.75")
]

passed = 0

for i, (name, qty, cost) in enumerate(tests, 1):
    inputs = iter([name, qty, cost])
    output = io.StringIO()

    try:
        with redirect_stdout(output):
            scope = solution(lambda prompt="": next(inputs))

        expected = (
            f"Inventory Summary\n"
            f"Product: {name}\n"
            f"Quantity: {int(qty)}\n"
            f"Price: {float(cost)}"
        )

        assert type(scope.get("product_name")) is str, \
            "product_name must be a string"

        assert type(scope.get("quantity")) is int, \
            "quantity must be an integer"

        assert type(scope.get("price")) is float, \
            "price must be a float"

        assert scope["product_name"] == name, \
            "Incorrect product name"

        assert scope["quantity"] == int(qty), \
            "Incorrect quantity"

        assert scope["price"] == float(cost), \
            "Incorrect price"

        assert output.getvalue().rstrip("\n") == expected, \
            "Output does not match expected formatting"

        print(f"Test {i}: PASSED")
        passed += 1

    except Exception as e:
        print(f"Test {i}: FAILED")
        print(f"Reason: {type(e).__name__}: {e}")

print(f"\nResult: {passed}/{len(tests)} tests passed")

if passed == len(tests):
    print("Congratulations! Challenge completed!")
