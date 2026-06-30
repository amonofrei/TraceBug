EXERCISES = [
    {
        "name": "Conditionals 🔀",
        "description": "Practise debugging programs that use if statements, comparison operators, and Boolean logic.",
        "exercises": [
            {
                "exercise_number": 1,
                "title": "Check Passing Grade",
                "description": "This function should check whether a student has passed, but one boundary case is handled incorrectly.",
                "expected_behaviour": "The function should return True when the mark is 50 or above, and False otherwise.",
                "starter_code": """def has_passed(mark):
    if mark > 50:
        return True
    else:
        return False
""",
                "test_code": """assert has_passed(50) == True
assert has_passed(75) == True
assert has_passed(49) == False
""",
                "difficulty": "Easy",
                "hints": [
                    {"level": 1, "content": "Think about what should happen when the mark is exactly 50."},
                    {"level": 2, "content": "Look closely at the comparison operator in the if statement."},
                    {"level": 3, "content": "The condition should include 50, so >= is needed instead of >."}
                ]
            },
            {
                "exercise_number": 2,
                "title": "Weekend Discount",
                "description": "This function should decide whether a customer receives a discount, but the Boolean logic is too strict.",
                "expected_behaviour": "The function should return True if the customer is a student or if it is the weekend.",
                "starter_code": """def gets_discount(is_student, is_weekend):
    if is_student and is_weekend:
        return True
    else:
        return False
""",
                "test_code": """assert gets_discount(True, False) == True
assert gets_discount(False, True) == True
assert gets_discount(True, True) == True
assert gets_discount(False, False) == False
""",
                "difficulty": "Easy",
                "hints": [
                    {"level": 1, "content": "Think about whether both conditions need to be true at the same time."},
                    {"level": 2, "content": "Look at the Boolean operator used between is_student and is_weekend."},
                    {"level": 3, "content": "The function should use or instead of and."}
                ]
            },
            {
                "exercise_number": 3,
                "title": "Find the Larger Number",
                "description": "This function should return the larger of two numbers, but the comparison is reversed.",
                "expected_behaviour": "The function should return the larger value. If both values are equal, it should return either value.",
                "starter_code": """def larger_number(a, b):
    if a < b:
        return a
    else:
        return b
""",
                "test_code": """assert larger_number(10, 3) == 10
assert larger_number(4, 8) == 8
assert larger_number(5, 5) == 5
""",
                "difficulty": "Easy",
                "hints": [
                    {"level": 1, "content": "Think about which value should be returned when a is smaller than b."},
                    {"level": 2, "content": "Look at the return statements inside the if and else branches."},
                    {"level": 3, "content": "The function currently returns the smaller value instead of the larger one."}
                ]
            },
            {
                "exercise_number": 4,
                "title": "Temperature Warning",
                "description": "This function should describe the temperature, but one of the condition boundaries is incorrect.",
                "expected_behaviour": "The function should return 'cold' for temperatures below 10, 'warm' for 10 to 24, and 'hot' for 25 or above.",
                "starter_code": """def temperature_warning(temp):
    if temp < 10:
        return "cold"
    elif temp > 25:
        return "hot"
    else:
        return "warm"
""",
                "test_code": """assert temperature_warning(5) == "cold"
assert temperature_warning(10) == "warm"
assert temperature_warning(24) == "warm"
assert temperature_warning(25) == "hot"
assert temperature_warning(30) == "hot"
""",
                "difficulty": "Easy",
                "hints": [
                    {"level": 1, "content": "Think about what should happen at exactly 25 degrees."},
                    {"level": 2, "content": "Look closely at the comparison used in the elif condition."},
                    {"level": 3, "content": "The hot condition should include 25, so >= should be used instead of >."}
                ]
            },
            {
                "exercise_number": 5,
                "title": "Check Even Number",
                "description": "This function should check whether a number is even, but the condition checks the wrong remainder.",
                "expected_behaviour": "The function should return True when the number is even, and False when it is odd.",
                "starter_code": """def is_even(number):
    if number % 2 == 1:
        return True
    else:
        return False
""",
                "test_code": """assert is_even(2) == True
assert is_even(7) == False
assert is_even(0) == True
assert is_even(12) == True
""",
                "difficulty": "Easy",
                "hints": [
                    {"level": 1, "content": "Think about the remainder produced by an even number when divided by 2."},
                    {"level": 2, "content": "Look at the condition using number % 2."},
                    {"level": 3, "content": "An even number has a remainder of 0, not 1."}
                ]
            }
        ]
    },
    {
        "name": "Loops 🔁",
        "description": "Practise debugging programs that use for loops, while loops, counters, and repeated logic.",
        "exercises": [
            {
                "exercise_number": 1,
                "title": "Sum Numbers in a List",
                "description": "This function should calculate the total of all numbers in a list, but the loop goes too far.",
                "expected_behaviour": "The function should return the sum of all numbers in the list.",
                "starter_code": """def calculate_total(numbers):
    total = 0

    for i in range(len(numbers) + 1):
        total = total + numbers[i]

    return total
""",
                "test_code": """assert calculate_total([1, 2, 3]) == 6
assert calculate_total([5, 5, 5]) == 15
assert calculate_total([]) == 0
""",
                "difficulty": "Easy",
                "hints": [
                    {"level": 1, "content": "Think about what values the loop variable takes."},
                    {"level": 2, "content": "Look closely at the range used in the for loop."},
                    {"level": 3, "content": "The loop goes one step too far and tries to access an index that does not exist."}
                ]
            },
            {
                "exercise_number": 2,
                "title": "Count Positive Numbers",
                "description": "This function should count only positive numbers, but it also counts zero.",
                "expected_behaviour": "The function should return how many numbers in the list are greater than zero.",
                "starter_code": """def count_positive(numbers):
    count = 0

    for number in numbers:
        if number >= 0:
            count = count + 1

    return count
""",
                "test_code": """assert count_positive([1, -2, 3, 0]) == 2
assert count_positive([-1, -5, 10]) == 1
assert count_positive([0, 0, 0]) == 0
""",
                "difficulty": "Easy",
                "hints": [
                    {"level": 1, "content": "Think about whether zero is positive."},
                    {"level": 2, "content": "Look at the comparison used inside the if statement."},
                    {"level": 3, "content": "The condition should use > 0 instead of >= 0."}
                ]
            },
            {
                "exercise_number": 3,
                "title": "Find the First Even Number",
                "description": "This function should return the first even number in a list, but it stops too early.",
                "expected_behaviour": "The function should return the first even number, or None if there are no even numbers.",
                "starter_code": """def first_even(numbers):
    for number in numbers:
        if number % 2 == 0:
            return number
        else:
            return None
""",
                "test_code": """assert first_even([1, 3, 4, 6]) == 4
assert first_even([7, 9, 10]) == 10
assert first_even([1, 3, 5]) == None
""",
                "difficulty": "Medium",
                "hints": [
                    {"level": 1, "content": "Think about what happens after the function checks only the first number."},
                    {"level": 2, "content": "Look at where return None is placed."},
                    {"level": 3, "content": "return None should happen after the loop has checked all numbers, not inside the loop."}
                ]
            },
            {
                "exercise_number": 4,
                "title": "Countdown",
                "description": "This function should create a countdown list, but the loop misses the final value.",
                "expected_behaviour": "The function should return a list counting down from n to 1.",
                "starter_code": """def countdown(n):
    result = []

    while n > 1:
        result.append(n)
        n = n - 1

    return result
""",
                "test_code": """assert countdown(5) == [5, 4, 3, 2, 1]
assert countdown(1) == [1]
assert countdown(3) == [3, 2, 1]
""",
                "difficulty": "Easy",
                "hints": [
                    {"level": 1, "content": "Think about whether the number 1 should be included."},
                    {"level": 2, "content": "Look closely at the while loop condition."},
                    {"level": 3, "content": "The loop should continue while n is greater than or equal to 1."}
                ]
            },
            {
                "exercise_number": 5,
                "title": "Calculate Factorial",
                "description": "This function should calculate a factorial, but the starting value causes the result to always be zero.",
                "expected_behaviour": "The function should return the factorial of n.",
                "starter_code": """def factorial(n):
    result = 0

    for number in range(1, n + 1):
        result = result * number

    return result
""",
                "test_code": """assert factorial(3) == 6
assert factorial(5) == 120
assert factorial(1) == 1
""",
                "difficulty": "Medium",
                "hints": [
                    {"level": 1, "content": "Think about what happens when you multiply any number by zero."},
                    {"level": 2, "content": "Look at the initial value of result before the loop starts."},
                    {"level": 3, "content": "The result should start at 1, not 0."}
                ]
            }
        ]
    },
    {
        "name": "Functions 🧩",
        "description": "Practise debugging programs that use function definitions, parameters, return values, and calculations.",
        "exercises": [
            {
                "exercise_number": 1,
                "title": "Return the Sum",
                "description": "This function should return the sum of two numbers, but it prints the result instead.",
                "expected_behaviour": "The function should return the sum of a and b.",
                "starter_code": """def add_numbers(a, b):
    print(a + b)
""",
                "test_code": """assert add_numbers(2, 3) == 5
assert add_numbers(-1, 4) == 3
assert add_numbers(0, 0) == 0
""",
                "difficulty": "Easy",
                "hints": [
                    {"level": 1, "content": "Think about the difference between displaying a value and sending a value back from a function."},
                    {"level": 2, "content": "Look at whether the function uses print or return."},
                    {"level": 3, "content": "The function should return a + b instead of printing it."}
                ]
            },
            {
                "exercise_number": 2,
                "title": "Rectangle Area",
                "description": "This function should calculate the area of a rectangle, but it uses the wrong operation.",
                "expected_behaviour": "The function should return width multiplied by height.",
                "starter_code": """def rectangle_area(width, height):
    return width + height
""",
                "test_code": """assert rectangle_area(4, 5) == 20
assert rectangle_area(10, 2) == 20
assert rectangle_area(3, 3) == 9
""",
                "difficulty": "Easy",
                "hints": [
                    {"level": 1, "content": "Think about the formula for the area of a rectangle."},
                    {"level": 2, "content": "Look at the operator used in the return statement."},
                    {"level": 3, "content": "Area should use multiplication, not addition."}
                ]
            },
            {
                "exercise_number": 3,
                "title": "Greeting Message",
                "description": "This function should include the user's name in a greeting, but it returns a fixed string.",
                "expected_behaviour": "The function should return a greeting containing the name passed as a parameter.",
                "starter_code": """def make_greeting(name):
    return "Hello, name!"
""",
                "test_code": """assert make_greeting("Ana") == "Hello, Ana!"
assert make_greeting("Sam") == "Hello, Sam!"
""",
                "difficulty": "Easy",
                "hints": [
                    {"level": 1, "content": "Think about whether the function is using the value stored in the name parameter."},
                    {"level": 2, "content": "Look at the string being returned."},
                    {"level": 3, "content": "The function currently returns the word 'name' instead of the variable name."}
                ]
            },
            {
                "exercise_number": 4,
                "title": "Calculate Average",
                "description": "This function should calculate the average of a list, but it divides by the wrong number.",
                "expected_behaviour": "The function should return the sum of the numbers divided by how many numbers there are.",
                "starter_code": """def calculate_average(numbers):
    total = sum(numbers)
    return total / 2
""",
                "test_code": """assert calculate_average([2, 4, 6]) == 4
assert calculate_average([10, 20]) == 15
assert calculate_average([5]) == 5
""",
                "difficulty": "Medium",
                "hints": [
                    {"level": 1, "content": "Think about what number the total should be divided by."},
                    {"level": 2, "content": "Look at the denominator in the return statement."},
                    {"level": 3, "content": "The function should divide by len(numbers), not always by 2."}
                ]
            },
            {
                "exercise_number": 5,
                "title": "Convert Celsius to Fahrenheit",
                "description": "This function should convert Celsius to Fahrenheit, but the formula is incomplete.",
                "expected_behaviour": "The function should convert Celsius using the formula Fahrenheit = Celsius * 9 / 5 + 32.",
                "starter_code": """def celsius_to_fahrenheit(celsius):
    return celsius + 32
""",
                "test_code": """assert celsius_to_fahrenheit(0) == 32
assert celsius_to_fahrenheit(100) == 212
assert celsius_to_fahrenheit(20) == 68
""",
                "difficulty": "Medium",
                "hints": [
                    {"level": 1, "content": "Think about the full formula for converting Celsius to Fahrenheit."},
                    {"level": 2, "content": "Look at whether the Celsius value is being multiplied before adding 32."},
                    {"level": 3, "content": "The function should calculate celsius * 9 / 5 + 32."}
                ]
            }
        ]
    },
    {
        "name": "Lists 📋",
        "description": "Practise debugging programs that use lists, indexes, slicing, and list methods.",
        "exercises": [
            {
                "exercise_number": 1,
                "title": "Get the Last Item",
                "description": "This function should return the last item from a list, but the index is incorrect.",
                "expected_behaviour": "The function should return the final item in the list.",
                "starter_code": """def get_last_item(items):
    return items[len(items)]
""",
                "test_code": """assert get_last_item(["a", "b", "c"]) == "c"
assert get_last_item([10, 20, 30]) == 30
""",
                "difficulty": "Easy",
                "hints": [
                    {"level": 1, "content": "Think about how list indexes start in Python."},
                    {"level": 2, "content": "Compare the length of the list with the index of the final element."},
                    {"level": 3, "content": "The last item is at index len(items) - 1, not len(items)."}
                ]
            },
            {
                "exercise_number": 2,
                "title": "Add Item to List",
                "description": "This function should add an item to a list and return the updated list, but it returns the result of append.",
                "expected_behaviour": "The function should return the list after the new item has been added.",
                "starter_code": """def add_item(items, item):
    return items.append(item)
""",
                "test_code": """shopping = ["milk", "bread"]
assert add_item(shopping, "eggs") == ["milk", "bread", "eggs"]

numbers = [1, 2]
assert add_item(numbers, 3) == [1, 2, 3]
""",
                "difficulty": "Medium",
                "hints": [
                    {"level": 1, "content": "Think about what the append method returns."},
                    {"level": 2, "content": "Look at the return statement and the use of items.append(item)."},
                    {"level": 3, "content": "append changes the list in place and returns None, so the list should be returned after appending."}
                ]
            },
            {
                "exercise_number": 3,
                "title": "Remove the First Item",
                "description": "This function should remove the first item from a list, but it removes the wrong part of the list.",
                "expected_behaviour": "The function should return a new list without the first item.",
                "starter_code": """def remove_first(items):
    return items[:-1]
""",
                "test_code": """assert remove_first([1, 2, 3]) == [2, 3]
assert remove_first(["a", "b", "c"]) == ["b", "c"]
assert remove_first([10]) == []
""",
                "difficulty": "Easy",
                "hints": [
                    {"level": 1, "content": "Think about whether the current slice removes the first or last item."},
                    {"level": 2, "content": "Look at the slice used in the return statement."},
                    {"level": 3, "content": "items[1:] returns the list without the first item."}
                ]
            },
            {
                "exercise_number": 4,
                "title": "Find the Maximum Value",
                "description": "This function should find the largest value in a list, but it fails when all values are negative.",
                "expected_behaviour": "The function should return the largest number in the list.",
                "starter_code": """def find_maximum(numbers):
    maximum = 0

    for number in numbers:
        if number > maximum:
            maximum = number

    return maximum
""",
                "test_code": """assert find_maximum([1, 5, 3]) == 5
assert find_maximum([-10, -3, -7]) == -3
assert find_maximum([0, -1, -2]) == 0
""",
                "difficulty": "Medium",
                "hints": [
                    {"level": 1, "content": "Think about what happens if every number is below zero."},
                    {"level": 2, "content": "Look at the initial value assigned to maximum."},
                    {"level": 3, "content": "maximum should start as the first item in the list, not always 0."}
                ]
            },
            {
                "exercise_number": 5,
                "title": "Reverse a List",
                "description": "This function should return a reversed list, but the loop starts at an invalid index.",
                "expected_behaviour": "The function should return the items in reverse order.",
                "starter_code": """def reverse_list(items):
    reversed_items = []

    for i in range(len(items), -1, -1):
        reversed_items.append(items[i])

    return reversed_items
""",
                "test_code": """assert reverse_list([1, 2, 3]) == [3, 2, 1]
assert reverse_list(["a", "b"]) == ["b", "a"]
assert reverse_list([]) == []
""",
                "difficulty": "Medium",
                "hints": [
                    {"level": 1, "content": "Think about the highest valid index in a list."},
                    {"level": 2, "content": "Look at the starting value used in the range function."},
                    {"level": 3, "content": "The first index should be len(items) - 1, because len(items) is outside the list."}
                ]
            }
        ]
    },
    {
        "name": "Dictionaries 🔑",
        "description": "Practise debugging programs that use dictionary keys, values, updates, and lookups.",
        "exercises": [
            {
                "exercise_number": 1,
                "title": "Get Student Mark",
                "description": "This function should return a student's mark from a dictionary, but it uses the wrong key.",
                "expected_behaviour": "The function should return the value stored under the 'mark' key.",
                "starter_code": """def get_student_mark(student):
    return student["score"]
""",
                "test_code": """assert get_student_mark({"name": "Ana", "mark": 75}) == 75
assert get_student_mark({"name": "Sam", "mark": 60}) == 60
""",
                "difficulty": "Easy",
                "hints": [
                    {"level": 1, "content": "Think about which key actually exists in the dictionary."},
                    {"level": 2, "content": "Compare the key used in the function with the keys used in the test data."},
                    {"level": 3, "content": "The dictionary uses the key 'mark', not 'score'."}
                ]
            },
            {
                "exercise_number": 2,
                "title": "Count Word Frequencies",
                "description": "This function should count how many times each word appears, but repeated words are not counted correctly.",
                "expected_behaviour": "The function should return a dictionary where each word maps to its frequency.",
                "starter_code": """def count_words(words):
    counts = {}

    for word in words:
        counts[word] = 1

    return counts
""",
                "test_code": """assert count_words(["cat", "dog", "cat"]) == {"cat": 2, "dog": 1}
assert count_words(["a", "a", "a"]) == {"a": 3}
assert count_words([]) == {}
""",
                "difficulty": "Medium",
                "hints": [
                    {"level": 1, "content": "Think about what should happen when a word has already been seen before."},
                    {"level": 2, "content": "Look at the line that assigns counts[word]."},
                    {"level": 3, "content": "The code should increase the existing count instead of resetting it to 1 every time."}
                ]
            },
            {
                "exercise_number": 3,
                "title": "Update Stock Quantity",
                "description": "This function should increase the stock quantity for an item, but it replaces the quantity instead.",
                "expected_behaviour": "The function should add the new quantity to the existing stock value.",
                "starter_code": """def update_stock(stock, item, quantity):
    stock[item] = quantity
    return stock
""",
                "test_code": """assert update_stock({"apples": 10}, "apples", 5) == {"apples": 15}
assert update_stock({"pens": 3}, "pens", 2) == {"pens": 5}
""",
                "difficulty": "Easy",
                "hints": [
                    {"level": 1, "content": "Think about whether the existing value should be kept."},
                    {"level": 2, "content": "Look at the assignment to stock[item]."},
                    {"level": 3, "content": "The new quantity should be added to stock[item], not replace it."}
                ]
            },
            {
                "exercise_number": 4,
                "title": "Get All Product Names",
                "description": "This function should return product names from a dictionary, but it returns the dictionary keys instead.",
                "expected_behaviour": "The function should return a list of product name values.",
                "starter_code": """def get_product_names(products):
    names = []

    for product_id in products:
        names.append(product_id)

    return names
""",
                "test_code": """products = {
    1: "Laptop",
    2: "Mouse",
    3: "Keyboard"
}
assert get_product_names(products) == ["Laptop", "Mouse", "Keyboard"]
""",
                "difficulty": "Medium",
                "hints": [
                    {"level": 1, "content": "Think about whether the loop is collecting keys or values."},
                    {"level": 2, "content": "Look at what is being appended to the names list."},
                    {"level": 3, "content": "The function should append products[product_id], or loop through products.values()."}
                ]
            },
            {
                "exercise_number": 5,
                "title": "Merge Score Dictionaries",
                "description": "This function should merge two score dictionaries, but it overwrites existing scores instead of adding them.",
                "expected_behaviour": "The function should combine scores. If a name appears in both dictionaries, the scores should be added together.",
                "starter_code": """def merge_scores(scores_a, scores_b):
    merged = scores_a.copy()

    for name, score in scores_b.items():
        merged[name] = score

    return merged
""",
                "test_code": """assert merge_scores({"Ana": 5}, {"Ana": 3}) == {"Ana": 8}
assert merge_scores({"Ana": 5}, {"Sam": 4}) == {"Ana": 5, "Sam": 4}
assert merge_scores({"A": 1, "B": 2}, {"B": 3}) == {"A": 1, "B": 5}
""",
                "difficulty": "Medium",
                "hints": [
                    {"level": 1, "content": "Think about what should happen when the same key appears in both dictionaries."},
                    {"level": 2, "content": "Look at the assignment inside the loop."},
                    {"level": 3, "content": "If the name already exists, the new score should be added to the existing score."}
                ]
            }
        ]
    },
    {
        "name": "String Manipulation ✏️",
        "description": "Practise debugging programs that use strings, indexing, methods, and text processing.",
        "exercises": [
            {
                "exercise_number": 1,
                "title": "Count Vowels",
                "description": "This function should count vowels in a string, but it ignores uppercase vowels.",
                "expected_behaviour": "The function should count both lowercase and uppercase vowels.",
                "starter_code": """def count_vowels(text):
    count = 0
    vowels = "aeiou"

    for character in text:
        if character in vowels:
            count = count + 1

    return count
""",
                "test_code": """assert count_vowels("hello") == 2
assert count_vowels("Ana") == 2
assert count_vowels("PYTHON") == 1
""",
                "difficulty": "Easy",
                "hints": [
                    {"level": 1, "content": "Think about whether uppercase and lowercase letters are treated the same in Python."},
                    {"level": 2, "content": "Look at the vowels string and the character comparison."},
                    {"level": 3, "content": "The function should either include uppercase vowels or convert each character to lowercase before checking."}
                ]
            },
            {
                "exercise_number": 2,
                "title": "Reverse Text",
                "description": "This function should reverse a string, but the slice direction is wrong.",
                "expected_behaviour": "The function should return the text in reverse order.",
                "starter_code": """def reverse_text(text):
    return text[::1]
""",
                "test_code": """assert reverse_text("abc") == "cba"
assert reverse_text("Code") == "edoC"
assert reverse_text("") == ""
""",
                "difficulty": "Easy",
                "hints": [
                    {"level": 1, "content": "Think about what step value is needed to move backwards through a string."},
                    {"level": 2, "content": "Look at the slice used in the return statement."},
                    {"level": 3, "content": "A step of -1 reverses the string."}
                ]
            },
            {
                "exercise_number": 3,
                "title": "Check Palindrome",
                "description": "This function should check whether text is a palindrome, but it is case-sensitive.",
                "expected_behaviour": "The function should return True if the text reads the same forwards and backwards, ignoring case.",
                "starter_code": """def is_palindrome(text):
    return text == text[::-1]
""",
                "test_code": """assert is_palindrome("level") == True
assert is_palindrome("Level") == True
assert is_palindrome("python") == False
""",
                "difficulty": "Medium",
                "hints": [
                    {"level": 1, "content": "Think about whether uppercase and lowercase letters are equal in Python."},
                    {"level": 2, "content": "Look at whether the text is normalised before it is compared."},
                    {"level": 3, "content": "Convert the text to lowercase before comparing it with its reverse."}
                ]
            },
            {
                "exercise_number": 4,
                "title": "Capitalise First Letter",
                "description": "This function should capitalise only the first letter, but it changes the whole string.",
                "expected_behaviour": "The function should return the text with only the first character changed to uppercase.",
                "starter_code": """def capitalise_first(text):
    return text.upper()
""",
                "test_code": """assert capitalise_first("python") == "Python"
assert capitalise_first("codeGuide") == "CodeGuide"
assert capitalise_first("a") == "A"
""",
                "difficulty": "Medium",
                "hints": [
                    {"level": 1, "content": "Think about whether the whole string or only the first character should change."},
                    {"level": 2, "content": "Look at the string method used in the return statement."},
                    {"level": 3, "content": "Use the uppercase version of the first character and join it with the rest of the string."}
                ]
            },
            {
                "exercise_number": 5,
                "title": "Count Words",
                "description": "This function should count words in a sentence, but it struggles with extra spaces.",
                "expected_behaviour": "The function should return the number of words in the text, ignoring extra spaces.",
                "starter_code": """def count_words_in_text(text):
    words = text.split(" ")
    return len(words)
""",
                "test_code": """assert count_words_in_text("hello world") == 2
assert count_words_in_text("Python   is fun") == 3
assert count_words_in_text("  one word  ") == 2
""",
                "difficulty": "Medium",
                "hints": [
                    {"level": 1, "content": "Think about what happens when there are multiple spaces between words."},
                    {"level": 2, "content": "Look at the argument passed to split."},
                    {"level": 3, "content": "Calling split() without an argument handles extra spaces more safely than split(' ')."}
                ]
            }
        ]
    }
]
