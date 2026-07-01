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
            },
{
    "exercise_number": 6,
    "title": "Check Age Group",
    "description": "This function should classify a person as a child, teenager, or adult, but one boundary is incorrect.",
    "expected_behaviour": "The function should return 'child' for ages under 13, 'teenager' for ages 13 to 17, and 'adult' for ages 18 or above.",
    "starter_code": """def age_group(age):
    if age < 13:
        return "child"
    elif age <= 18:
        return "teenager"
    else:
        return "adult"
""",
    "test_code": """assert age_group(10) == "child"
assert age_group(13) == "teenager"
assert age_group(17) == "teenager"
assert age_group(18) == "adult"
assert age_group(25) == "adult"
""",
    "difficulty": "Medium",
    "hints": [
        {"level": 1, "content": "Think about what should happen when the age is exactly 18."},
        {"level": 2, "content": "Look closely at the teenager condition."},
        {"level": 3, "content": "The teenager condition should stop at 17, so age < 18 would work better."}
    ]
},
{
    "exercise_number": 7,
    "title": "Valid Login",
    "description": "This function should check whether both the username and password are correct, but the logic is too loose.",
    "expected_behaviour": "The function should return True only when both the username and password are correct.",
    "starter_code": """def valid_login(username, password):
    if username == "admin" or password == "secret":
        return True
    else:
        return False
""",
    "test_code": """assert valid_login("admin", "secret") == True
assert valid_login("admin", "wrong") == False
assert valid_login("guest", "secret") == False
assert valid_login("guest", "wrong") == False
""",
    "difficulty": "Medium",
    "hints": [
        {"level": 1, "content": "Think about whether one correct value should be enough to log in."},
        {"level": 2, "content": "Look at the Boolean operator between the two checks."},
        {"level": 3, "content": "Both conditions need to be true, so and should be used instead of or."}
    ]
},
{
    "exercise_number": 8,
    "title": "Calculate Delivery Cost",
    "description": "This function should calculate delivery cost based on order value, but the conditions are in the wrong order.",
    "expected_behaviour": "The function should return 0 for orders of 50 or more, 3 for orders of 20 or more, and 5 otherwise.",
    "starter_code": """def delivery_cost(order_total):
    if order_total >= 20:
        return 3
    elif order_total >= 50:
        return 0
    else:
        return 5
""",
    "test_code": """assert delivery_cost(10) == 5
assert delivery_cost(20) == 3
assert delivery_cost(49) == 3
assert delivery_cost(50) == 0
assert delivery_cost(100) == 0
""",
    "difficulty": "Medium",
    "hints": [
        {"level": 1, "content": "Think about which condition should be checked first."},
        {"level": 2, "content": "Look at what happens when order_total is 50 or above."},
        {"level": 3, "content": "The >= 50 condition should be checked before the >= 20 condition."}
    ]
},
{
    "exercise_number": 9,
    "title": "Exam Result Classification",
    "description": "This function should classify an exam result, but one range overlaps incorrectly.",
    "expected_behaviour": "The function should return 'fail' for marks below 50, 'pass' for 50 to 69, and 'excellent' for 70 or above.",
    "starter_code": """def exam_result(mark):
    if mark < 50:
        return "fail"
    elif mark <= 70:
        return "pass"
    else:
        return "excellent"
""",
    "test_code": """assert exam_result(30) == "fail"
assert exam_result(50) == "pass"
assert exam_result(69) == "pass"
assert exam_result(70) == "excellent"
assert exam_result(90) == "excellent"
""",
    "difficulty": "Hard",
    "hints": [
        {"level": 1, "content": "Think carefully about what should happen at exactly 70."},
        {"level": 2, "content": "Look at the upper boundary for the pass condition."},
        {"level": 3, "content": "The pass condition should not include 70."}
    ]
},
{
    "exercise_number": 10,
    "title": "Can Access Course",
    "description": "This function should check whether a user can access a course, but the condition does not group the logic correctly.",
    "expected_behaviour": "The function should return True if the user is enrolled and either has paid or has a scholarship.",
    "starter_code": """def can_access_course(is_enrolled, has_paid, has_scholarship):
    if is_enrolled and has_paid or has_scholarship:
        return True
    else:
        return False
""",
    "test_code": """assert can_access_course(True, True, False) == True
assert can_access_course(True, False, True) == True
assert can_access_course(True, False, False) == False
assert can_access_course(False, True, True) == False
""",
    "difficulty": "Hard",
    "hints": [
        {"level": 1, "content": "Think about whether a scholarship should matter if the user is not enrolled."},
        {"level": 2, "content": "Look at how the and and or conditions are grouped."},
        {"level": 3, "content": "The payment or scholarship check should be grouped together after checking enrolment."}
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
            },
{
    "exercise_number": 6,
    "title": "Count Down to Zero",
    "description": "This function should create a countdown from n to 0, but it misses zero.",
    "expected_behaviour": "The function should return a list counting down from n to 0.",
    "starter_code": """def countdown_to_zero(n):
    result = []

    while n > 0:
        result.append(n)
        n = n - 1

    return result
""",
    "test_code": """assert countdown_to_zero(3) == [3, 2, 1, 0]
assert countdown_to_zero(1) == [1, 0]
assert countdown_to_zero(0) == [0]
""",
    "difficulty": "Easy",
    "hints": [
        {"level": 1, "content": "Think about whether zero should be included."},
        {"level": 2, "content": "Look at the while loop condition."},
        {"level": 3, "content": "The loop should continue while n is greater than or equal to 0."}
    ]
},
{
    "exercise_number": 7,
    "title": "Double Each Number",
    "description": "This function should double every number in a list, but it doubles only the first number.",
    "expected_behaviour": "The function should return a new list where every number has been doubled.",
    "starter_code": """def double_numbers(numbers):
    doubled = []

    for number in numbers:
        doubled.append(number * 2)
        return doubled
""",
    "test_code": """assert double_numbers([1, 2, 3]) == [2, 4, 6]
assert double_numbers([5]) == [10]
assert double_numbers([]) == []
""",
    "difficulty": "Easy",
    "hints": [
        {"level": 1, "content": "Think about whether the function waits for the loop to finish."},
        {"level": 2, "content": "Look at where return doubled is placed."},
        {"level": 3, "content": "The return statement should be after the loop, not inside it."}
    ]
},
{
    "exercise_number": 8,
    "title": "Skip Negative Numbers",
    "description": "This function should add only positive numbers, but it stops completely when it finds a negative number.",
    "expected_behaviour": "The function should ignore negative numbers and return the total of the positive numbers.",
    "starter_code": """def sum_positive(numbers):
    total = 0

    for number in numbers:
        if number < 0:
            break
        total = total + number

    return total
""",
    "test_code": """assert sum_positive([1, -2, 3, 4]) == 8
assert sum_positive([-1, 5, 6]) == 11
assert sum_positive([2, 3, 4]) == 9
""",
    "difficulty": "Medium",
    "hints": [
        {"level": 1, "content": "Think about whether a negative number should stop the whole loop."},
        {"level": 2, "content": "Look at the keyword used when number is less than zero."},
        {"level": 3, "content": "continue would skip the negative number without ending the loop."}
    ]
},
{
    "exercise_number": 9,
    "title": "Find All Even Numbers",
    "description": "This function should return all even numbers, but it stops after finding the first one.",
    "expected_behaviour": "The function should return a list containing every even number from the input list.",
    "starter_code": """def find_even_numbers(numbers):
    evens = []

    for number in numbers:
        if number % 2 == 0:
            evens.append(number)
            return evens

    return evens
""",
    "test_code": """assert find_even_numbers([1, 2, 3, 4, 6]) == [2, 4, 6]
assert find_even_numbers([1, 3, 5]) == []
assert find_even_numbers([10, 11, 12]) == [10, 12]
""",
    "difficulty": "Hard",
    "hints": [
        {"level": 1, "content": "Think about whether the loop checks every number."},
        {"level": 2, "content": "Look at where the first return statement is placed."},
        {"level": 3, "content": "The function should only return after the loop has finished collecting all even numbers."}
    ]
},
{
    "exercise_number": 10,
    "title": "Build Multiplication Table",
    "description": "This function should build a multiplication table, but the loop starts and ends at the wrong values.",
    "expected_behaviour": "The function should return the first five multiples of n.",
    "starter_code": """def multiplication_table(n):
    result = []

    for i in range(0, 5):
        result.append(n * i)

    return result
""",
    "test_code": """assert multiplication_table(2) == [2, 4, 6, 8, 10]
assert multiplication_table(3) == [3, 6, 9, 12, 15]
assert multiplication_table(5) == [5, 10, 15, 20, 25]
""",
    "difficulty": "Hard",
    "hints": [
        {"level": 1, "content": "Think about whether multiplying by zero should be included."},
        {"level": 2, "content": "Look at the start and stop values in range."},
        {"level": 3, "content": "The loop should use values 1 to 5, not 0 to 4."}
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
            },
{
    "exercise_number": 6,
    "title": "Return Full Name",
    "description": "This function should return a full name, but it forgets the space between the names.",
    "expected_behaviour": "The function should return the first name and last name separated by a space.",
    "starter_code": """def full_name(first_name, last_name):
    return first_name + last_name
""",
    "test_code": """assert full_name("Ana", "Onofrei") == "Ana Onofrei"
assert full_name("Sam", "Smith") == "Sam Smith"
""",
    "difficulty": "Easy",
    "hints": [
        {"level": 1, "content": "Think about what should appear between the first and last name."},
        {"level": 2, "content": "Look at the string concatenation in the return statement."},
        {"level": 3, "content": "A space should be added between first_name and last_name."}
    ]
},
{
    "exercise_number": 7,
    "title": "Calculate Square",
    "description": "This function should return the square of a number, but it doubles the number instead.",
    "expected_behaviour": "The function should return the number multiplied by itself.",
    "starter_code": """def square(number):
    return number * 2
""",
    "test_code": """assert square(3) == 9
assert square(5) == 25
assert square(0) == 0
""",
    "difficulty": "Easy",
    "hints": [
        {"level": 1, "content": "Think about the difference between doubling and squaring."},
        {"level": 2, "content": "Look at the multiplication in the return statement."},
        {"level": 3, "content": "The function should return number * number."}
    ]
},
{
    "exercise_number": 8,
    "title": "Apply Discount",
    "description": "This function should apply a percentage discount, but it subtracts the percentage number directly.",
    "expected_behaviour": "The function should return the price after the percentage discount has been applied.",
    "starter_code": """def apply_discount(price, discount_percent):
    return price - discount_percent
""",
    "test_code": """assert apply_discount(100, 10) == 90
assert apply_discount(50, 20) == 40
assert apply_discount(80, 25) == 60
""",
    "difficulty": "Medium",
    "hints": [
        {"level": 1, "content": "Think about whether 10 means £10 or 10 percent."},
        {"level": 2, "content": "Look at how the discount amount is calculated."},
        {"level": 3, "content": "The discount amount should be price * discount_percent / 100."}
    ]
},
{
    "exercise_number": 9,
    "title": "Use Default Greeting",
    "description": "This function should use a default greeting when no greeting is given, but the default is not handled correctly.",
    "expected_behaviour": "The function should return 'Hello, name!' when greeting is None, otherwise it should use the given greeting.",
    "starter_code": """def greet_user(name, greeting=None):
    if greeting:
        return greeting + ", " + name + "!"
    else:
        return greeting + ", " + name + "!"
""",
    "test_code": """assert greet_user("Ana") == "Hello, Ana!"
assert greet_user("Sam", "Hi") == "Hi, Sam!"
assert greet_user("Alex", "Welcome") == "Welcome, Alex!"
""",
    "difficulty": "Hard",
    "hints": [
        {"level": 1, "content": "Think about what value greeting has when no greeting is provided."},
        {"level": 2, "content": "Look at the else branch."},
        {"level": 3, "content": "When greeting is None, the function should use the string 'Hello' instead."}
    ]
},
{
    "exercise_number": 10,
    "title": "Calculate Final Price",
    "description": "This function should add VAT after applying a discount, but it applies the calculation in the wrong order.",
    "expected_behaviour": "The function should subtract the discount first, then add VAT to the discounted price.",
    "starter_code": """def final_price(price, discount, vat_rate):
    price_with_vat = price + (price * vat_rate / 100)
    return price_with_vat - discount
""",
    "test_code": """assert final_price(100, 10, 20) == 108
assert final_price(50, 5, 10) == 49.5
assert final_price(200, 20, 5) == 189
""",
    "difficulty": "Hard",
    "hints": [
        {"level": 1, "content": "Think about whether VAT should be calculated before or after the discount."},
        {"level": 2, "content": "Look at the order of the calculations."},
        {"level": 3, "content": "Subtract the discount first, then calculate VAT on the discounted price."}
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
            },
{
    "exercise_number": 6,
    "title": "Get First Item",
    "description": "This function should return the first item in a list, but it returns the second item.",
    "expected_behaviour": "The function should return the first item in the list.",
    "starter_code": """def get_first_item(items):
    return items[1]
""",
    "test_code": """assert get_first_item(["a", "b", "c"]) == "a"
assert get_first_item([10, 20, 30]) == 10
""",
    "difficulty": "Easy",
    "hints": [
        {"level": 1, "content": "Think about the index of the first item in a Python list."},
        {"level": 2, "content": "Look at the index used inside the square brackets."},
        {"level": 3, "content": "The first item is at index 0, not index 1."}
    ]
},
{
    "exercise_number": 7,
    "title": "List Length",
    "description": "This function should return the length of a list, but it subtracts one from the result.",
    "expected_behaviour": "The function should return the number of items in the list.",
    "starter_code": """def list_length(items):
    return len(items) - 1
""",
    "test_code": """assert list_length([1, 2, 3]) == 3
assert list_length(["a"]) == 1
assert list_length([]) == 0
""",
    "difficulty": "Easy",
    "hints": [
        {"level": 1, "content": "Think about whether the length is the same as the final index."},
        {"level": 2, "content": "Look at the value being returned from len(items)."},
        {"level": 3, "content": "The function should return len(items) directly."}
    ]
},
{
    "exercise_number": 8,
    "title": "Add First and Last",
    "description": "This function should add the first and last numbers in a list, but it uses the wrong last index.",
    "expected_behaviour": "The function should return the sum of the first and last numbers.",
    "starter_code": """def add_first_and_last(numbers):
    return numbers[0] + numbers[len(numbers)]
""",
    "test_code": """assert add_first_and_last([1, 2, 3]) == 4
assert add_first_and_last([10, 5]) == 15
assert add_first_and_last([7]) == 14
""",
    "difficulty": "Easy",
    "hints": [
        {"level": 1, "content": "Think about the index of the last item in a list."},
        {"level": 2, "content": "Look at the second index used in the return statement."},
        {"level": 3, "content": "The last item is at len(numbers) - 1, or index -1."}
    ]
},
{
    "exercise_number": 9,
    "title": "Remove Empty Strings",
    "description": "This function should remove empty strings from a list, but it changes the list while looping through it.",
    "expected_behaviour": "The function should return a list containing only non-empty strings.",
    "starter_code": """def remove_empty_strings(words):
    for word in words:
        if word == "":
            words.remove(word)

    return words
""",
    "test_code": """assert remove_empty_strings(["a", "", "b", ""]) == ["a", "b"]
assert remove_empty_strings(["", "", "hello"]) == ["hello"]
assert remove_empty_strings(["x", "y"]) == ["x", "y"]
""",
    "difficulty": "Hard",
    "hints": [
        {"level": 1, "content": "Think about what can happen when a list is modified during a loop."},
        {"level": 2, "content": "Look at the use of remove inside the for loop."},
        {"level": 3, "content": "It is safer to build and return a new list of words that are not empty."}
    ]
},
{
    "exercise_number": 10,
    "title": "Insert at the Beginning",
    "description": "This function should add an item to the start of a list, but it adds it to the end.",
    "expected_behaviour": "The function should return the list with the new item at the beginning.",
    "starter_code": """def add_to_start(items, item):
    items.append(item)
    return items
""",
    "test_code": """assert add_to_start([2, 3], 1) == [1, 2, 3]
assert add_to_start(["b", "c"], "a") == ["a", "b", "c"]
assert add_to_start([], 5) == [5]
""",
    "difficulty": "Hard",
    "hints": [
        {"level": 1, "content": "Think about whether append adds to the start or the end."},
        {"level": 2, "content": "Look at the list method being used."},
        {"level": 3, "content": "The insert method can place an item at index 0."}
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
            },
{
    "exercise_number": 6,
    "title": "Get User Email",
    "description": "This function should return a user's email address, but it uses the wrong dictionary key.",
    "expected_behaviour": "The function should return the value stored under the 'email' key.",
    "starter_code": """def get_user_email(user):
    return user["username"]
""",
    "test_code": """assert get_user_email({"username": "ana", "email": "ana@example.com"}) == "ana@example.com"
assert get_user_email({"username": "sam", "email": "sam@example.com"}) == "sam@example.com"
""",
    "difficulty": "Easy",
    "hints": [
        {"level": 1, "content": "Think about which value the function is meant to return."},
        {"level": 2, "content": "Compare the key used in the function with the expected output."},
        {"level": 3, "content": "The function should use the key 'email', not 'username'."}
    ]
},
{
    "exercise_number": 7,
    "title": "Add New User",
    "description": "This function should add a new user to a dictionary, but it stores the wrong value.",
    "expected_behaviour": "The function should add the username as the key and the email as the value.",
    "starter_code": """def add_user(users, username, email):
    users[username] = username
    return users
""",
    "test_code": """assert add_user({}, "ana", "ana@example.com") == {"ana": "ana@example.com"}
assert add_user({"sam": "sam@example.com"}, "alex", "alex@example.com") == {
    "sam": "sam@example.com",
    "alex": "alex@example.com"
}
""",
    "difficulty": "Easy",
    "hints": [
        {"level": 1, "content": "Think about what should be stored as the value."},
        {"level": 2, "content": "Look at the assignment to users[username]."},
        {"level": 3, "content": "The value should be email, not username."}
    ]
},
{
    "exercise_number": 8,
    "title": "Check Key Exists",
    "description": "This function should check whether a key exists in a dictionary, but it checks the values instead.",
    "expected_behaviour": "The function should return True if the key exists in the dictionary.",
    "starter_code": """def has_key(data, key):
    return key in data.values()
""",
    "test_code": """assert has_key({"name": "Ana", "mark": 75}, "name") == True
assert has_key({"name": "Ana", "mark": 75}, "email") == False
assert has_key({"a": 1, "b": 2}, "b") == True
""",
    "difficulty": "Easy",
    "hints": [
        {"level": 1, "content": "Think about the difference between dictionary keys and values."},
        {"level": 2, "content": "Look at what part of the dictionary is being searched."},
        {"level": 3, "content": "The function should check key in data, not key in data.values()."}
    ]
},
{
    "exercise_number": 9,
    "title": "Total Basket Cost",
    "description": "This function should calculate the total cost of a basket, but it adds the item names instead of the prices.",
    "expected_behaviour": "The function should return the sum of all prices in the basket dictionary.",
    "starter_code": """def total_basket_cost(basket):
    total = 0

    for item in basket:
        total = total + item

    return total
""",
    "test_code": """assert total_basket_cost({"apple": 1, "bread": 2, "milk": 3}) == 6
assert total_basket_cost({"pen": 2, "notebook": 5}) == 7
assert total_basket_cost({}) == 0
""",
    "difficulty": "Hard",
    "hints": [
        {"level": 1, "content": "Think about what a loop over a dictionary gives you by default."},
        {"level": 2, "content": "Look at whether the code is adding keys or values."},
        {"level": 3, "content": "The total should add basket[item], or loop through basket.values()."}
    ]
},
{
    "exercise_number": 10,
    "title": "Increase Scores",
    "description": "This function should increase every score in a dictionary, but it only changes a local variable.",
    "expected_behaviour": "The function should return a dictionary where each score has been increased by the bonus.",
    "starter_code": """def increase_scores(scores, bonus):
    for name, score in scores.items():
        score = score + bonus

    return scores
""",
    "test_code": """assert increase_scores({"Ana": 5, "Sam": 3}, 2) == {"Ana": 7, "Sam": 5}
assert increase_scores({"A": 10}, 5) == {"A": 15}
assert increase_scores({}, 3) == {}
""",
    "difficulty": "Hard",
    "hints": [
        {"level": 1, "content": "Think about whether changing score changes the dictionary itself."},
        {"level": 2, "content": "Look at whether scores[name] is updated."},
        {"level": 3, "content": "The dictionary value should be updated using scores[name] = score + bonus."}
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
            },
{
    "exercise_number": 6,
    "title": "Get First Character",
    "description": "This function should return the first character of a string, but it returns the second character.",
    "expected_behaviour": "The function should return the first character in the text.",
    "starter_code": """def first_character(text):
    return text[1]
""",
    "test_code": """assert first_character("Python") == "P"
assert first_character("CodeGuide") == "C"
assert first_character("a") == "a"
""",
    "difficulty": "Easy",
    "hints": [
        {"level": 1, "content": "Think about the index of the first character in a string."},
        {"level": 2, "content": "Look at the index used inside the square brackets."},
        {"level": 3, "content": "The first character is at index 0, not index 1."}
    ]
},
{
    "exercise_number": 7,
    "title": "Make Text Lowercase",
    "description": "This function should convert text to lowercase, but it uses the wrong string method.",
    "expected_behaviour": "The function should return the text in lowercase.",
    "starter_code": """def make_lowercase(text):
    return text.upper()
""",
    "test_code": """assert make_lowercase("HELLO") == "hello"
assert make_lowercase("Python") == "python"
assert make_lowercase("code") == "code"
""",
    "difficulty": "Easy",
    "hints": [
        {"level": 1, "content": "Think about whether the text should become uppercase or lowercase."},
        {"level": 2, "content": "Look at the string method used in the return statement."},
        {"level": 3, "content": "The function should use lower(), not upper()."}
    ]
},
{
    "exercise_number": 8,
    "title": "Add Exclamation Mark",
    "description": "This function should add an exclamation mark to the end of a string, but it adds it to the beginning.",
    "expected_behaviour": "The function should return the text followed by an exclamation mark.",
    "starter_code": """def add_exclamation(text):
    return "!" + text
""",
    "test_code": """assert add_exclamation("Hello") == "Hello!"
assert add_exclamation("CodeGuide") == "CodeGuide!"
assert add_exclamation("") == "!"
""",
    "difficulty": "Easy",
    "hints": [
        {"level": 1, "content": "Think about where the exclamation mark should appear."},
        {"level": 2, "content": "Look at the order of the strings being joined."},
        {"level": 3, "content": "The exclamation mark should be added after the text."}
    ]
},
{
    "exercise_number": 9,
    "title": "Remove Spaces",
    "description": "This function should remove all spaces from text, but it only removes spaces at the beginning and end.",
    "expected_behaviour": "The function should return the text with all spaces removed.",
    "starter_code": """def remove_spaces(text):
    return text.strip()
""",
    "test_code": """assert remove_spaces("hello world") == "helloworld"
assert remove_spaces(" a b c ") == "abc"
assert remove_spaces("Python") == "Python"
""",
    "difficulty": "Hard",
    "hints": [
        {"level": 1, "content": "Think about the difference between removing edge spaces and all spaces."},
        {"level": 2, "content": "Look at what strip() removes."},
        {"level": 3, "content": "replace(' ', '') can remove all spaces from the string."}
    ]
},
{
    "exercise_number": 10,
    "title": "Mask Email Address",
    "description": "This function should hide the username part of an email address, but it hides the domain instead.",
    "expected_behaviour": "The function should replace the username with stars and keep the domain.",
    "starter_code": """def mask_email(email):
    parts = email.split("@")
    return parts[0] + "@***"
""",
    "test_code": """assert mask_email("ana@example.com") == "***@example.com"
assert mask_email("sam@test.com") == "***@test.com"
assert mask_email("user@mail.co.uk") == "***@mail.co.uk"
""",
    "difficulty": "Hard",
    "hints": [
        {"level": 1, "content": "Think about which part of the email should be hidden."},
        {"level": 2, "content": "Look at which part of the split email is kept."},
        {"level": 3, "content": "The function should return '***@' followed by the domain part."}
    ]
}
        ]
    }
]
