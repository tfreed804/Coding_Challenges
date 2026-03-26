#Challenge 1: Convert radians to degrees and degrees to radians
from math import pi
def rad_to_deg(rad_measure):
    return (rad_measure * 180) / pi

def deg_to_rad(deg_measure):
    return (deg_measure * pi) / 180

#Challenge 1 tests: successful
#print(rad_to_deg(1))
#print(deg_to_rad(1))

#Challenge 2: Sort a list
def sort_list(num_list, order=None):
    new_list = []
    if order == 'asc':
        new_list = sorted(num_list)
        return new_list
    elif order == 'desc':
        new_list = sorted(num_list, reverse=True)
        return new_list
    else:
        return num_list
    
#Challengs 2 tests: successful
#my_list = [3, 6, 2, 4, 8, 9]
#print(sort_list(my_list))
#print(sort_list(my_list, 'asc'))
#print(sort_list(my_list, 'desc'))

#Challenge 3: Convert a decimal number to binary
def decimal_to_binary(decimal):
    rounded_decimal = int(decimal)
    if rounded_decimal == 0:
        return '0'
    
    binary_str = ''

    while rounded_decimal > 0:
        remainder = rounded_decimal % 2
        binary_str = str(remainder) + binary_str
        rounded_decimal = rounded_decimal//2

    return binary_str

#Challenge 3 tests: successful
#print(decimal_to_binary(145.7))
#print(decimal_to_binary(543.2))
#print(decimal_to_binary(1004.1))

#Challenge 4: Count the vowels in a string
def count_vowels(string):
    count = 0

    for char in string:
        if char in ('a', 'e', 'i', 'o', 'u'):
            count += 1

    return count

#Challenge 4 tests: successful
#print(count_vowels('This is a test.'))
#print(count_vowels('This is a second test'))
#print(count_vowels('This is the thrid and final test'))

#Challenge 5: Hide a credit card number
def hide_credit_card_number(cc_num):
    cc_num_string = str(cc_num).strip().replace(' ', '')

    if len(cc_num_string) <= 4:
        return cc_num_string
    
    hidden_nums = '*' * (len(cc_num_string) - 4)
    return hidden_nums + cc_num_string[-4:]

#Challenge 5 tests: successful
#print(hide_credit_card_number('    12345678   910 111 21'))
#print(hide_credit_card_number(1234))
#print(hide_credit_card_number(876347382))

#Challenge 6: Are Xs equal to Os?
def compare_x_o(string):
    x_count = 0
    o_count = 0
    normalized_string = string.lower()

    for char in normalized_string:
        if char == 'x':
            x_count += 1
        elif char == 'o':
            o_count += 1

    if x_count == o_count:
        return True
    else:
        return False
    
#Challenge 6 tests: successful
#print(compare_x_o('xxxooo'))
#print(compare_x_o('1234x8943oo'))
#print(compare_x_o('123456789'))

#Challenge 7: Create a calculator function
def calculate(int_1, operation, int_2):
    if operation == '+':
        return int_1 + int_2
    elif operation == '-':
        return int_1 - int_2
    elif operation == '/':
        return int_1 / int_2
    elif operation == '*':
        return int_1 * int_2

#Challenge 7 tests: successful    
#print(calculate(2, '+', 4))
#print(calculate(2, '-', 4))
#print(calculate(2, '/', 4))
#print(calculate(2, '*', 4))

#Challenge 8: Give a discounted price
def calculate_discount(price, discount):
    discount_decimal = discount / 100
    discount_amount = price * discount_decimal
    final_price = price - discount_amount

    return int(final_price)

#Challenge 8 tests: successful
#print(calculate_discount(100, 20))
#print(calculate_discount(45, 30))
#print(calculate_discount(250, 10))

#Challenge 9: Just the numbers
def just_nums_list(start_list):
    nums_list = []

    for item in start_list:
        if isinstance(item, int):
            nums_list.append(item)

    return nums_list

#Challenge 9 tests: successful
#print(just_nums_list([1, 3, 5, 'a', 2]))
#print(just_nums_list(['a', 'b', 'c']))
#print(just_nums_list(['1', '2', '3', 4]))

#Challenge 10: Repeat the characters
def repeat_string_chars(string):
    doubled_string = ''

    for char in string:
        doubled_string += char
        doubled_string += char

    return doubled_string

#Challenge 10 tests: successful
#print(repeat_string_chars('1'))
#print(repeat_string_chars('1234'))
#print(repeat_string_chars('This is a test'))

#Challenge 11: Convert lowercase to uppercase
def lower_to_upper(string):
    return string.upper()

#Challenge 11 tests: successful
#print(lower_to_upper('this is a test'))
#print(lower_to_upper('ThIs iS A TeSt'))
#print(lower_to_upper('THIRD TEST'))

#Challenge 12: Add dots between string characters (non-space)
def add_dots(string):
    dot_string = ''
    for char in string:
        if char != ' ':
            dot_string += char
            dot_string += '.'
        else:
            dot_string += char

    return dot_string

#Challenge 12 tests: successful
#print(add_dots('test'))
#print(add_dots('this is a test'))
#print(add_dots('t h i s  i s  a  t e s t'))
