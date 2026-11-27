
def convert_binary_to_octal(binary_str: str) -> str:
    if len(binary_str) == 0:
        raise ValueError("Binary string cannot be empty")

    decimal_val = 0

    # Step 1: Binary to Decimal
    for char in binary_str:
        if char not in "01":
            raise ValueError("Only 0 and 1 are allowed")

        decimal_val = decimal_val * 2 + int(char)

    # Step 2: Decimal to Octal
    octal_str = ""

    if decimal_val == 0:
        return "0"

    while decimal_val > 0:
        remainder = decimal_val % 8
        octal_str = str(remainder) + octal_str
        decimal_val = decimal_val // 8

    return octal_str


if __name__ == "__main__":
    try:
        binary_str = str(input("Enter a binary number: "))
        octal_val: str = convert_binary_to_octal(binary_str)
        print(octal_val)

    except ValueError as e:
        print(type(e).__name__)
        print(str(e))
