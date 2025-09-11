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


def decimal_to_binary(decimal):
    binary = ""
    while decimal > 0:
        binary = str(decimal % 2) + binary
        decimal = decimal // 2
    return binary

def test_decimal_to_binary():
    assert decimal_to_binary(10) == "1010", "decimal_to_binary should return '1010' for 10"
    print("decimal_to_binary() tests passed")


def decimal_to_hexadecimal(string):
    hexadecimal = ""
    while decimal > 0:
        hexadecimal = str(decimal % 16) + hexadecimal
        decimal = decimal // 16
    return hexadecimal
def test_decimal_to_hexadecimal():
    assert decimal_to_hexadecimal(241791) == "3B07F", "decimal_to_hexadecimal should return '3B07F' for 241791"
    print("decimal_to_hexadecimal() tests passed")

def binary_to_hexadecimal(binary):
    
if __name__ == "__main__":
    test_binary_to_decimal()
    test_hexadecimal_to_decimal()
    test_decimal_to_binary()