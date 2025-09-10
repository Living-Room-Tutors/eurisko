def check_if_symettric(string):
    if type(string) != str:
            raise TypeError("argument must be a string")
    return string == string[::-1]


def convert_to_numbers(string):
    string = string.lower()
    output = []
    for char in string:
        if char == " ":
            output.append(0)
        elif char.isalpha() == True:
            output.append(ord(char) - ord('a') + 1)
    return output

def test_convert_to_numbers():
    str1 = "a cat"
    assert convert_to_numbers(str1) == [1, 0, 3, 1, 20], "convert_to_numbers should return [1, 0, 3, 1, 20] for 'a cat'"
    print("convert_to_numbers() tests passed")

def convert_to_letters(string): 
    output = ""
    for number in string:
        if number == 0:
            output += (" ")
        elif number > 0: 
            output += chr(number + ord('a') - 1)
    return output

def test_convert_to_letters():
    str1 = [1, 0, 3, 1, 20]
    assert convert_to_letters(str1) == "a cat", "convert_to_letters should return 'a cat' for [1, 0, 3, 1, 20]"
    print("convert_to_letters() tests passed")

            
def get_intersection(array1, array2):
    return list(set(array1) & set(array2))

def test_get_intersection():
    array1 = [1, 2, 3, 4, 5, 5]
    array2 = [4, 5, 6, 7, 8, 5]
    assert get_intersection(array1, array2) == [4, 5], "get_intersection should return [4, 5] for [1, 2, 3, 4, 5] and [4, 5, 6, 7, 8]"
    print("get_intersection() tests passed")

def count_characters(string):
    return {char: string.count(char) for char in string}

def test_count_characters():
    string = "hello"
    assert count_characters(string) == {'h': 1, 'e': 1, 'l': 2, 'o': 1}, "count_characters should return {'h': 1, 'e': 1, 'l': 2, 'o': 1} for 'hello'"
    print("count_characters() tests passed")

def is_prime(number):
    

def test_check_if_symettric():
    assert check_if_symettric("racecar") == True, "check_if_symettric should return True for 'racecar'"
    assert check_if_symettric("hello") == False, "check_if_symettric should return False for 'hello'"
    assert check_if_symettric("madam") == True, "check_if_symettric should return True for 'madam'"
    assert check_if_symettric("12321") == True, "check_if_symettric should return True for '12321'"
    assert check_if_symettric("123210") == False, "check_if_symettric should return False for '123210'"
    assert check_if_symettric("123210") == False, "check_if_symettric should return False for '123210'"
    print("check_if_symettric() tests passed")
    



if __name__ == "__main__":
    test_check_if_symettric()
    test_convert_to_numbers()
    test_convert_to_letters()
    test_get_intersection()
    test_count_characters()