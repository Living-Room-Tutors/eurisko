def binary_to_decimal(binary):
    decimal = 0
    for index, digit in enumerate(reversed(binary)):
        if digit == "1":
            decimal += 2 ** index
    return decimal

def test_binary_to_decimal():
    assert binary_to_decimal("1010") == 10, "binary_to_decimal should return 10 for '1010'"
    print("binary_to_decimal() tests passed")

def hexadecimal_to_decimal(hexadecimal):
    decimal = 0 
    for index, digit in enumerate(reversed(hexadecimal)):
        if digit.isdigit():
            decimal += 16 ** index * int(digit)
        else:
            decimal += 16 ** index * (ord(digit) - ord('A') + 10)
    return decimal

def test_hexadecimal_to_decimal():
    assert hexadecimal_to_decimal("3B07F") == 241791, "hexadecimal_to_decimal should return 241791 for '3B07F.'"
    print("hexadecimal_to_decimal() tests passed")


def test_decimal_to_binary():

if __name__ == "__main__":
    test_binary_to_decimal()
    test_hexadecimal_to_decimal()