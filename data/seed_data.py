### Seed data
# 12 topics, 10 exercises per topic, 5 Easy / 3 Medium / 2 Hard per topic
# includes debugging metadata and predefined hints

EXERCISES = [{'name': 'Conditionals 🔀',
  'description': 'Practise debugging programs that use if statements, comparison operators, and Boolean logic.',
  'exercises': [{'exercise_number': 1,
                 'title': 'Check Passing Grade',
                 'description': 'This function should check whether a learner has passed, but one boundary case is '
                                'handled incorrectly.',
                 'expected_behaviour': 'The function should return True when the mark is 50 or above, and False '
                                       'otherwise.',
                 'starter_code': 'def has_passed(mark):\n'
                                 '    if mark > 50:\n'
                                 '        return True\n'
                                 '    else:\n'
                                 '        return False\n',
                 'test_code': 'assert has_passed(50) == True\n'
                              'assert has_passed(75) == True\n'
                              'assert has_passed(49) == False\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Boundary condition',
                 'learning_goal': 'Understand how inclusive and exclusive comparisons affect edge cases.',
                 'common_misconception': 'The learner may forget that a boundary value mentioned in the expected '
                                         'behaviour must be tested explicitly.',
                 'bug_explanation': 'The bug was an exclusive comparison that left out the boundary value 50. The '
                                    'passing condition needed to include marks of 50 as well as marks above 50.',
                 'hints': [{'level': 1, 'content': 'Think about the exact mark where passing begins.'},
                           {'level': 2,
                            'content': 'Trace the test where the mark is exactly 50 and see which branch runs.'},
                           {'level': 3,
                            'content': 'Focus on whether the comparison includes the boundary value or only values '
                                       'above it.'}]},
                {'exercise_number': 2,
                 'title': 'Weekend Discount',
                 'description': 'This function should decide whether a customer receives a discount, but the Boolean '
                                'logic is too strict.',
                 'expected_behaviour': 'The function should return True if the customer is a student or if it is the '
                                       'weekend.',
                 'starter_code': 'def gets_discount(is_student, is_weekend):\n'
                                 '    if is_student and is_weekend:\n'
                                 '        return True\n'
                                 '    else:\n'
                                 '        return False\n',
                 'test_code': 'assert gets_discount(True, False) == True\n'
                              'assert gets_discount(False, True) == True\n'
                              'assert gets_discount(True, True) == True\n'
                              'assert gets_discount(False, False) == False\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Boolean logic',
                 'learning_goal': 'Understand the difference between requiring both conditions and accepting either '
                                  'condition.',
                 'common_misconception': 'The learner may treat and/or as interchangeable instead of tracing the truth '
                                         'table.',
                 'bug_explanation': 'The bug was that the condition required both values to be true. The expected '
                                    'behaviour allowed the discount when either qualifying condition was true.',
                 'hints': [{'level': 1, 'content': 'Think about whether one reason for a discount is enough.'},
                           {'level': 2,
                            'content': 'Try the case where the customer is a student but it is not the weekend.'},
                           {'level': 3,
                            'content': 'Focus on how the Boolean operator changes the result when only one input is '
                                       'True.'}]},
                {'exercise_number': 3,
                 'title': 'Find the Larger Number',
                 'description': 'This function should return the larger of two numbers, but the returned values are '
                                'matched to the wrong branch.',
                 'expected_behaviour': 'The function should return the larger value. If both values are equal, it '
                                       'should return either value.',
                 'starter_code': 'def larger_number(a, b):\n'
                                 '    if a < b:\n'
                                 '        return a\n'
                                 '    else:\n'
                                 '        return b\n',
                 'test_code': 'assert larger_number(10, 3) == 10\n'
                              'assert larger_number(4, 8) == 8\n'
                              'assert larger_number(5, 5) == 5\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Branch return logic',
                 'learning_goal': 'Practise matching each branch of a conditional to the value it should return.',
                 'common_misconception': 'The learner may read the comparison correctly but not check whether the '
                                         'matching return statement fits that branch.',
                 'bug_explanation': 'The bug was that the function returned the smaller value for the branch where the '
                                    'second number was larger. The branch logic and return values needed to agree with '
                                    'the goal of returning the larger number.',
                 'hints': [{'level': 1,
                            'content': 'Think about which value should come back when the first number is smaller.'},
                           {'level': 2, 'content': 'Trace the example with 4 and 8 and follow the branch that runs.'},
                           {'level': 3,
                            'content': 'Check whether each return statement matches the meaning of its condition.'}]},
                {'exercise_number': 4,
                 'title': 'Temperature Warning',
                 'description': 'This function should describe the temperature, but one of the condition boundaries is '
                                'incorrect.',
                 'expected_behaviour': "The function should return 'cold' for temperatures below 10, 'warm' for 10 to "
                                       "24, and 'hot' for 25 or above.",
                 'starter_code': 'def temperature_warning(temp):\n'
                                 '    if temp < 10:\n'
                                 '        return "cold"\n'
                                 '    elif temp > 25:\n'
                                 '        return "hot"\n'
                                 '    else:\n'
                                 '        return "warm"\n',
                 'test_code': 'assert temperature_warning(5) == "cold"\n'
                              'assert temperature_warning(10) == "warm"\n'
                              'assert temperature_warning(24) == "warm"\n'
                              'assert temperature_warning(25) == "hot"\n'
                              'assert temperature_warning(30) == "hot"\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Boundary condition',
                 'learning_goal': 'Understand how a boundary value should be included in the correct conditional '
                                  'range.',
                 'common_misconception': 'The learner may check values clearly inside each range but miss the exact '
                                         'value where the category changes.',
                 'bug_explanation': 'The bug was that the hot range did not include 25. The condition needed to '
                                    'include the first value that should be classified as hot.',
                 'hints': [{'level': 1, 'content': 'Think about the first temperature that should count as hot.'},
                           {'level': 2, 'content': 'Trace what happens when the temperature is exactly 25.'},
                           {'level': 3,
                            'content': 'Focus on whether the hot condition includes its starting boundary.'}]},
                {'exercise_number': 5,
                 'title': 'Check Even Number',
                 'description': 'This function should check whether a number is even, but the condition checks the '
                                'wrong remainder.',
                 'expected_behaviour': 'The function should return True when the number is even, and False when it is '
                                       'odd.',
                 'starter_code': 'def is_even(number):\n'
                                 '    if number % 2 == 1:\n'
                                 '        return True\n'
                                 '    else:\n'
                                 '        return False\n',
                 'test_code': 'assert is_even(2) == True\n'
                              'assert is_even(7) == False\n'
                              'assert is_even(0) == True\n'
                              'assert is_even(12) == True\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Modulo logic',
                 'learning_goal': 'Understand how modulo can be used to distinguish even and odd numbers.',
                 'common_misconception': 'The learner may remember that modulo is useful but confuse which remainder '
                                         'belongs to even numbers.',
                 'bug_explanation': 'The bug was that the condition treated the odd-number remainder as even. Even '
                                    'numbers have no remainder when divided by 2.',
                 'hints': [{'level': 1,
                            'content': 'Think about what remainder an even number leaves after division by 2.'},
                           {'level': 2, 'content': 'Try calculating number % 2 for 2 and for 7.'},
                           {'level': 3,
                            'content': 'Focus on whether the condition is checking the remainder that belongs to even '
                                       'numbers.'}]},
                {'exercise_number': 6,
                 'title': 'Check Age Group',
                 'description': 'This function should classify a person as a child, teenager, or adult, but one '
                                'boundary is incorrect.',
                 'expected_behaviour': "The function should return 'child' for ages under 13, 'teenager' for ages 13 "
                                       "to 17, and 'adult' for ages 18 or above.",
                 'starter_code': 'def age_group(age):\n'
                                 '    if age < 13:\n'
                                 '        return "child"\n'
                                 '    elif age <= 18:\n'
                                 '        return "teenager"\n'
                                 '    else:\n'
                                 '        return "adult"\n',
                 'test_code': 'assert age_group(10) == "child"\n'
                              'assert age_group(13) == "teenager"\n'
                              'assert age_group(17) == "teenager"\n'
                              'assert age_group(18) == "adult"\n'
                              'assert age_group(25) == "adult"\n',
                 'difficulty': 'Medium',
                 'bug_type': 'Boundary condition',
                 'learning_goal': 'Practise tracing multi-branch conditionals at category boundaries.',
                 'common_misconception': 'The learner may assume the categories are correct without checking the exact '
                                         'transition point between teenager and adult.',
                 'bug_explanation': 'The bug was that age 18 was still being included in the teenager branch. The '
                                    'adult range should start at 18.',
                 'hints': [{'level': 1, 'content': 'Think about the first age that should be classified as adult.'},
                           {'level': 2, 'content': 'Trace the branch taken when age is exactly 18.'},
                           {'level': 3, 'content': 'Focus on where the teenager range should stop.'}]},
                {'exercise_number': 7,
                 'title': 'Valid Login',
                 'description': 'This function should check whether both the username and password are correct, but '
                                'the logic is too loose.',
                 'expected_behaviour': 'The function should return True only when both the username and password are '
                                       'correct.',
                 'starter_code': 'def valid_login(username, password):\n'
                                 '    if username == "admin" or password == "secret":\n'
                                 '        return True\n'
                                 '    else:\n'
                                 '        return False\n',
                 'test_code': 'assert valid_login("admin", "secret") == True\n'
                              'assert valid_login("admin", "wrong") == False\n'
                              'assert valid_login("guest", "secret") == False\n'
                              'assert valid_login("guest", "wrong") == False\n',
                 'difficulty': 'Medium',
                 'bug_type': 'Boolean logic',
                 'learning_goal': 'Understand how login-style checks usually require several conditions to be true at '
                                  'the same time.',
                 'common_misconception': 'The learner may think one correct credential is enough because one part of '
                                         'the condition passes.',
                 'bug_explanation': 'The bug was that the function allowed access when only one credential was '
                                    'correct. The expected behaviour required both the username and password to be '
                                    'correct.',
                 'hints': [{'level': 1, 'content': 'Think about whether one correct login detail should be enough.'},
                           {'level': 2, 'content': 'Trace the case with the correct username but the wrong password.'},
                           {'level': 3,
                            'content': 'Focus on whether the Boolean logic accepts either condition or requires '
                                       'both.'}]},
                {'exercise_number': 8,
                 'title': 'Calculate Delivery Cost',
                 'description': 'This function should calculate delivery cost based on order value, but the conditions '
                                'are in the wrong order.',
                 'expected_behaviour': 'The function should return 0 for orders of 50 or more, 3 for orders of 20 or '
                                       'more, and 5 otherwise.',
                 'starter_code': 'def delivery_cost(order_total):\n'
                                 '    if order_total >= 20:\n'
                                 '        return 3\n'
                                 '    elif order_total >= 50:\n'
                                 '        return 0\n'
                                 '    else:\n'
                                 '        return 5\n',
                 'test_code': 'assert delivery_cost(10) == 5\n'
                              'assert delivery_cost(20) == 3\n'
                              'assert delivery_cost(49) == 3\n'
                              'assert delivery_cost(50) == 0\n'
                              'assert delivery_cost(100) == 0\n',
                 'difficulty': 'Medium',
                 'bug_type': 'Condition ordering',
                 'learning_goal': 'Understand that earlier branches in an if/elif chain can prevent later branches '
                                  'from being reached.',
                 'common_misconception': 'The learner may treat each condition separately and not notice that the '
                                         'first true branch stops the chain.',
                 'bug_explanation': 'The bug was that the broader delivery-cost condition was checked before the more '
                                    'specific free-delivery condition. Orders of 50 or more were caught too early.',
                 'hints': [{'level': 1,
                            'content': 'Think about which order values can satisfy more than one condition.'},
                           {'level': 2, 'content': 'Trace what happens when the order total is 50.'},
                           {'level': 3,
                            'content': 'Focus on whether the more specific case is checked before the broader one.'}]},
                {'exercise_number': 9,
                 'title': 'Exam Result Classification',
                 'description': 'This function should classify an exam result, but one range overlaps incorrectly.',
                 'expected_behaviour': "The function should return 'fail' for marks below 50, 'pass' for 50 to 69, and "
                                       "'excellent' for 70 or above.",
                 'starter_code': 'def exam_result(mark):\n'
                                 '    if mark < 50:\n'
                                 '        return "fail"\n'
                                 '    elif mark <= 70:\n'
                                 '        return "pass"\n'
                                 '    else:\n'
                                 '        return "excellent"\n',
                 'test_code': 'assert exam_result(30) == "fail"\n'
                              'assert exam_result(50) == "pass"\n'
                              'assert exam_result(69) == "pass"\n'
                              'assert exam_result(70) == "excellent"\n'
                              'assert exam_result(90) == "excellent"\n',
                 'difficulty': 'Hard',
                 'bug_type': 'Range overlap',
                 'learning_goal': 'Practise debugging overlapping numeric ranges in an if/elif chain.',
                 'common_misconception': 'The learner may focus on typical values and overlook the exact value where '
                                         'the next category starts.',
                 'bug_explanation': 'The bug was that 70 was included in the pass range even though it should begin '
                                    'the excellent range. The range boundary needed to match the category definitions.',
                 'hints': [{'level': 1, 'content': 'Think about the exact mark where excellent begins.'},
                           {'level': 2, 'content': 'Trace the value 70 through each branch in order.'},
                           {'level': 3,
                            'content': 'Focus on whether the pass range stops before the excellent range starts.'}]},
                {'exercise_number': 10,
                 'title': 'Can Access Course',
                 'description': 'This function should check whether a user can access a course, but the condition does '
                                'not group the logic correctly.',
                 'expected_behaviour': 'The function should return True if the user is enrolled and either has paid or '
                                       'has a scholarship.',
                 'starter_code': 'def can_access_course(is_enrolled, has_paid, has_scholarship):\n'
                                 '    if is_enrolled and has_paid or has_scholarship:\n'
                                 '        return True\n'
                                 '    else:\n'
                                 '        return False\n',
                 'test_code': 'assert can_access_course(True, True, False) == True\n'
                              'assert can_access_course(True, False, True) == True\n'
                              'assert can_access_course(True, False, False) == False\n'
                              'assert can_access_course(False, True, True) == False\n',
                 'difficulty': 'Hard',
                 'bug_type': 'Operator precedence/grouping',
                 'learning_goal': 'Understand how grouping changes mixed and/or conditions.',
                 'common_misconception': 'The learner may read the condition in plain English rather than checking how '
                                         'Python groups the expression.',
                 'bug_explanation': 'The bug was that a scholarship could grant access even when the user was not '
                                    'enrolled. The enrolled check needed to apply to both payment and scholarship '
                                    'cases.',
                 'hints': [{'level': 1,
                            'content': 'Think about which requirement should always be true before access is allowed.'},
                           {'level': 2,
                            'content': 'Trace the case where the user is not enrolled but has a scholarship.'},
                           {'level': 3,
                            'content': 'Focus on how the mixed and/or expression is grouped by Python.'}]}]},
 {'name': 'Loops 🔁',
  'description': 'Practise debugging programs that use for loops, while loops, counters, and repeated logic.',
  'exercises': [{'exercise_number': 1,
                 'title': 'Sum Numbers in a List',
                 'description': 'This function should calculate the total of all numbers in a list, but the loop goes '
                                'too far.',
                 'expected_behaviour': 'The function should return the sum of all numbers in the list.',
                 'starter_code': 'def calculate_total(numbers):\n'
                                 '    total = 0\n'
                                 '    for i in range(len(numbers) + 1):\n'
                                 '        total = total + numbers[i]\n'
                                 '    return total\n',
                 'test_code': 'assert calculate_total([1, 2, 3]) == 6\n'
                              'assert calculate_total([5, 5, 5]) == 15\n'
                              'assert calculate_total([]) == 0\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Loop boundary',
                 'learning_goal': 'Understand how range values relate to valid list indexes.',
                 'common_misconception': 'The learner may confuse the length of a list with the final valid index.',
                 'bug_explanation': 'The bug was that the loop tried to access one index beyond the end of the list. '
                                    'The loop should only visit valid indexes.',
                 'hints': [{'level': 1, 'content': 'Think about the largest valid index in the list.'},
                           {'level': 2, 'content': 'Trace the final value produced by the range.'},
                           {'level': 3,
                            'content': 'Focus on whether the loop stops before it reaches an invalid index.'}]},
                {'exercise_number': 2,
                 'title': 'Count Positive Numbers',
                 'description': 'This function should count only positive numbers, but it also counts zero.',
                 'expected_behaviour': 'The function should return how many numbers in the list are greater than zero.',
                 'starter_code': 'def count_positive(numbers):\n'
                                 '    count = 0\n'
                                 '    for number in numbers:\n'
                                 '        if number >= 0:\n'
                                 '            count = count + 1\n'
                                 '    return count\n',
                 'test_code': 'assert count_positive([1, -2, 3, 0]) == 2\n'
                              'assert count_positive([-1, -5, 10]) == 1\n'
                              'assert count_positive([0, 0, 0]) == 0\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Counting/filtering condition',
                 'learning_goal': 'Understand how a loop condition controls which items are counted.',
                 'common_misconception': 'The learner may treat zero as positive or miss the wording greater than '
                                         'zero.',
                 'bug_explanation': 'The bug was that zero was included in the count even though only numbers greater '
                                    'than zero should count.',
                 'hints': [{'level': 1, 'content': 'Think about whether zero should be included.'},
                           {'level': 2, 'content': 'Trace the condition when number is 0.'},
                           {'level': 3,
                            'content': 'Focus on whether the comparison matches greater than zero exactly.'}]},
                {'exercise_number': 3,
                 'title': 'Countdown',
                 'description': 'This function should create a countdown list, but the loop misses the final value.',
                 'expected_behaviour': 'The function should return a list counting down from n to 1.',
                 'starter_code': 'def countdown(n):\n'
                                 '    result = []\n'
                                 '    while n > 1:\n'
                                 '        result.append(n)\n'
                                 '        n = n - 1\n'
                                 '    return result\n',
                 'test_code': 'assert countdown(5) == [5, 4, 3, 2, 1]\n'
                              'assert countdown(1) == [1]\n'
                              'assert countdown(3) == [3, 2, 1]\n',
                 'difficulty': 'Easy',
                 'bug_type': 'While loop boundary',
                 'learning_goal': 'Practise checking whether a while loop includes the final required value.',
                 'common_misconception': 'The learner may focus on the decrement and not test the last iteration.',
                 'bug_explanation': 'The bug was that the loop stopped before adding 1. The loop condition needed to '
                                    'allow the final required value to be processed.',
                 'hints': [{'level': 1, 'content': 'Think about the last number that should appear in the result.'},
                           {'level': 2, 'content': 'Trace what happens when n becomes 1.'},
                           {'level': 3,
                            'content': 'Focus on whether the loop condition still runs for the final required '
                                       'value.'}]},
                {'exercise_number': 4,
                 'title': 'Double Each Number',
                 'description': 'This function should double every number in a list, but it returns too early.',
                 'expected_behaviour': 'The function should return a new list where every number has been doubled.',
                 'starter_code': 'def double_numbers(numbers):\n'
                                 '    doubled = []\n'
                                 '    for number in numbers:\n'
                                 '        doubled.append(number * 2)\n'
                                 '        return doubled\n',
                 'test_code': 'assert double_numbers([1, 2, 3]) == [2, 4, 6]\n'
                              'assert double_numbers([5]) == [10]\n'
                              'assert double_numbers([]) == []\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Return placement',
                 'learning_goal': 'Understand how return placement affects whether a loop processes all items.',
                 'common_misconception': 'The learner may not realise that return immediately exits the whole '
                                         'function, not just the current loop iteration.',
                 'bug_explanation': 'The bug was that the function returned after the first loop iteration. The result '
                                    'should only be returned after all numbers have been processed.',
                 'hints': [{'level': 1, 'content': 'Think about whether the loop gets to visit every number.'},
                           {'level': 2, 'content': 'Trace the function with the list [1, 2, 3].'},
                           {'level': 3,
                            'content': 'Focus on where the function exits compared with where the loop ends.'}]},
                {'exercise_number': 5,
                 'title': 'Repeat Word',
                 'description': 'This function should repeat a word a given number of times, but the loop repeats one '
                                'time too few.',
                 'expected_behaviour': 'The function should return a list containing the word repeated count times.',
                 'starter_code': 'def repeat_word(word, count):\n'
                                 '    result = []\n'
                                 '    for i in range(count - 1):\n'
                                 '        result.append(word)\n'
                                 '    return result\n',
                 'test_code': 'assert repeat_word("hi", 3) == ["hi", "hi", "hi"]\n'
                              'assert repeat_word("a", 1) == ["a"]\n'
                              'assert repeat_word("x", 0) == []\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Loop boundary',
                 'learning_goal': 'Understand how the value passed to range controls the number of repetitions.',
                 'common_misconception': 'The learner may subtract one because indexes start at zero, even when the '
                                         'task is about the number of repetitions.',
                 'bug_explanation': 'The bug was that the loop was set up to run fewer times than the requested count. '
                                    'The number of loop iterations needed to match the count.',
                 'hints': [{'level': 1, 'content': 'Think about how many times the loop should run when count is 3.'},
                           {'level': 2, 'content': 'Trace the number of values produced by the range.'},
                           {'level': 3,
                            'content': 'Focus on whether this task is about indexes or about a number of '
                                       'repetitions.'}]},
                {'exercise_number': 6,
                 'title': 'Calculate Factorial',
                 'description': 'This function should calculate a factorial, but the starting value causes the result '
                                'to always be zero.',
                 'expected_behaviour': 'The function should return the factorial of n.',
                 'starter_code': 'def factorial(n):\n'
                                 '    result = 0\n'
                                 '    for number in range(1, n + 1):\n'
                                 '        result = result * number\n'
                                 '    return result\n',
                 'test_code': 'assert factorial(3) == 6\nassert factorial(5) == 120\nassert factorial(1) == 1\n',
                 'difficulty': 'Medium',
                 'bug_type': 'Accumulator initialisation',
                 'learning_goal': 'Understand how the initial accumulator value affects repeated multiplication.',
                 'common_misconception': 'The learner may initialise every accumulator to zero without considering the '
                                         'operation being repeated.',
                 'bug_explanation': 'The bug was that multiplication started from zero, so the result stayed zero. For '
                                    'repeated multiplication, the starting value needs to allow the product to change.',
                 'hints': [{'level': 1, 'content': 'Think about what happens when any number is multiplied by zero.'},
                           {'level': 2, 'content': 'Trace the first loop iteration for n = 3.'},
                           {'level': 3,
                            'content': 'Focus on whether the starting value fits multiplication rather than '
                                       'addition.'}]},
                {'exercise_number': 7,
                 'title': 'Find the First Even Number',
                 'description': 'This function should return the first even number in a list, but it gives up too '
                                'early.',
                 'expected_behaviour': 'The function should return the first even number, or None if there are no even '
                                       'numbers.',
                 'starter_code': 'def first_even(numbers):\n'
                                 '    for number in numbers:\n'
                                 '        if number % 2 == 0:\n'
                                 '            return number\n'
                                 '        else:\n'
                                 '            return None\n',
                 'test_code': 'assert first_even([1, 3, 4, 6]) == 4\n'
                              'assert first_even([7, 9, 10]) == 10\n'
                              'assert first_even([1, 3, 5]) == None\n',
                 'difficulty': 'Medium',
                 'bug_type': 'Return placement',
                 'learning_goal': 'Understand when a function should return after checking all loop items.',
                 'common_misconception': 'The learner may place the failure return inside the loop instead of after '
                                         'all items have been checked.',
                 'bug_explanation': 'The bug was that the function returned None after the first odd number. It needed '
                                    'to keep searching before deciding that no even number exists.',
                 'hints': [{'level': 1,
                            'content': 'Think about whether seeing one odd number proves that the whole list has no '
                                       'even numbers.'},
                           {'level': 2, 'content': 'Trace the list [1, 3, 4, 6] step by step.'},
                           {'level': 3,
                            'content': 'Focus on where the not found result should happen in relation to the loop.'}]},
                {'exercise_number': 8,
                 'title': 'Sum Positive Numbers',
                 'description': 'This function should add only positive numbers, but it stops completely when it finds '
                                'a negative number.',
                 'expected_behaviour': 'The function should ignore negative numbers and return the total of the '
                                       'positive numbers.',
                 'starter_code': 'def sum_positive(numbers):\n'
                                 '    total = 0\n'
                                 '    for number in numbers:\n'
                                 '        if number < 0:\n'
                                 '            break\n'
                                 '        total = total + number\n'
                                 '    return total\n',
                 'test_code': 'assert sum_positive([1, -2, 3, 4]) == 8\n'
                              'assert sum_positive([-1, 5, 6]) == 11\n'
                              'assert sum_positive([2, 3, 4]) == 9\n',
                 'difficulty': 'Medium',
                 'bug_type': 'Loop control',
                 'learning_goal': 'Understand the difference between stopping a loop and skipping one item.',
                 'common_misconception': 'The learner may use break for any unwanted value without considering that '
                                         'later values may still need to be processed.',
                 'bug_explanation': 'The bug was that the loop ended when it found a negative number. The expected '
                                    'behaviour was to ignore negatives and keep checking the rest of the list.',
                 'hints': [{'level': 1,
                            'content': 'Think about whether a negative number should end the whole process.'},
                           {'level': 2, 'content': 'Trace the list [1, -2, 3, 4].'},
                           {'level': 3,
                            'content': 'Focus on the difference between ending a loop and moving on to the next '
                                       'item.'}]},
                {'exercise_number': 9,
                 'title': 'Find All Even Numbers',
                 'description': 'This function should return all even numbers, but it stops after finding the first '
                                'one.',
                 'expected_behaviour': 'The function should return a list containing every even number from the input '
                                       'list.',
                 'starter_code': 'def find_even_numbers(numbers):\n'
                                 '    evens = []\n'
                                 '    for number in numbers:\n'
                                 '        if number % 2 == 0:\n'
                                 '            evens.append(number)\n'
                                 '            return evens\n'
                                 '    return evens\n',
                 'test_code': 'assert find_even_numbers([1, 2, 3, 4, 6]) == [2, 4, 6]\n'
                              'assert find_even_numbers([1, 3, 5]) == []\n'
                              'assert find_even_numbers([10, 11, 12]) == [10, 12]\n',
                 'difficulty': 'Hard',
                 'bug_type': 'Return placement',
                 'learning_goal': 'Practise debugging loops that collect multiple matching values.',
                 'common_misconception': 'The learner may return as soon as one correct item is found, even when the '
                                         'task asks for all matching items.',
                 'bug_explanation': 'The bug was that the function returned after collecting the first even number. It '
                                    'needed to keep looping until all numbers had been checked.',
                 'hints': [{'level': 1,
                            'content': 'Think about whether the task asks for the first match or every match.'},
                           {'level': 2, 'content': 'Trace the list [1, 2, 3, 4, 6] and see when the function exits.'},
                           {'level': 3,
                            'content': 'Focus on whether the result should be returned during collection or after '
                                       'collection.'}]},
                {'exercise_number': 10,
                 'title': 'Build Squares',
                 'description': 'This function should build a list of square numbers, but the accumulator is reset '
                                'inside the loop.',
                 'expected_behaviour': 'The function should return a list containing the square of each number.',
                 'starter_code': 'def build_squares(numbers):\n'
                                 '    squares = []\n'
                                 '    for number in numbers:\n'
                                 '        squares = []\n'
                                 '        squares.append(number * number)\n'
                                 '    return squares\n',
                 'test_code': 'assert build_squares([1, 2, 3]) == [1, 4, 9]\n'
                              'assert build_squares([4]) == [16]\n'
                              'assert build_squares([]) == []\n',
                 'difficulty': 'Hard',
                 'bug_type': 'Accumulator reset',
                 'learning_goal': 'Understand that an accumulator should usually be initialised before a loop, not '
                                  'reset during each iteration.',
                 'common_misconception': 'The learner may not notice that a variable is being re-created each time the '
                                         'loop runs.',
                 'bug_explanation': 'The bug was that the result list was reset on every iteration, so earlier squares '
                                    'were lost. The list needed to keep its previous values while the loop continued.',
                 'hints': [{'level': 1, 'content': 'Think about whether the list remembers earlier loop results.'},
                           {'level': 2, 'content': 'Trace the values stored after the first and second iterations.'},
                           {'level': 3,
                            'content': 'Focus on which line creates the accumulator and how often that line runs.'}]}]},
 {'name': 'Functions 🧩',
  'description': 'Practise debugging programs that use function definitions, parameters, return values, and '
                 'calculations.',
  'exercises': [{'exercise_number': 1,
                 'title': 'Return the Sum',
                 'description': 'This function should return the sum of two numbers, but it prints the result instead.',
                 'expected_behaviour': 'The function should return the sum of a and b.',
                 'starter_code': 'def add_numbers(a, b):\n    print(a + b)\n',
                 'test_code': 'assert add_numbers(2, 3) == 5\n'
                              'assert add_numbers(-1, 4) == 3\n'
                              'assert add_numbers(0, 0) == 0\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Return vs print',
                 'learning_goal': 'Understand the difference between displaying a value and returning it to the '
                                  'caller.',
                 'common_misconception': 'The learner may think that printing a value is the same as returning it from '
                                         'a function.',
                 'bug_explanation': 'The bug was that the function displayed the sum but did not return it. The tests '
                                    'needed a returned value to compare.',
                 'hints': [{'level': 1, 'content': 'Think about what the test code receives from the function.'},
                           {'level': 2,
                            'content': 'Check whether the function sends a value back or only displays one.'},
                           {'level': 3,
                            'content': 'Focus on the difference between output on the screen and a value returned to '
                                       'the caller.'}]},
                {'exercise_number': 2,
                 'title': 'Rectangle Area',
                 'description': 'This function should calculate the area of a rectangle, but it uses the wrong '
                                'operation.',
                 'expected_behaviour': 'The function should return width multiplied by height.',
                 'starter_code': 'def rectangle_area(width, height):\n    return width + height\n',
                 'test_code': 'assert rectangle_area(4, 5) == 20\n'
                              'assert rectangle_area(10, 2) == 20\n'
                              'assert rectangle_area(3, 3) == 9\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Calculation/operator',
                 'learning_goal': 'Practise checking that a formula uses the correct operation.',
                 'common_misconception': 'The learner may know the formula but not compare it carefully with the '
                                         'operator in the code.',
                 'bug_explanation': 'The bug was that the function added the dimensions instead of calculating area. '
                                    'The operation needed to match the rectangle area formula.',
                 'hints': [{'level': 1, 'content': 'Think about the formula described in the expected behaviour.'},
                           {'level': 2, 'content': 'Trace the calculation for width 4 and height 5.'},
                           {'level': 3,
                            'content': 'Focus on whether the operator in the return statement matches the formula.'}]},
                {'exercise_number': 3,
                 'title': 'Greeting Message',
                 'description': "This function should include the user's name in a greeting, but it returns a fixed "
                                'string.',
                 'expected_behaviour': 'The function should return a greeting containing the name passed as a '
                                       'parameter.',
                 'starter_code': 'def make_greeting(name):\n    return "Hello, name!"\n',
                 'test_code': 'assert make_greeting("Ana") == "Hello, Ana!"\n'
                              'assert make_greeting("Sam") == "Hello, Sam!"\n',
                 'difficulty': 'Easy',
                 'bug_type': 'String and variable misuse',
                 'learning_goal': 'Understand how to include a parameter value inside a returned string.',
                 'common_misconception': 'The learner may think that writing a variable name inside quotation marks '
                                         'uses the variable value.',
                 'bug_explanation': 'The bug was that the function returned the word name as plain text instead of '
                                    'using the value stored in the name parameter.',
                 'hints': [{'level': 1,
                            'content': 'Think about which part of the greeting should change for different inputs.'},
                           {'level': 2,
                            'content': 'Look at whether name is being treated as text or as a variable value.'},
                           {'level': 3, 'content': 'Focus on how Python treats words inside quotation marks.'}]},
                {'exercise_number': 4,
                 'title': 'Return Full Name',
                 'description': 'This function should return a full name, but it forgets the space between the names.',
                 'expected_behaviour': 'The function should return the first name and last name separated by a space.',
                 'starter_code': 'def full_name(first_name, last_name):\n    return first_name + last_name\n',
                 'test_code': 'assert full_name("Ana", "Onofrei") == "Ana Onofrei"\n'
                              'assert full_name("Sam", "Smith") == "Sam Smith"\n',
                 'difficulty': 'Easy',
                 'bug_type': 'String concatenation',
                 'learning_goal': 'Understand how fixed separator text can be included when joining strings.',
                 'common_misconception': 'The learner may join variable values without checking the exact formatting '
                                         'of the expected output.',
                 'bug_explanation': 'The bug was that the function joined the names directly, so the space between '
                                    'them was missing.',
                 'hints': [{'level': 1,
                            'content': 'Compare the actual output with the expected output character by character.'},
                           {'level': 2, 'content': 'Think about what should appear between the two names.'},
                           {'level': 3,
                            'content': 'Focus on the fixed text that needs to be included between the variables.'}]},
                {'exercise_number': 5,
                 'title': 'Calculate Square',
                 'description': 'This function should return the square of a number, but it doubles the number '
                                'instead.',
                 'expected_behaviour': 'The function should return the number multiplied by itself.',
                 'starter_code': 'def square(number):\n    return number * 2\n',
                 'test_code': 'assert square(3) == 9\nassert square(5) == 25\nassert square(0) == 0\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Calculation/operator',
                 'learning_goal': 'Understand the difference between doubling and squaring.',
                 'common_misconception': 'The learner may confuse multiplying by two with multiplying a value by '
                                         'itself.',
                 'bug_explanation': 'The bug was that the function doubled the number instead of calculating its '
                                    'square.',
                 'hints': [{'level': 1, 'content': 'Think about what square means mathematically.'},
                           {'level': 2, 'content': 'Trace the calculation for number 3.'},
                           {'level': 3,
                            'content': 'Focus on whether the number is being multiplied by itself or by a fixed '
                                       'value.'}]},
                {'exercise_number': 6,
                 'title': 'Calculate Average',
                 'description': 'This function should calculate the average of a list, but it divides by the wrong '
                                'number.',
                 'expected_behaviour': 'The function should return the sum of the numbers divided by how many numbers '
                                       'there are.',
                 'starter_code': 'def calculate_average(numbers):\n    total = sum(numbers)\n    return total / 2\n',
                 'test_code': 'assert calculate_average([2, 4, 6]) == 4\n'
                              'assert calculate_average([10, 20]) == 15\n'
                              'assert calculate_average([5]) == 5\n',
                 'difficulty': 'Medium',
                 'bug_type': 'Calculation/generalisation',
                 'learning_goal': 'Understand that a calculation should work for inputs of different lengths.',
                 'common_misconception': 'The learner may hard-code a value that works for one example but not for all '
                                         'cases.',
                 'bug_explanation': 'The bug was that the function always divided by 2. The average needs to divide by '
                                    'the number of values in the list.',
                 'hints': [{'level': 1, 'content': 'Think about whether the denominator should always be the same.'},
                           {'level': 2, 'content': 'Trace the examples with one, two, and three numbers.'},
                           {'level': 3, 'content': 'Focus on what value represents how many numbers were provided.'}]},
                {'exercise_number': 7,
                 'title': 'Use Default Greeting',
                 'description': 'This function should use a default greeting when no greeting is given, but the '
                                'default is not handled correctly.',
                 'expected_behaviour': "The function should return 'Hello, name!' when greeting is None, otherwise it "
                                       'should use the given greeting.',
                 'starter_code': 'def greet_user(name, greeting=None):\n'
                                 '    if greeting:\n'
                                 '        return greeting + ", " + name + "!"\n'
                                 '    else:\n'
                                 '        return greeting + ", " + name + "!"\n',
                 'test_code': 'assert greet_user("Ana") == "Hello, Ana!"\n'
                              'assert greet_user("Sam", "Hi") == "Hi, Sam!"\n'
                              'assert greet_user("Alex", "Welcome") == "Welcome, Alex!"\n',
                 'difficulty': 'Medium',
                 'bug_type': 'Default parameter handling',
                 'learning_goal': 'Understand how None should be handled before using a parameter as a string.',
                 'common_misconception': 'The learner may assume the default value behaves like text even when it is '
                                         'None.',
                 'bug_explanation': 'The bug was that the else branch still tried to use the missing greeting value. '
                                    'When no greeting is provided, the function needs to use the default greeting '
                                    'text.',
                 'hints': [{'level': 1,
                            'content': 'Think about the value of greeting when the caller does not provide one.'},
                           {'level': 2, 'content': "Trace the else branch for greet_user('Ana')."},
                           {'level': 3,
                            'content': 'Focus on whether the branch for a missing greeting uses a real string '
                                       'value.'}]},
                {'exercise_number': 8,
                 'title': 'Apply Discount',
                 'description': 'This function should apply a percentage discount, but it subtracts the percentage '
                                'number directly.',
                 'expected_behaviour': 'The function should return the price after the percentage discount has been '
                                       'applied.',
                 'starter_code': 'def apply_discount(price, discount_percent):\n    return price - discount_percent\n',
                 'test_code': 'assert apply_discount(100, 10) == 90\n'
                              'assert apply_discount(50, 20) == 40\n'
                              'assert apply_discount(80, 25) == 60\n',
                 'difficulty': 'Medium',
                 'bug_type': 'Percentage calculation',
                 'learning_goal': 'Understand how to calculate a percentage of a value before subtracting it.',
                 'common_misconception': 'The learner may treat a percentage number as if it were already the amount '
                                         'to subtract.',
                 'bug_explanation': 'The bug was that the function subtracted the percentage value directly. The '
                                    'discount amount needed to be calculated from the price first.',
                 'hints': [{'level': 1, 'content': 'Think about whether 20 means 20 pounds or 20 percent.'},
                           {'level': 2,
                            'content': 'Trace the example where the price is 50 and the discount is 20 percent.'},
                           {'level': 3, 'content': 'Focus on calculating the discount amount before subtracting it.'}]},
                {'exercise_number': 9,
                 'title': 'Calculate Final Price',
                 'description': 'This function should add VAT after applying a discount, but it applies the '
                                'calculation in the wrong order.',
                 'expected_behaviour': 'The function should subtract the discount first, then add VAT to the '
                                       'discounted price.',
                 'starter_code': 'def final_price(price, discount, vat_rate):\n'
                                 '    price_with_vat = price + (price * vat_rate / 100)\n'
                                 '    return price_with_vat - discount\n',
                 'test_code': 'assert final_price(100, 10, 20) == 108\n'
                              'assert final_price(50, 5, 10) == 49.5\n'
                              'assert final_price(200, 20, 5) == 189\n',
                 'difficulty': 'Hard',
                 'bug_type': 'Calculation order',
                 'learning_goal': 'Practise debugging multi-step calculations where the order affects the result.',
                 'common_misconception': 'The learner may perform all the right operations but apply them in an order '
                                         'that does not match the expected behaviour.',
                 'bug_explanation': 'The bug was that VAT was calculated before the discount was applied. The VAT '
                                    'needed to be based on the discounted price.',
                 'hints': [{'level': 1, 'content': 'Think about which amount VAT should be based on.'},
                           {'level': 2, 'content': 'Trace the first test using two separate steps.'},
                           {'level': 3,
                            'content': 'Focus on whether the intermediate value represents the discounted price or the '
                                       'original price.'}]},
                {'exercise_number': 10,
                 'title': 'Add Task',
                 'description': 'This function should start a fresh task list when none is provided, but it '
                                'accidentally reuses tasks from earlier calls.',
                 'expected_behaviour': 'The function should return a list containing the new task, without sharing '
                                       'default list data between separate calls.',
                 'starter_code': 'def add_task(task, tasks=[]):\n    tasks.append(task)\n    return tasks\n',
                 'test_code': 'assert add_task("write report") == ["write report"]\n'
                              'assert add_task("test app") == ["test app"]\n'
                              'assert add_task("commit code", []) == ["commit code"]\n',
                 'difficulty': 'Hard',
                 'bug_type': 'Mutable default argument',
                 'learning_goal': 'Understand that default list arguments can keep state between function calls.',
                 'common_misconception': 'The learner may assume a default list is recreated every time the function '
                                         'is called.',
                 'bug_explanation': 'The bug was that the default list was shared between calls, so earlier tasks '
                                    'stayed in the list. A fresh list should be created when no list is provided.',
                 'hints': [{'level': 1,
                            'content': 'Think about whether the default list is created once or every time the '
                                       'function runs.'},
                           {'level': 2, 'content': 'Trace the first two calls without passing the second argument.'},
                           {'level': 3,
                            'content': 'Focus on why the second call may remember data from the first call.'}]}]},
 {'name': 'Lists 📋',
  'description': 'Practise debugging programs that use lists, indexes, slicing, and list methods.',
  'exercises': [{'exercise_number': 1,
                 'title': 'Get the Last Item',
                 'description': 'This function should return the last item from a list, but the index is incorrect.',
                 'expected_behaviour': 'The function should return the final item in the list.',
                 'starter_code': 'def get_last_item(items):\n    return items[len(items)]\n',
                 'test_code': 'assert get_last_item(["a", "b", "c"]) == "c"\n'
                              'assert get_last_item([10, 20, 30]) == 30\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Index boundary',
                 'learning_goal': 'Understand that list indexes start at zero and end before the list length.',
                 'common_misconception': 'The learner may think the length of a list is also the last valid index.',
                 'bug_explanation': 'The bug was that the function used the list length as an index. The final item is '
                                    'one position before the length.',
                 'hints': [{'level': 1, 'content': 'Think about how Python numbers list positions.'},
                           {'level': 2, 'content': 'Compare the length of the list with the final valid index.'},
                           {'level': 3, 'content': 'Focus on why an index equal to the length is outside the list.'}]},
                {'exercise_number': 2,
                 'title': 'Get First Item',
                 'description': 'This function should return the first item in a list, but it returns the second item.',
                 'expected_behaviour': 'The function should return the first item in the list.',
                 'starter_code': 'def get_first_item(items):\n    return items[1]\n',
                 'test_code': 'assert get_first_item(["a", "b", "c"]) == "a"\n'
                              'assert get_first_item([10, 20, 30]) == 10\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Indexing',
                 'learning_goal': 'Understand zero-based indexing for list access.',
                 'common_misconception': 'The learner may count list positions from one rather than zero.',
                 'bug_explanation': 'The bug was that the function used the second position instead of the first. '
                                    'Python lists start at index zero.',
                 'hints': [{'level': 1, 'content': 'Think about the index of the first item in Python.'},
                           {'level': 2, 'content': "Trace the list ['a', 'b', 'c'] and identify each index."},
                           {'level': 3,
                            'content': 'Focus on whether the index points to the first or second element.'}]},
                {'exercise_number': 3,
                 'title': 'Remove the First Item',
                 'description': 'This function should remove the first item from a list, but it removes the last item '
                                'instead.',
                 'expected_behaviour': 'The function should return a new list without the first item.',
                 'starter_code': 'def remove_first(items):\n    return items[:-1]\n',
                 'test_code': 'assert remove_first([1, 2, 3]) == [2, 3]\n'
                              'assert remove_first(["a", "b", "c"]) == ["b", "c"]\n'
                              'assert remove_first([10]) == []\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Slicing direction',
                 'learning_goal': 'Understand how slice start and stop positions choose part of a list.',
                 'common_misconception': 'The learner may not distinguish between removing from the start and removing '
                                         'from the end.',
                 'bug_explanation': 'The bug was that the slice kept everything except the last item. The expected '
                                    'behaviour was to skip the first item instead.',
                 'hints': [{'level': 1, 'content': 'Think about which side of the list should be removed.'},
                           {'level': 2, 'content': 'Trace what items[:-1] returns for [1, 2, 3].'},
                           {'level': 3,
                            'content': 'Focus on whether the slice starts after the first item or stops before the '
                                       'last item.'}]},
                {'exercise_number': 4,
                 'title': 'List Length',
                 'description': 'This function should return the length of a list, but it subtracts one from the '
                                'result.',
                 'expected_behaviour': 'The function should return the number of items in the list.',
                 'starter_code': 'def list_length(items):\n    return len(items) - 1\n',
                 'test_code': 'assert list_length([1, 2, 3]) == 3\n'
                              'assert list_length(["a"]) == 1\n'
                              'assert list_length([]) == 0\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Length vs index',
                 'learning_goal': 'Understand the difference between a list length and the final index.',
                 'common_misconception': 'The learner may confuse the last index with the number of items.',
                 'bug_explanation': 'The bug was that the function returned the final-index style value instead of the '
                                    'actual count of items.',
                 'hints': [{'level': 1, 'content': 'Think about what length means for a list.'},
                           {'level': 2, 'content': 'Compare the length and the final index of a three-item list.'},
                           {'level': 3, 'content': 'Focus on whether the task asks for a count or an index.'}]},
                {'exercise_number': 5,
                 'title': 'Add First and Last',
                 'description': 'This function should add the first and last numbers in a list, but it uses the wrong '
                                'last index.',
                 'expected_behaviour': 'The function should return the sum of the first and last numbers.',
                 'starter_code': 'def add_first_and_last(numbers):\n    return numbers[0] + numbers[len(numbers)]\n',
                 'test_code': 'assert add_first_and_last([1, 2, 3]) == 4\n'
                              'assert add_first_and_last([10, 5]) == 15\n'
                              'assert add_first_and_last([7]) == 14\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Index boundary',
                 'learning_goal': 'Practise accessing the final element of a list safely.',
                 'common_misconception': 'The learner may use len(list) as an index when trying to access the last '
                                         'item.',
                 'bug_explanation': 'The bug was that the second index was outside the list. The last item must be '
                                    'accessed using a valid final position.',
                 'hints': [{'level': 1, 'content': 'Think about the position of the last item.'},
                           {'level': 2, 'content': 'Trace the indexes of [1, 2, 3].'},
                           {'level': 3, 'content': 'Focus on why the length itself is not a valid index.'}]},
                {'exercise_number': 6,
                 'title': 'Add Item to List',
                 'description': 'This function should add an item to a list and return the updated list, but it '
                                'returns the result of append.',
                 'expected_behaviour': 'The function should return the list after the new item has been added.',
                 'starter_code': 'def add_item(items, item):\n    return items.append(item)\n',
                 'test_code': 'shopping = ["milk", "bread"]\n'
                              'assert add_item(shopping, "eggs") == ["milk", "bread", "eggs"]\n'
                              'numbers = [1, 2]\n'
                              'assert add_item(numbers, 3) == [1, 2, 3]\n',
                 'difficulty': 'Medium',
                 'bug_type': 'List method return value',
                 'learning_goal': 'Understand that some list methods change a list in place instead of returning the '
                                  'changed list.',
                 'common_misconception': 'The learner may expect every method call to return the updated object.',
                 'bug_explanation': 'The bug was that append changed the list but returned None. The function needed '
                                    'to return the list after changing it.',
                 'hints': [{'level': 1,
                            'content': 'Think about whether the method returns a value or changes the list itself.'},
                           {'level': 2, 'content': 'Trace what happens to the list before and after append is called.'},
                           {'level': 3, 'content': 'Focus on what the return statement is actually returning.'}]},
                {'exercise_number': 7,
                 'title': 'Find the Maximum Value',
                 'description': 'This function should find the largest value in a list, but it fails when all values '
                                'are negative.',
                 'expected_behaviour': 'The function should return the largest number in the list.',
                 'starter_code': 'def find_maximum(numbers):\n'
                                 '    maximum = 0\n'
                                 '    for number in numbers:\n'
                                 '        if number > maximum:\n'
                                 '            maximum = number\n'
                                 '    return maximum\n',
                 'test_code': 'assert find_maximum([1, 5, 3]) == 5\n'
                              'assert find_maximum([-10, -3, -7]) == -3\n'
                              'assert find_maximum([0, -1, -2]) == 0\n',
                 'difficulty': 'Medium',
                 'bug_type': 'Initial value assumption',
                 'learning_goal': 'Understand how an initial value can bias a search through data.',
                 'common_misconception': 'The learner may choose zero as a default without checking whether zero is a '
                                         'possible or appropriate result.',
                 'bug_explanation': 'The bug was that the starting maximum of 0 was not part of some input lists and '
                                    'was larger than all negative values.',
                 'hints': [{'level': 1,
                            'content': 'Think about whether the starting value is always a valid candidate.'},
                           {'level': 2,
                            'content': 'Trace the list of negative numbers and watch whether maximum changes.'},
                           {'level': 3,
                            'content': 'Focus on how the initial maximum affects lists where every number is below '
                                       'zero.'}]},
                {'exercise_number': 8,
                 'title': 'Reverse a List',
                 'description': 'This function should return a reversed list, but the loop starts at an invalid index.',
                 'expected_behaviour': 'The function should return the items in reverse order.',
                 'starter_code': 'def reverse_list(items):\n'
                                 '    reversed_items = []\n'
                                 '    for i in range(len(items), -1, -1):\n'
                                 '        reversed_items.append(items[i])\n'
                                 '    return reversed_items\n',
                 'test_code': 'assert reverse_list([1, 2, 3]) == [3, 2, 1]\n'
                              'assert reverse_list(["a", "b"]) == ["b", "a"]\n'
                              'assert reverse_list([]) == []\n',
                 'difficulty': 'Medium',
                 'bug_type': 'Reverse indexing boundary',
                 'learning_goal': 'Practise reasoning about start and stop values when looping backwards.',
                 'common_misconception': 'The learner may start a backwards loop at the list length rather than the '
                                         'last valid index.',
                 'bug_explanation': 'The bug was that the first index used by the loop was outside the list. A reverse '
                                    'loop must begin at the final valid index.',
                 'hints': [{'level': 1, 'content': 'Think about the first index used when looping backwards.'},
                           {'level': 2, 'content': 'Trace range values for a three-item list.'},
                           {'level': 3,
                            'content': 'Focus on the difference between the list length and the highest valid '
                                       'index.'}]},
                {'exercise_number': 9,
                 'title': 'Remove Empty Strings',
                 'description': 'This function should remove empty strings from a list, but it changes the list while '
                                'looping through it.',
                 'expected_behaviour': 'The function should return a list containing only non-empty strings.',
                 'starter_code': 'def remove_empty_strings(words):\n'
                                 '    for word in words:\n'
                                 '        if word == "":\n'
                                 '            words.remove(word)\n'
                                 '    return words\n',
                 'test_code': 'assert remove_empty_strings(["a", "", "b", ""]) == ["a", "b"]\n'
                              'assert remove_empty_strings(["", "", "hello"]) == ["hello"]\n'
                              'assert remove_empty_strings(["x", "y"]) == ["x", "y"]\n',
                 'difficulty': 'Hard',
                 'bug_type': 'Mutation during iteration',
                 'learning_goal': 'Understand why modifying a list while looping through it can skip items.',
                 'common_misconception': 'The learner may not realise that removing items changes the positions that '
                                         'the loop is using.',
                 'bug_explanation': 'The bug was that the list was changed while the loop was still using it, which '
                                    'could cause empty strings to be skipped.',
                 'hints': [{'level': 1,
                            'content': 'Think about what happens to item positions after one item is removed.'},
                           {'level': 2, 'content': 'Trace the list with two empty strings next to each other.'},
                           {'level': 3,
                            'content': 'Focus on whether it would be safer to build a new result instead of changing '
                                       'the current list during the loop.'}]},
                {'exercise_number': 10,
                 'title': 'Create Updated List',
                 'description': 'This function should return a changed copy of a list, but it changes the original '
                                'list too.',
                 'expected_behaviour': 'The function should return a new list with the item added, while leaving the '
                                       'original list unchanged.',
                 'starter_code': 'def copy_and_add(items, item):\n'
                                 '    new_items = items\n'
                                 '    new_items.append(item)\n'
                                 '    return new_items\n',
                 'test_code': 'original = [1, 2]\n'
                              'result = copy_and_add(original, 3)\n'
                              'assert result == [1, 2, 3]\n'
                              'assert original == [1, 2]\n'
                              'words = ["a"]\n'
                              'new_words = copy_and_add(words, "b")\n'
                              'assert new_words == ["a", "b"]\n'
                              'assert words == ["a"]\n',
                 'difficulty': 'Hard',
                 'bug_type': 'Aliasing/mutability',
                 'learning_goal': 'Understand that assigning a list to a new variable does not automatically create an '
                                  'independent copy.',
                 'common_misconception': 'The learner may think new_items and items are separate lists because they '
                                         'have different variable names.',
                 'bug_explanation': 'The bug was that both variables referred to the same list, so appending through '
                                    'one variable changed the original list too.',
                 'hints': [{'level': 1,
                            'content': 'Think about whether the new variable stores a new list or the same list.'},
                           {'level': 2, 'content': 'Trace what happens to original after append is called.'},
                           {'level': 3,
                            'content': 'Focus on the difference between another name for the same list and a real '
                                       'copy.'}]}]},
 {'name': 'Dictionaries 🔑',
  'description': 'Practise debugging programs that use dictionary keys, values, updates, and lookups.',
  'exercises': [{'exercise_number': 1,
                 'title': 'Get Student Mark',
                 'description': "This function should return a learner's mark from a dictionary, but it uses the wrong "
                                'key.',
                 'expected_behaviour': "The function should return the value stored under the 'mark' key.",
                 'starter_code': 'def get_student_mark(student):\n    return student["score"]\n',
                 'test_code': 'assert get_student_mark({"name": "Ana", "mark": 75}) == 75\n'
                              'assert get_student_mark({"name": "Sam", "mark": 60}) == 60\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Dictionary key lookup',
                 'learning_goal': 'Understand that dictionary lookups must use keys that actually exist in the data.',
                 'common_misconception': 'The learner may assume similar key names are interchangeable.',
                 'bug_explanation': 'The bug was that the function looked for a key that was not present. It needed to '
                                    'use the key used by the input dictionaries.',
                 'hints': [{'level': 1, 'content': 'Think about which key is shown in the example dictionaries.'},
                           {'level': 2, 'content': 'Compare the key used in the code with the keys in the test data.'},
                           {'level': 3,
                            'content': 'Focus on whether the lookup uses the name of the stored value or the actual '
                                       'dictionary key.'}]},
                {'exercise_number': 2,
                 'title': 'Get User Email',
                 'description': "This function should return a user's email address, but it returns the username "
                                'instead.',
                 'expected_behaviour': "The function should return the value stored under the 'email' key.",
                 'starter_code': 'def get_user_email(user):\n    return user["username"]\n',
                 'test_code': 'assert get_user_email({"username": "ana", "email": "ana@example.com"}) == '
                              '"ana@example.com"\n'
                              'assert get_user_email({"username": "sam", "email": "sam@example.com"}) == '
                              '"sam@example.com"\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Dictionary key lookup',
                 'learning_goal': 'Practise selecting the dictionary key that matches the expected value.',
                 'common_misconception': 'The learner may focus on a familiar key rather than the value the function '
                                         'is meant to return.',
                 'bug_explanation': 'The bug was that the function returned the username value instead of the email '
                                    'value.',
                 'hints': [{'level': 1, 'content': 'Think about which value the function is meant to return.'},
                           {'level': 2, 'content': 'Compare the expected output with the available dictionary values.'},
                           {'level': 3, 'content': 'Focus on the key that points to the email address.'}]},
                {'exercise_number': 3,
                 'title': 'Add New User',
                 'description': 'This function should add a new user to a dictionary, but it stores the wrong value.',
                 'expected_behaviour': 'The function should add the username as the key and the email as the value.',
                 'starter_code': 'def add_user(users, username, email):\n'
                                 '    users[username] = username\n'
                                 '    return users\n',
                 'test_code': 'assert add_user({}, "ana", "ana@example.com") == {"ana": "ana@example.com"}\n'
                              'assert add_user({"sam": "sam@example.com"}, "alex", "alex@example.com") == {"sam": '
                              '"sam@example.com", "alex": "alex@example.com"}\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Dictionary assignment',
                 'learning_goal': 'Understand the difference between a dictionary key and its stored value.',
                 'common_misconception': 'The learner may reuse the key variable as the value without checking the '
                                         'expected mapping.',
                 'bug_explanation': 'The bug was that the dictionary stored the username as both key and value. The '
                                    'value needed to be the email address.',
                 'hints': [{'level': 1,
                            'content': 'Think about what should be on the left and right side of the mapping.'},
                           {'level': 2, 'content': 'Trace the expected dictionary after adding ana.'},
                           {'level': 3, 'content': 'Focus on what value is assigned to users[username].'}]},
                {'exercise_number': 4,
                 'title': 'Update Stock Quantity',
                 'description': 'This function should increase the stock quantity for an item, but it replaces the '
                                'quantity instead.',
                 'expected_behaviour': 'The function should add the new quantity to the existing stock value.',
                 'starter_code': 'def update_stock(stock, item, quantity):\n'
                                 '    stock[item] = quantity\n'
                                 '    return stock\n',
                 'test_code': 'assert update_stock({"apples": 10}, "apples", 5) == {"apples": 15}\n'
                              'assert update_stock({"pens": 3}, "pens", 2) == {"pens": 5}\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Dictionary update logic',
                 'learning_goal': 'Understand when a dictionary assignment should use the existing value.',
                 'common_misconception': 'The learner may replace a value when the expected behaviour says to increase '
                                         'it.',
                 'bug_explanation': 'The bug was that the new quantity replaced the old one. The update needed to '
                                    'combine the existing quantity with the new quantity.',
                 'hints': [{'level': 1, 'content': 'Think about whether the old stock value should disappear.'},
                           {'level': 2, 'content': 'Trace the apples example before and after the update.'},
                           {'level': 3, 'content': 'Focus on whether the assignment uses the existing stock amount.'}]},
                {'exercise_number': 5,
                 'title': 'Check Key Exists',
                 'description': 'This function should check whether a key exists in a dictionary, but it checks the '
                                'values instead.',
                 'expected_behaviour': 'The function should return True if the key exists in the dictionary.',
                 'starter_code': 'def has_key(data, key):\n    return key in data.values()\n',
                 'test_code': 'assert has_key({"name": "Ana", "mark": 75}, "name") == True\n'
                              'assert has_key({"name": "Ana", "mark": 75}, "email") == False\n'
                              'assert has_key({"a": 1, "b": 2}, "b") == True\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Keys vs values',
                 'learning_goal': 'Understand the difference between searching dictionary keys and dictionary values.',
                 'common_misconception': 'The learner may not notice which part of the dictionary is being searched.',
                 'bug_explanation': 'The bug was that the function searched the values rather than the keys. The '
                                    'expected behaviour was about whether the key exists.',
                 'hints': [{'level': 1,
                            'content': 'Think about whether the input named key should be compared with keys or '
                                       'values.'},
                           {'level': 2, 'content': "Trace the dictionary {'name': 'Ana', 'mark': 75}."},
                           {'level': 3,
                            'content': 'Focus on what data.values() contains compared with the dictionary keys.'}]},
                {'exercise_number': 6,
                 'title': 'Count Word Frequencies',
                 'description': 'This function should count how many times each word appears, but repeated words are '
                                'not counted correctly.',
                 'expected_behaviour': 'The function should return a dictionary where each word maps to its frequency.',
                 'starter_code': 'def count_words(words):\n'
                                 '    counts = {}\n'
                                 '    for word in words:\n'
                                 '        counts[word] = 1\n'
                                 '    return counts\n',
                 'test_code': 'assert count_words(["cat", "dog", "cat"]) == {"cat": 2, "dog": 1}\n'
                              'assert count_words(["a", "a", "a"]) == {"a": 3}\n'
                              'assert count_words([]) == {}\n',
                 'difficulty': 'Medium',
                 'bug_type': 'Dictionary accumulation',
                 'learning_goal': 'Understand how to update an existing dictionary value instead of resetting it.',
                 'common_misconception': 'The learner may set a count to one for every occurrence without checking '
                                         'whether the word has appeared before.',
                 'bug_explanation': 'The bug was that each repeated word reset its count to one. Existing counts '
                                    'needed to increase when the word appeared again.',
                 'hints': [{'level': 1, 'content': 'Think about what should happen the second time a word appears.'},
                           {'level': 2, 'content': "Trace the list ['cat', 'dog', 'cat'] through the loop."},
                           {'level': 3,
                            'content': 'Focus on whether the code remembers a previous count before assigning the new '
                                       'one.'}]},
                {'exercise_number': 7,
                 'title': 'Get All Product Names',
                 'description': 'This function should return product names from a dictionary, but it returns the '
                                'dictionary keys instead.',
                 'expected_behaviour': 'The function should return a list of product name values.',
                 'starter_code': 'def get_product_names(products):\n'
                                 '    names = []\n'
                                 '    for product_id in products:\n'
                                 '        names.append(product_id)\n'
                                 '    return names\n',
                 'test_code': 'products = {1: "Laptop", 2: "Mouse", 3: "Keyboard"}\n'
                              'assert get_product_names(products) == ["Laptop", "Mouse", "Keyboard"]\n',
                 'difficulty': 'Medium',
                 'bug_type': 'Dictionary iteration',
                 'learning_goal': 'Understand that looping over a dictionary directly gives keys by default.',
                 'common_misconception': 'The learner may expect a dictionary loop to give values automatically.',
                 'bug_explanation': 'The bug was that the loop collected product IDs instead of product names. The '
                                    'names are the dictionary values.',
                 'hints': [{'level': 1, 'content': 'Think about what a direct loop over a dictionary produces.'},
                           {'level': 2, 'content': 'Trace the first loop value for the products dictionary.'},
                           {'level': 3, 'content': 'Focus on whether the list should collect keys or values.'}]},
                {'exercise_number': 8,
                 'title': 'Merge Score Dictionaries',
                 'description': 'This function should merge two score dictionaries, but it overwrites existing scores '
                                'instead of adding them.',
                 'expected_behaviour': 'The function should combine scores. If a name appears in both dictionaries, '
                                       'the scores should be added together.',
                 'starter_code': 'def merge_scores(scores_a, scores_b):\n'
                                 '    merged = scores_a.copy()\n'
                                 '    for name, score in scores_b.items():\n'
                                 '        merged[name] = score\n'
                                 '    return merged\n',
                 'test_code': 'assert merge_scores({"Ana": 5}, {"Ana": 3}) == {"Ana": 8}\n'
                              'assert merge_scores({"Ana": 5}, {"Sam": 4}) == {"Ana": 5, "Sam": 4}\n'
                              'assert merge_scores({"A": 1, "B": 2}, {"B": 3}) == {"A": 1, "B": 5}\n',
                 'difficulty': 'Medium',
                 'bug_type': 'Dictionary merge logic',
                 'learning_goal': 'Understand how duplicate keys should be handled when combining dictionaries.',
                 'common_misconception': 'The learner may overwrite a value without checking the rule for existing '
                                         'keys.',
                 'bug_explanation': 'The bug was that a score from the second dictionary replaced an existing score. '
                                    'Matching names needed their scores combined.',
                 'hints': [{'level': 1, 'content': 'Think about what should happen when the same name appears twice.'},
                           {'level': 2, 'content': 'Trace the Ana example and compare the old and new scores.'},
                           {'level': 3,
                            'content': 'Focus on whether the assignment should replace a value or use the existing '
                                       'value too.'}]},
                {'exercise_number': 9,
                 'title': 'Total Basket Cost',
                 'description': 'This function should calculate the total cost of a basket, but it adds the item names '
                                'instead of the prices.',
                 'expected_behaviour': 'The function should return the sum of all prices in the basket dictionary.',
                 'starter_code': 'def total_basket_cost(basket):\n'
                                 '    total = 0\n'
                                 '    for item in basket:\n'
                                 '        total = total + item\n'
                                 '    return total\n',
                 'test_code': 'assert total_basket_cost({"apple": 1, "bread": 2, "milk": 3}) == 6\n'
                              'assert total_basket_cost({"pen": 2, "notebook": 5}) == 7\n'
                              'assert total_basket_cost({}) == 0\n',
                 'difficulty': 'Hard',
                 'bug_type': 'Keys vs values in calculation',
                 'learning_goal': 'Understand that dictionary calculations often need values rather than keys.',
                 'common_misconception': 'The learner may forget that looping over a dictionary gives keys by default.',
                 'bug_explanation': 'The bug was that the total tried to add the item names instead of the prices. The '
                                    'prices are stored as dictionary values.',
                 'hints': [{'level': 1, 'content': 'Think about what part of the dictionary contains the numbers.'},
                           {'level': 2, 'content': "Trace the first loop value when the basket is {'apple': 1}."},
                           {'level': 3, 'content': 'Focus on whether total is adding a key or its associated value.'}]},
                {'exercise_number': 10,
                 'title': 'Get User City',
                 'description': 'This function should return the city from a nested dictionary, but it looks at the '
                                'wrong level.',
                 'expected_behaviour': 'The function should return the city stored inside the address dictionary.',
                 'starter_code': 'def get_user_city(user):\n    return user["city"]\n',
                 'test_code': 'assert get_user_city({"name": "Ana", "address": {"city": "Birmingham"}}) == '
                              '"Birmingham"\n'
                              'assert get_user_city({"name": "Sam", "address": {"city": "Stafford"}}) == "Stafford"\n',
                 'difficulty': 'Hard',
                 'bug_type': 'Nested dictionary access',
                 'learning_goal': 'Understand how to access values inside nested dictionaries step by step.',
                 'common_misconception': 'The learner may look for a key at the top level even when it is stored '
                                         'inside another dictionary.',
                 'bug_explanation': 'The bug was that the function looked for city directly on the user dictionary. '
                                    'The city was stored inside the nested address dictionary.',
                 'hints': [{'level': 1, 'content': 'Think about where the city key appears in the example input.'},
                           {'level': 2, 'content': 'Trace the structure one dictionary level at a time.'},
                           {'level': 3,
                            'content': 'Focus on whether the lookup reaches the nested address data before looking for '
                                       'city.'}]}]},
 {'name': 'String Manipulation ✏️',
  'description': 'Practise debugging programs that use strings, indexing, methods, and text processing.',
  'exercises': [{'exercise_number': 1,
                 'title': 'Get First Character',
                 'description': 'This function should return the first character of a string, but it returns the '
                                'second character.',
                 'expected_behaviour': 'The function should return the first character in the text.',
                 'starter_code': 'def first_character(text):\n    return text[1]\n',
                 'test_code': 'assert first_character("Python") == "P"\n'
                              'assert first_character("CodeGuide") == "C"\n'
                              'assert first_character("a") == "a"\n',
                 'difficulty': 'Easy',
                 'bug_type': 'String indexing',
                 'learning_goal': 'Understand zero-based indexing for string characters.',
                 'common_misconception': 'The learner may count character positions from one instead of zero.',
                 'bug_explanation': 'The bug was that the function used the second character position instead of the '
                                    'first.',
                 'hints': [{'level': 1, 'content': 'Think about the index of the first character in Python.'},
                           {'level': 2, 'content': 'Trace the indexes in the string Python.'},
                           {'level': 3,
                            'content': 'Focus on whether the selected index points to the first or second '
                                       'character.'}]},
                {'exercise_number': 2,
                 'title': 'Make Text Lowercase',
                 'description': 'This function should convert text to lowercase, but it uses the wrong string method.',
                 'expected_behaviour': 'The function should return the text in lowercase.',
                 'starter_code': 'def make_lowercase(text):\n    return text.upper()\n',
                 'test_code': 'assert make_lowercase("HELLO") == "hello"\n'
                              'assert make_lowercase("Python") == "python"\n'
                              'assert make_lowercase("code") == "code"\n',
                 'difficulty': 'Easy',
                 'bug_type': 'String method choice',
                 'learning_goal': 'Understand that different string methods transform text in different ways.',
                 'common_misconception': 'The learner may choose a familiar method without checking the direction of '
                                         'the transformation.',
                 'bug_explanation': 'The bug was that the function converted text in the opposite direction from the '
                                    'expected behaviour.',
                 'hints': [{'level': 1,
                            'content': 'Think about whether the text should become uppercase or lowercase.'},
                           {'level': 2, 'content': 'Trace the output for the input Python.'},
                           {'level': 3, 'content': 'Focus on the string method used in the return statement.'}]},
                {'exercise_number': 3,
                 'title': 'Add Exclamation Mark',
                 'description': 'This function should add an exclamation mark to the end of a string, but it adds it '
                                'to the beginning.',
                 'expected_behaviour': 'The function should return the text followed by an exclamation mark.',
                 'starter_code': 'def add_exclamation(text):\n    return "!" + text\n',
                 'test_code': 'assert add_exclamation("Hello") == "Hello!"\n'
                              'assert add_exclamation("CodeGuide") == "CodeGuide!"\n'
                              'assert add_exclamation("") == "!"\n',
                 'difficulty': 'Easy',
                 'bug_type': 'String concatenation order',
                 'learning_goal': 'Understand that the order of concatenation affects the final text.',
                 'common_misconception': 'The learner may include the right characters but place them in the wrong '
                                         'order.',
                 'bug_explanation': 'The bug was that the exclamation mark was joined before the text instead of after '
                                    'it.',
                 'hints': [{'level': 1, 'content': 'Think about where the exclamation mark should appear.'},
                           {'level': 2, 'content': 'Compare the actual order with the expected output.'},
                           {'level': 3, 'content': 'Focus on which string appears first in the concatenation.'}]},
                {'exercise_number': 4,
                 'title': 'Count Vowels',
                 'description': 'This function should count vowels in a string, but it ignores uppercase vowels.',
                 'expected_behaviour': 'The function should count both lowercase and uppercase vowels.',
                 'starter_code': 'def count_vowels(text):\n'
                                 '    count = 0\n'
                                 '    vowels = "aeiou"\n'
                                 '    for character in text:\n'
                                 '        if character in vowels:\n'
                                 '            count = count + 1\n'
                                 '    return count\n',
                 'test_code': 'assert count_vowels("hello") == 2\n'
                              'assert count_vowels("Ana") == 2\n'
                              'assert count_vowels("PYTHON") == 1\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Case sensitivity',
                 'learning_goal': 'Understand that uppercase and lowercase characters are different unless normalised.',
                 'common_misconception': 'The learner may assume Python treats letters as the same regardless of case.',
                 'bug_explanation': 'The bug was that only lowercase vowels were recognised. The check needed to '
                                    'handle uppercase vowels too.',
                 'hints': [{'level': 1, 'content': 'Think about whether A and a are equal in Python.'},
                           {'level': 2, 'content': 'Trace the input Ana character by character.'},
                           {'level': 3, 'content': 'Focus on whether the comparison handles both cases.'}]},
                {'exercise_number': 5,
                 'title': 'Reverse Text',
                 'description': 'This function should reverse a string, but the slice direction is wrong.',
                 'expected_behaviour': 'The function should return the text in reverse order.',
                 'starter_code': 'def reverse_text(text):\n    return text[::1]\n',
                 'test_code': 'assert reverse_text("abc") == "cba"\n'
                              'assert reverse_text("Code") == "edoC"\n'
                              'assert reverse_text("") == ""\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Slice step',
                 'learning_goal': 'Understand how slice steps control direction through a string.',
                 'common_misconception': 'The learner may use slicing syntax without checking whether the step moves '
                                         'forwards or backwards.',
                 'bug_explanation': 'The bug was that the slice moved through the string in the original direction '
                                    'instead of reverse direction.',
                 'hints': [{'level': 1, 'content': 'Think about the direction the slice should move.'},
                           {'level': 2, 'content': 'Trace what text[::1] does to abc.'},
                           {'level': 3, 'content': 'Focus on the step part of the slice.'}]},
                {'exercise_number': 6,
                 'title': 'Check Palindrome',
                 'description': 'This function should check whether text is a palindrome, but it is case-sensitive.',
                 'expected_behaviour': 'The function should return True if the text reads the same forwards and '
                                       'backwards, ignoring case.',
                 'starter_code': 'def is_palindrome(text):\n    return text == text[::-1]\n',
                 'test_code': 'assert is_palindrome("level") == True\n'
                              'assert is_palindrome("Level") == True\n'
                              'assert is_palindrome("python") == False\n',
                 'difficulty': 'Medium',
                 'bug_type': 'Case normalisation',
                 'learning_goal': 'Understand why text may need to be normalised before comparison.',
                 'common_misconception': 'The learner may reverse the text correctly but forget that case differences '
                                         'affect equality.',
                 'bug_explanation': 'The bug was that the comparison treated uppercase and lowercase letters as '
                                    'different. The text needed to be compared in a consistent case.',
                 'hints': [{'level': 1, 'content': 'Think about whether Level and leveL are equal as written.'},
                           {'level': 2, 'content': 'Trace the reversed version of Level.'},
                           {'level': 3,
                            'content': 'Focus on whether both sides of the comparison are normalised first.'}]},
                {'exercise_number': 7,
                 'title': 'Capitalise First Letter',
                 'description': 'This function should capitalise only the first letter, but it changes the whole '
                                'string.',
                 'expected_behaviour': 'The function should return the text with only the first character changed to '
                                       'uppercase.',
                 'starter_code': 'def capitalise_first(text):\n    return text.upper()\n',
                 'test_code': 'assert capitalise_first("python") == "Python"\n'
                              'assert capitalise_first("codeGuide") == "CodeGuide"\n'
                              'assert capitalise_first("a") == "A"\n',
                 'difficulty': 'Medium',
                 'bug_type': 'String slicing and methods',
                 'learning_goal': 'Understand how to transform part of a string without changing all of it.',
                 'common_misconception': 'The learner may use a whole-string method when only one character should '
                                         'change.',
                 'bug_explanation': 'The bug was that the entire string was converted to uppercase instead of just the '
                                    'first character.',
                 'hints': [{'level': 1, 'content': 'Think about which part of the string should change.'},
                           {'level': 2, 'content': 'Compare codeGuide with the expected CodeGuide.'},
                           {'level': 3,
                            'content': 'Focus on separating the first character from the rest of the string.'}]},
                {'exercise_number': 8,
                 'title': 'Count Words',
                 'description': 'This function should count words in a sentence, but it struggles with extra spaces.',
                 'expected_behaviour': 'The function should return the number of words in the text, ignoring extra '
                                       'spaces.',
                 'starter_code': 'def count_words_in_text(text):\n    words = text.split(" ")\n    return len(words)\n',
                 'test_code': 'assert count_words_in_text("hello world") == 2\n'
                              'assert count_words_in_text("Python   is fun") == 3\n'
                              'assert count_words_in_text("  one word  ") == 2\n',
                 'difficulty': 'Medium',
                 'bug_type': 'String splitting',
                 'learning_goal': 'Understand how different split behaviour handles repeated whitespace.',
                 'common_misconception': 'The learner may split on a single space without considering extra spaces at '
                                         'the start, end, or middle.',
                 'bug_explanation': 'The bug was that splitting on one literal space created empty strings for extra '
                                    'spaces. The word count needed to ignore those empty pieces.',
                 'hints': [{'level': 1, 'content': 'Think about what extra spaces create when the text is split.'},
                           {'level': 2, 'content': "Trace the result of splitting 'Python   is fun'."},
                           {'level': 3, 'content': 'Focus on whether empty strings are being counted as words.'}]},
                {'exercise_number': 9,
                 'title': 'Remove Spaces',
                 'description': 'This function should remove all spaces from text, but it only removes spaces at the '
                                'beginning and end.',
                 'expected_behaviour': 'The function should return the text with all spaces removed.',
                 'starter_code': 'def remove_spaces(text):\n    return text.strip()\n',
                 'test_code': 'assert remove_spaces("hello world") == "helloworld"\n'
                              'assert remove_spaces(" a b c ") == "abc"\n'
                              'assert remove_spaces("Python") == "Python"\n',
                 'difficulty': 'Hard',
                 'bug_type': 'String method behaviour',
                 'learning_goal': 'Understand the difference between trimming edge whitespace and removing characters '
                                  'throughout a string.',
                 'common_misconception': 'The learner may think strip removes all matching characters everywhere.',
                 'bug_explanation': 'The bug was that strip only removed spaces from the edges of the string. Internal '
                                    'spaces also needed to be removed.',
                 'hints': [{'level': 1, 'content': 'Think about where the spaces are in each test case.'},
                           {'level': 2, 'content': "Trace what strip changes in ' a b c '."},
                           {'level': 3,
                            'content': 'Focus on whether the method affects only the edges or the whole string.'}]},
                {'exercise_number': 10,
                 'title': 'Mask Email Address',
                 'description': 'This function should hide the username part of an email address, but it hides the '
                                'domain instead.',
                 'expected_behaviour': 'The function should replace the username with stars and keep the domain.',
                 'starter_code': 'def mask_email(email):\n    parts = email.split("@")\n    return parts[0] + "@***"\n',
                 'test_code': 'assert mask_email("ana@example.com") == "***@example.com"\n'
                              'assert mask_email("sam@test.com") == "***@test.com"\n'
                              'assert mask_email("user@mail.co.uk") == "***@mail.co.uk"\n',
                 'difficulty': 'Hard',
                 'bug_type': 'String splitting and reconstruction',
                 'learning_goal': 'Understand how to keep the correct part of a split string when rebuilding output.',
                 'common_misconception': 'The learner may split the email correctly but keep the wrong side of the '
                                         'split.',
                 'bug_explanation': 'The bug was that the username was kept and the domain was hidden. The expected '
                                    'output needed the opposite.',
                 'hints': [{'level': 1, 'content': 'Think about which side of the @ symbol should remain visible.'},
                           {'level': 2, 'content': 'Trace the parts created by splitting ana@example.com.'},
                           {'level': 3,
                            'content': 'Focus on which part is reused when the masked email is rebuilt.'}]}]},
 {'name': 'Variables and Operators ➕',
  'description': 'Practise debugging programs that use variables, arithmetic operators, assignment, and operator '
                 'precedence.',
  'exercises': [{'exercise_number': 1,
                 'title': 'Multiply Numbers',
                 'description': 'This function should multiply two numbers, but it adds them instead.',
                 'expected_behaviour': 'The function should return a multiplied by b.',
                 'starter_code': 'def multiply_numbers(a, b):\n    return a + b\n',
                 'test_code': 'assert multiply_numbers(3, 4) == 12\n'
                              'assert multiply_numbers(5, 0) == 0\n'
                              'assert multiply_numbers(-2, 3) == -6\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Operator choice',
                 'learning_goal': 'Understand how the chosen arithmetic operator affects the result.',
                 'common_misconception': 'The learner may focus on the variables and overlook the operation between '
                                         'them.',
                 'bug_explanation': 'The bug was that the function used addition instead of the operation described by '
                                    'the expected behaviour.',
                 'hints': [{'level': 1, 'content': 'Think about the operation named in the function title.'},
                           {'level': 2, 'content': 'Trace the calculation for 3 and 4.'},
                           {'level': 3, 'content': 'Focus on the operator between the two variables.'}]},
                {'exercise_number': 2,
                 'title': 'Add Bonus Points',
                 'description': 'This function should add bonus points to a score, but the assignment expression is '
                                'written incorrectly.',
                 'expected_behaviour': 'The function should return the score after the bonus has been added.',
                 'starter_code': 'def add_bonus(score, bonus):\n    score =+ bonus\n    return score\n',
                 'test_code': 'assert add_bonus(10, 5) == 15\n'
                              'assert add_bonus(0, 3) == 3\n'
                              'assert add_bonus(-2, 4) == 2\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Assignment operator typo',
                 'learning_goal': 'Understand the difference between assigning a positive value and increasing an '
                                  'existing value.',
                 'common_misconception': 'The learner may think =+ behaves like +=.',
                 'bug_explanation': 'The bug was that the score was replaced by a positive version of the bonus '
                                    'instead of being increased by the bonus.',
                 'hints': [{'level': 1, 'content': 'Think about whether the old score is still being used.'},
                           {'level': 2, 'content': 'Trace score =+ bonus when score starts as 10.'},
                           {'level': 3, 'content': 'Focus on the order of the assignment and addition symbols.'}]},
                {'exercise_number': 3,
                 'title': 'Average Two Numbers',
                 'description': 'This function should calculate the average of two numbers, but it uses floor '
                                'division.',
                 'expected_behaviour': 'The function should return the average of a and b, including decimal values '
                                       'when needed.',
                 'starter_code': 'def average_two(a, b):\n    return (a + b) // 2\n',
                 'test_code': 'assert average_two(3, 4) == 3.5\n'
                              'assert average_two(10, 20) == 15\n'
                              'assert average_two(1, 2) == 1.5\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Division operator',
                 'learning_goal': 'Understand the difference between normal division and floor division.',
                 'common_misconception': 'The learner may not notice that two division operators can behave '
                                         'differently.',
                 'bug_explanation': 'The bug was that the calculation rounded down instead of keeping decimal '
                                    'averages.',
                 'hints': [{'level': 1, 'content': 'Think about whether an average can be a decimal.'},
                           {'level': 2, 'content': 'Trace the calculation for 3 and 4.'},
                           {'level': 3, 'content': 'Focus on the division operator used in the return statement.'}]},
                {'exercise_number': 4,
                 'title': 'Calculate Remainder',
                 'description': 'This function should return the remainder after division, but it returns the '
                                'quotient.',
                 'expected_behaviour': 'The function should return the remainder when number is divided by divisor.',
                 'starter_code': 'def get_remainder(number, divisor):\n    return number // divisor\n',
                 'test_code': 'assert get_remainder(10, 3) == 1\n'
                              'assert get_remainder(8, 4) == 0\n'
                              'assert get_remainder(14, 5) == 4\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Modulo vs division',
                 'learning_goal': 'Understand the difference between quotient and remainder operations.',
                 'common_misconception': 'The learner may know division but choose the wrong operator for remainders.',
                 'bug_explanation': 'The bug was that the function returned the whole-number quotient instead of the '
                                    'leftover remainder.',
                 'hints': [{'level': 1, 'content': 'Think about what remainder means after division.'},
                           {'level': 2, 'content': 'Trace 10 divided by 3 by hand.'},
                           {'level': 3,
                            'content': 'Focus on whether the operator gives the quotient or the leftover amount.'}]},
                {'exercise_number': 5,
                 'title': 'Convert Minutes to Hours',
                 'description': 'This function should convert minutes into hours as a decimal, but it rounds down.',
                 'expected_behaviour': 'The function should return minutes divided by 60 as a decimal value.',
                 'starter_code': 'def minutes_to_hours(minutes):\n    return minutes // 60\n',
                 'test_code': 'assert minutes_to_hours(60) == 1\n'
                              'assert minutes_to_hours(90) == 1.5\n'
                              'assert minutes_to_hours(30) == 0.5\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Floor division',
                 'learning_goal': 'Understand when floor division loses useful decimal information.',
                 'common_misconception': 'The learner may use integer-style division even when the expected result can '
                                         'be fractional.',
                 'bug_explanation': 'The bug was that the conversion rounded down instead of returning a decimal '
                                    'number of hours.',
                 'hints': [{'level': 1, 'content': 'Think about whether 90 minutes should be a whole number of hours.'},
                           {'level': 2, 'content': 'Trace the output for 30 minutes.'},
                           {'level': 3,
                            'content': 'Focus on whether the division keeps or removes the decimal part.'}]},
                {'exercise_number': 6,
                 'title': 'Swap Values',
                 'description': 'This function should swap two values, but both values become the same.',
                 'expected_behaviour': 'The function should return the two input values in the opposite order.',
                 'starter_code': 'def swap_values(a, b):\n    a = b\n    b = a\n    return a, b\n',
                 'test_code': 'assert swap_values(1, 2) == (2, 1)\nassert swap_values("x", "y") == ("y", "x")\n',
                 'difficulty': 'Medium',
                 'bug_type': 'Variable reassignment',
                 'learning_goal': 'Understand how reassignment can overwrite a value before it is saved.',
                 'common_misconception': 'The learner may not realise that the original value of a is lost after the '
                                         'first assignment.',
                 'bug_explanation': 'The bug was that the first assignment overwrote one of the values before it could '
                                    'be reused for the swap.',
                 'hints': [{'level': 1,
                            'content': 'Think about what happens to the original value of a after the first line.'},
                           {'level': 2, 'content': 'Trace a = 1 and b = 2 line by line.'},
                           {'level': 3,
                            'content': 'Focus on whether both original values are still available when the second '
                                       'assignment runs.'}]},
                {'exercise_number': 7,
                 'title': 'Calculate Total Cost',
                 'description': 'This function should apply a tax rate to the full subtotal, but the expression groups '
                                'the calculation incorrectly.',
                 'expected_behaviour': 'The function should return subtotal plus tax calculated from the subtotal.',
                 'starter_code': 'def total_cost(subtotal, tax_rate):\n'
                                 '    return (subtotal + tax_rate) / 100 * subtotal\n',
                 'test_code': 'assert total_cost(100, 20) == 120\n'
                              'assert total_cost(50, 10) == 55\n'
                              'assert total_cost(80, 25) == 100\n',
                 'difficulty': 'Medium',
                 'bug_type': 'Operator precedence',
                 'learning_goal': 'Understand how multiplication and division are grouped before addition.',
                 'common_misconception': 'The learner may be unsure when parentheses are needed to make a formula '
                                         'clearer.',
                 'bug_explanation': 'The bug was subtle formula grouping. The expression needed to clearly calculate '
                                    'tax from the subtotal and add it to the subtotal.',
                 'hints': [{'level': 1, 'content': 'Think about the two steps in the calculation.'},
                           {'level': 2, 'content': 'Trace the tax amount separately from the final total.'},
                           {'level': 3,
                            'content': 'Focus on whether the expression clearly matches subtotal plus calculated '
                                       'tax.'}]},
                {'exercise_number': 8,
                 'title': 'Calculate Percentage',
                 'description': 'This function should calculate a percentage of a value, but the order of operations '
                                'is wrong.',
                 'expected_behaviour': 'The function should return percent percent of value.',
                 'starter_code': 'def percentage_of(value, percent):\n    return value / percent * 100\n',
                 'test_code': 'assert percentage_of(200, 10) == 20\n'
                              'assert percentage_of(50, 20) == 10\n'
                              'assert percentage_of(80, 25) == 20\n',
                 'difficulty': 'Medium',
                 'bug_type': 'Percentage formula',
                 'learning_goal': 'Understand how to calculate a percentage amount from a value.',
                 'common_misconception': 'The learner may swap the direction of the division in a percentage formula.',
                 'bug_explanation': 'The bug was that the formula divided by the percentage instead of converting the '
                                    'percentage into a fraction of the value.',
                 'hints': [{'level': 1, 'content': 'Think about what 10 percent of 200 means.'},
                           {'level': 2, 'content': 'Trace the expected calculation in two steps.'},
                           {'level': 3,
                            'content': 'Focus on whether the percent is being converted into a fraction before using '
                                       'it.'}]},
                {'exercise_number': 9,
                 'title': 'Calculate Combined Result',
                 'description': 'This function should add two numbers first and then multiply the result, but the '
                                'expression relies on the wrong precedence.',
                 'expected_behaviour': 'The function should return (a + b) multiplied by c.',
                 'starter_code': 'def grouped_calculation(a, b, c):\n    return a + b * c\n',
                 'test_code': 'assert grouped_calculation(2, 3, 4) == 20\n'
                              'assert grouped_calculation(1, 1, 5) == 10\n'
                              'assert grouped_calculation(10, 0, 2) == 20\n',
                 'difficulty': 'Hard',
                 'bug_type': 'Operator precedence/grouping',
                 'learning_goal': 'Understand how parentheses can be needed to make the intended calculation happen '
                                  'first.',
                 'common_misconception': 'The learner may read the expression from left to right and forget that '
                                         'multiplication happens before addition.',
                 'bug_explanation': 'The bug was that multiplication happened before the addition, which did not match '
                                    'the expected grouping.',
                 'hints': [{'level': 1, 'content': 'Think about which operation should happen first.'},
                           {'level': 2, 'content': "Trace the expression using Python's normal order of operations."},
                           {'level': 3,
                            'content': 'Focus on whether the written expression groups the addition before the '
                                       'multiplication.'}]},
                {'exercise_number': 10,
                 'title': 'Update Wallet',
                 'description': 'This function should subtract a purchase amount from a balance and then add cashback, '
                                'but it applies the signs incorrectly.',
                 'expected_behaviour': 'The function should return balance minus purchase plus cashback.',
                 'starter_code': 'def update_wallet(balance, purchase, cashback):\n'
                                 '    return balance + purchase - cashback\n',
                 'test_code': 'assert update_wallet(100, 30, 5) == 75\n'
                              'assert update_wallet(50, 10, 0) == 40\n'
                              'assert update_wallet(20, 5, 2) == 17\n',
                 'difficulty': 'Hard',
                 'bug_type': 'Sign/order logic',
                 'learning_goal': 'Practise checking whether each part of a calculation should increase or decrease '
                                  'the result.',
                 'common_misconception': 'The learner may include all variables but attach the wrong sign to one or '
                                         'more of them.',
                 'bug_explanation': 'The bug was that the purchase increased the balance and cashback decreased it, '
                                    'which was the opposite of the expected meaning.',
                 'hints': [{'level': 1, 'content': 'Think about which amounts should make the balance go down or up.'},
                           {'level': 2, 'content': 'Trace the first test as a real wallet example.'},
                           {'level': 3, 'content': 'Focus on the sign before each variable in the expression.'}]}]},
 {'name': 'Input and Type Conversion 🔢',
  'description': 'Practise debugging programs that work with string inputs, numeric conversion, and simple validation.',
  'exercises': [{'exercise_number': 1,
                 'title': 'Add Number Strings',
                 'description': 'This function should add two numbers provided as strings, but it joins them as text.',
                 'expected_behaviour': 'The function should return the numeric sum of the two input strings.',
                 'starter_code': 'def add_number_strings(a, b):\n    return a + b\n',
                 'test_code': 'assert add_number_strings("2", "3") == 5\n'
                              'assert add_number_strings("10", "5") == 15\n'
                              'assert add_number_strings("0", "7") == 7\n',
                 'difficulty': 'Easy',
                 'bug_type': 'String-to-int conversion',
                 'learning_goal': 'Understand that values read as strings must be converted before numeric addition.',
                 'common_misconception': 'The learner may forget that + joins strings when both operands are text.',
                 'bug_explanation': 'The bug was that the function concatenated the string inputs rather than adding '
                                    'their numeric values.',
                 'hints': [{'level': 1, 'content': 'Think about whether the inputs are numbers or text.'},
                           {'level': 2, 'content': "Trace what '2' + '3' does in Python."},
                           {'level': 3, 'content': 'Focus on what type the values need to be before addition.'}]},
                {'exercise_number': 2,
                 'title': 'Next Year Age',
                 'description': 'This function should add one to an age given as text, but it mixes strings and '
                                'integers.',
                 'expected_behaviour': 'The function should return the age next year as an integer.',
                 'starter_code': 'def age_next_year(age_text):\n    return age_text + 1\n',
                 'test_code': 'assert age_next_year("20") == 21\n'
                              'assert age_next_year("0") == 1\n'
                              'assert age_next_year("49") == 50\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Type conversion before arithmetic',
                 'learning_goal': 'Understand that arithmetic with text inputs needs numeric conversion first.',
                 'common_misconception': 'The learner may treat a digit string as if it were already an integer.',
                 'bug_explanation': 'The bug was that the function tried to add a number to a string value. The age '
                                    'text needed to be interpreted as a number before arithmetic.',
                 'hints': [{'level': 1, 'content': 'Think about the type of age_text.'},
                           {'level': 2, 'content': "Trace what happens when the input is '20'."},
                           {'level': 3, 'content': 'Focus on when the value should become a number.'}]},
                {'exercise_number': 3,
                 'title': 'Format Price',
                 'description': 'This function should convert a price string to a float, but it converts it to an '
                                'integer.',
                 'expected_behaviour': 'The function should return the numeric price including decimal places.',
                 'starter_code': 'def parse_price(price_text):\n    return int(price_text)\n',
                 'test_code': 'assert parse_price("10.50") == 10.50\n'
                              'assert parse_price("3.99") == 3.99\n'
                              'assert parse_price("8") == 8.0\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Float conversion',
                 'learning_goal': 'Understand when decimal input needs float conversion rather than integer '
                                  'conversion.',
                 'common_misconception': 'The learner may use int for all numeric text without considering decimal '
                                         'values.',
                 'bug_explanation': 'The bug was that integer conversion could not represent prices with decimal '
                                    'places.',
                 'hints': [{'level': 1, 'content': 'Think about whether prices can contain decimals.'},
                           {'level': 2, 'content': "Trace what kind of number '10.50' represents."},
                           {'level': 3, 'content': 'Focus on which numeric type can keep decimal values.'}]},
                {'exercise_number': 4,
                 'title': 'Check Adult From Text',
                 'description': 'This function should check whether an age string represents an adult age, but it '
                                'compares text with a number.',
                 'expected_behaviour': 'The function should return True when the age is 18 or above.',
                 'starter_code': 'def is_adult(age_text):\n    return age_text >= 18\n',
                 'test_code': 'assert is_adult("18") == True\n'
                              'assert is_adult("21") == True\n'
                              'assert is_adult("17") == False\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Conversion before comparison',
                 'learning_goal': 'Understand that numeric comparisons require numeric values.',
                 'common_misconception': 'The learner may compare a string containing digits as if it were already a '
                                         'number.',
                 'bug_explanation': 'The bug was that the age was still text when it was compared with a number.',
                 'hints': [{'level': 1, 'content': 'Think about the type on each side of the comparison.'},
                           {'level': 2, 'content': "Trace the input '18' before the comparison."},
                           {'level': 3, 'content': 'Focus on whether the comparison is between two numeric values.'}]},
                {'exercise_number': 5,
                 'title': 'Read Yes or No',
                 'description': "This function should treat only 'yes' as True, but it treats any non-empty string as "
                                'True.',
                 'expected_behaviour': "The function should return True for 'yes' and False for 'no'.",
                 'starter_code': 'def yes_to_bool(answer):\n    return bool(answer)\n',
                 'test_code': 'assert yes_to_bool("yes") == True\n'
                              'assert yes_to_bool("no") == False\n'
                              'assert yes_to_bool("") == False\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Boolean conversion misconception',
                 'learning_goal': 'Understand that bool(non_empty_string) checks emptiness, not meaning.',
                 'common_misconception': "The learner may expect bool('no') to become False because of the word's "
                                         'meaning.',
                 'bug_explanation': "The bug was that any non-empty string became True, including 'no'. The function "
                                    'needed to check the actual text value.',
                 'hints': [{'level': 1, 'content': 'Think about what bool checks for a string.'},
                           {'level': 2, 'content': "Trace bool('no') in Python."},
                           {'level': 3,
                            'content': 'Focus on whether the code checks the meaning of the answer or only whether '
                                       'text exists.'}]},
                {'exercise_number': 6,
                 'title': 'Sum CSV Numbers',
                 'description': 'This function should sum comma-separated numbers, but it adds string parts to the '
                                'total.',
                 'expected_behaviour': 'The function should return the sum of all comma-separated numbers in the text.',
                 'starter_code': 'def sum_csv_numbers(text):\n'
                                 '    total = 0\n'
                                 '    for part in text.split(","):\n'
                                 '        total = total + part\n'
                                 '    return total\n',
                 'test_code': 'assert sum_csv_numbers("1,2,3") == 6\n'
                              'assert sum_csv_numbers("10,5") == 15\n'
                              'assert sum_csv_numbers("0") == 0\n',
                 'difficulty': 'Medium',
                 'bug_type': 'Conversion inside loop',
                 'learning_goal': 'Understand that each split string part may need conversion before accumulation.',
                 'common_misconception': 'The learner may convert the overall idea to numbers but forget each '
                                         'individual piece is still text.',
                 'bug_explanation': 'The bug was that the split pieces were strings when the loop tried to add them to '
                                    'a numeric total.',
                 'hints': [{'level': 1, 'content': 'Think about the type of each part after split.'},
                           {'level': 2, 'content': "Trace the first part from '1,2,3'."},
                           {'level': 3,
                            'content': 'Focus on when each piece should be converted before being added.'}]},
                {'exercise_number': 7,
                 'title': 'Compare Scores From Text',
                 'description': 'This function should return the higher numeric score, but it compares the scores as '
                                'strings.',
                 'expected_behaviour': 'The function should return the larger number after converting the inputs.',
                 'starter_code': 'def higher_score(score_a, score_b):\n'
                                 '    if score_a > score_b:\n'
                                 '        return int(score_a)\n'
                                 '    else:\n'
                                 '        return int(score_b)\n',
                 'test_code': 'assert higher_score("9", "10") == 10\n'
                              'assert higher_score("20", "3") == 20\n'
                              'assert higher_score("5", "5") == 5\n',
                 'difficulty': 'Medium',
                 'bug_type': 'Lexicographic comparison',
                 'learning_goal': 'Understand that strings are compared alphabetically, not numerically.',
                 'common_misconception': 'The learner may convert only the returned value and forget the comparison '
                                         'itself also needs numeric values.',
                 'bug_explanation': 'The bug was that the comparison happened while the scores were still strings. '
                                    'Numeric-looking strings can compare differently from numbers.',
                 'hints': [{'level': 1, 'content': "Think about whether '9' and '10' compare like 9 and 10."},
                           {'level': 2, 'content': 'Trace the comparison before the int conversion happens.'},
                           {'level': 3,
                            'content': 'Focus on the type of the values at the moment they are compared.'}]},
                {'exercise_number': 8,
                 'title': 'Parse Optional Quantity',
                 'description': 'This function should use 0 when the quantity text is empty, but it tries to convert '
                                'the empty string.',
                 'expected_behaviour': 'The function should return 0 for an empty quantity, otherwise the integer '
                                       'quantity.',
                 'starter_code': 'def parse_quantity(quantity_text):\n    return int(quantity_text)\n',
                 'test_code': 'assert parse_quantity("5") == 5\n'
                              'assert parse_quantity("") == 0\n'
                              'assert parse_quantity("12") == 12\n',
                 'difficulty': 'Medium',
                 'bug_type': 'Empty input handling',
                 'learning_goal': 'Understand that blank text needs to be handled before numeric conversion.',
                 'common_misconception': 'The learner may assume all inputs contain digits.',
                 'bug_explanation': 'The bug was that the function tried to convert an empty string into an integer. '
                                    'The empty case needed separate handling.',
                 'hints': [{'level': 1, 'content': 'Think about what int receives when the text is empty.'},
                           {'level': 2, 'content': 'Trace the empty-string test case first.'},
                           {'level': 3, 'content': 'Focus on whether the special case is checked before conversion.'}]},
                {'exercise_number': 9,
                 'title': 'Average Text Numbers',
                 'description': 'This function should average numbers given as strings, but it divides by the wrong '
                                'count after filtering blanks.',
                 'expected_behaviour': 'The function should ignore blank entries and return the average of the numeric '
                                       'entries.',
                 'starter_code': 'def average_text_numbers(values):\n'
                                 '    total = 0\n'
                                 '    for value in values:\n'
                                 '        if value != "":\n'
                                 '            total = total + int(value)\n'
                                 '    return total / len(values)\n',
                 'test_code': 'assert average_text_numbers(["2", "", "4"]) == 3\n'
                              'assert average_text_numbers(["10", "20"]) == 15\n'
                              'assert average_text_numbers(["", "5"]) == 5\n',
                 'difficulty': 'Hard',
                 'bug_type': 'Filtered count mismatch',
                 'learning_goal': 'Understand that the denominator should match the values actually included in the '
                                  'total.',
                 'common_misconception': 'The learner may filter values for the total but still use the original '
                                         'length when dividing.',
                 'bug_explanation': 'The bug was that blank entries were ignored in the total but still counted in the '
                                    'divisor.',
                 'hints': [{'level': 1, 'content': 'Think about which entries contribute to the total.'},
                           {'level': 2, 'content': "Trace the list ['2', '', '4'] and count only used values."},
                           {'level': 3,
                            'content': 'Focus on whether the divisor matches the number of numeric entries.'}]},
                {'exercise_number': 10,
                 'title': 'Parse True False Text',
                 'description': "This function should convert 'true' and 'false' text to booleans, but it treats any "
                                'non-empty text as True.',
                 'expected_behaviour': "The function should return True for 'true' and False for 'false'.",
                 'starter_code': 'def parse_bool(text):\n    return bool(text)\n',
                 'test_code': 'assert parse_bool("true") == True\n'
                              'assert parse_bool("false") == False\n'
                              'assert parse_bool("") == False\n',
                 'difficulty': 'Hard',
                 'bug_type': 'Boolean parsing',
                 'learning_goal': 'Understand the difference between truthiness of text and parsing the meaning of '
                                  'text.',
                 'common_misconception': "The learner may expect bool('false') to mean False because the word says "
                                         'false.',
                 'bug_explanation': 'The bug was that bool checked whether the string was empty, not what word it '
                                    'contained.',
                 'hints': [{'level': 1,
                            'content': 'Think about whether Python understands the meaning of the word false '
                                       'automatically.'},
                           {'level': 2, 'content': "Trace bool('false')."},
                           {'level': 3,
                            'content': 'Focus on comparing the text content rather than only checking that text '
                                       'exists.'}]}]},
 {'name': 'Tuples and Sets 🧱',
  'description': 'Practise debugging programs that use immutable tuples, unique values, set operations, and membership '
                 'checks.',
  'exercises': [{'exercise_number': 1,
                 'title': 'Get Coordinate X',
                 'description': 'This function should return the x value from a coordinate tuple, but it returns the y '
                                'value.',
                 'expected_behaviour': 'The function should return the first value from the coordinate tuple.',
                 'starter_code': 'def get_x(coordinate):\n    return coordinate[1]\n',
                 'test_code': 'assert get_x((3, 4)) == 3\nassert get_x((10, 2)) == 10\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Tuple indexing',
                 'learning_goal': 'Understand tuple indexing and coordinate ordering.',
                 'common_misconception': 'The learner may count positions from one or confuse x and y positions.',
                 'bug_explanation': 'The bug was that the function selected the second tuple value instead of the '
                                    'first value.',
                 'hints': [{'level': 1, 'content': 'Think about where the x value appears in a pair.'},
                           {'level': 2, 'content': 'Trace the indexes of (3, 4).'},
                           {'level': 3, 'content': 'Focus on whether the index selects the first or second value.'}]},
                {'exercise_number': 2,
                 'title': 'Make Coordinate',
                 'description': 'This function should create an (x, y) tuple, but it swaps the values.',
                 'expected_behaviour': 'The function should return a tuple containing x first and y second.',
                 'starter_code': 'def make_coordinate(x, y):\n    return (y, x)\n',
                 'test_code': 'assert make_coordinate(1, 2) == (1, 2)\nassert make_coordinate(5, 9) == (5, 9)\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Tuple construction order',
                 'learning_goal': 'Understand that tuple value order matters.',
                 'common_misconception': 'The learner may include the right values but not check their order.',
                 'bug_explanation': 'The bug was that the coordinate tuple placed the values in the opposite order.',
                 'hints': [{'level': 1, 'content': 'Think about which value should come first.'},
                           {'level': 2,
                            'content': 'Compare the returned tuple with the expected tuple position by position.'},
                           {'level': 3, 'content': 'Focus on the order of values inside the tuple.'}]},
                {'exercise_number': 3,
                 'title': 'Count Unique Items',
                 'description': 'This function should count unique items, but it counts all items.',
                 'expected_behaviour': 'The function should return the number of distinct items in the list.',
                 'starter_code': 'def count_unique(items):\n    return len(items)\n',
                 'test_code': 'assert count_unique([1, 2, 2, 3]) == 3\n'
                              'assert count_unique(["a", "a", "a"]) == 1\n'
                              'assert count_unique([]) == 0\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Set uniqueness',
                 'learning_goal': 'Understand how sets can represent distinct values.',
                 'common_misconception': 'The learner may count list length without considering duplicates.',
                 'bug_explanation': 'The bug was that duplicates were counted too. The expected behaviour was based on '
                                    'distinct values only.',
                 'hints': [{'level': 1, 'content': 'Think about whether repeated items should increase the count.'},
                           {'level': 2, 'content': 'Trace the unique values in [1, 2, 2, 3].'},
                           {'level': 3, 'content': 'Focus on the difference between all items and distinct items.'}]},
                {'exercise_number': 4,
                 'title': 'Check Membership',
                 'description': 'This function should check whether a user has a role, but it checks the wrong '
                                'collection.',
                 'expected_behaviour': "The function should return True if the role is in the user's role set.",
                 'starter_code': 'def has_role(user_roles, role):\n    return user_roles in role\n',
                 'test_code': 'assert has_role({"admin", "editor"}, "admin") == True\n'
                              'assert has_role({"viewer"}, "admin") == False\n'
                              'assert has_role(set(), "guest") == False\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Membership direction',
                 'learning_goal': 'Understand which value should be searched inside which collection.',
                 'common_misconception': 'The learner may reverse the left and right sides of an in expression.',
                 'bug_explanation': 'The bug was that the membership check was backwards. The role should be checked '
                                    'inside the set of user roles.',
                 'hints': [{'level': 1, 'content': 'Think about which value is the collection.'},
                           {'level': 2, 'content': 'Trace the meaning of role in user_roles in plain English.'},
                           {'level': 3, 'content': 'Focus on the direction of the membership test.'}]},
                {'exercise_number': 5,
                 'title': 'Combine Unique Tags',
                 'description': 'This function should combine two sets of tags, but it only keeps tags that appear in '
                                'both.',
                 'expected_behaviour': 'The function should return a set containing all tags from both inputs.',
                 'starter_code': 'def combine_tags(tags_a, tags_b):\n    return tags_a.intersection(tags_b)\n',
                 'test_code': 'assert combine_tags({"python", "debug"}, {"ai", "debug"}) == {"python", "debug", "ai"}\n'
                              'assert combine_tags(set(), {"new"}) == {"new"}\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Set operation choice',
                 'learning_goal': 'Understand the difference between combining sets and finding shared items.',
                 'common_misconception': 'The learner may use a set operation without checking whether it keeps all '
                                         'values or only common values.',
                 'bug_explanation': 'The bug was that the function kept only shared tags instead of all unique tags '
                                    'from both sets.',
                 'hints': [{'level': 1,
                            'content': 'Think about whether the result should contain all tags or only shared tags.'},
                           {'level': 2, 'content': 'Trace the tags in the first test case.'},
                           {'level': 3, 'content': 'Focus on what the chosen set operation keeps.'}]},
                {'exercise_number': 6,
                 'title': 'Find Common Skills',
                 'description': 'This function should find skills shared by two people, but it returns all skills from '
                                'both people.',
                 'expected_behaviour': 'The function should return only the skills that appear in both sets.',
                 'starter_code': 'def common_skills(skills_a, skills_b):\n    return skills_a.union(skills_b)\n',
                 'test_code': 'assert common_skills({"Python", "SQL"}, {"Python", "Java"}) == {"Python"}\n'
                              'assert common_skills({"HTML"}, {"CSS"}) == set()\n',
                 'difficulty': 'Medium',
                 'bug_type': 'Set operation choice',
                 'learning_goal': 'Understand the difference between union and intersection style results.',
                 'common_misconception': 'The learner may know set operations exist but choose the one with the wrong '
                                         'meaning.',
                 'bug_explanation': 'The bug was that the function returned all skills rather than only the shared '
                                    'skills.',
                 'hints': [{'level': 1, 'content': 'Think about whether non-shared skills should be included.'},
                           {'level': 2, 'content': 'Trace the first test and identify the one skill in both sets.'},
                           {'level': 3,
                            'content': 'Focus on what the set operation should do with values that appear in only one '
                                       'input.'}]},
                {'exercise_number': 7,
                 'title': 'Check Subset',
                 'description': 'This function should check whether all required items are available, but the subset '
                                'check is reversed.',
                 'expected_behaviour': 'The function should return True when every required item is in the available '
                                       'set.',
                 'starter_code': 'def has_required_items(required, available):\n'
                                 '    return available.issubset(required)\n',
                 'test_code': 'assert has_required_items({"pen", "paper"}, {"pen", "paper", "book"}) == True\n'
                              'assert has_required_items({"pen", "paper"}, {"pen"}) == False\n'
                              'assert has_required_items(set(), {"anything"}) == True\n',
                 'difficulty': 'Medium',
                 'bug_type': 'Subset direction',
                 'learning_goal': 'Understand that subset checks have a direction.',
                 'common_misconception': 'The learner may reverse which set should be fully contained in the other.',
                 'bug_explanation': 'The bug was that the function checked whether all available items were required, '
                                    'instead of whether all required items were available.',
                 'hints': [{'level': 1, 'content': 'Think about which set needs to be fully contained in the other.'},
                           {'level': 2, 'content': 'Trace the first test using plain English.'},
                           {'level': 3, 'content': 'Focus on the direction of the subset relationship.'}]},
                {'exercise_number': 8,
                 'title': 'Add Item to Tuple',
                 'description': 'This function should return a new tuple with an item added, but it tries to modify '
                                'the tuple directly.',
                 'expected_behaviour': 'The function should return a tuple containing the original items followed by '
                                       'the new item.',
                 'starter_code': 'def add_to_tuple(items, item):\n    items.append(item)\n    return items\n',
                 'test_code': 'assert add_to_tuple((1, 2), 3) == (1, 2, 3)\n'
                              'assert add_to_tuple(("a",), "b") == ("a", "b")\n',
                 'difficulty': 'Medium',
                 'bug_type': 'Tuple immutability',
                 'learning_goal': 'Understand that tuples cannot be changed in place like lists.',
                 'common_misconception': 'The learner may try to use list methods on tuples because both are '
                                         'sequences.',
                 'bug_explanation': 'The bug was that the function tried to append to an immutable tuple. A new tuple '
                                    'needed to be returned instead.',
                 'hints': [{'level': 1, 'content': 'Think about whether tuples can be changed after creation.'},
                           {'level': 2, 'content': 'Trace what method is being called on the tuple.'},
                           {'level': 3,
                            'content': 'Focus on creating a new result rather than changing the existing tuple.'}]},
                {'exercise_number': 9,
                 'title': 'Remove Seen Items',
                 'description': 'This function should return items not yet seen, but it removes the wrong group.',
                 'expected_behaviour': 'The function should return a set of items that are in current_items but not in '
                                       'seen_items.',
                 'starter_code': 'def unseen_items(current_items, seen_items):\n'
                                 '    return seen_items - current_items\n',
                 'test_code': 'assert unseen_items({"a", "b", "c"}, {"a"}) == {"b", "c"}\n'
                              'assert unseen_items({"x"}, {"x"}) == set()\n'
                              'assert unseen_items({"new"}, set()) == {"new"}\n',
                 'difficulty': 'Hard',
                 'bug_type': 'Set difference direction',
                 'learning_goal': 'Understand that set difference depends on the order of the operands.',
                 'common_misconception': 'The learner may use the right operation but place the sets in the wrong '
                                         'order.',
                 'bug_explanation': 'The bug was that the difference was calculated backwards, giving items already '
                                    'seen rather than new items.',
                 'hints': [{'level': 1, 'content': 'Think about which set contains the possible new items.'},
                           {'level': 2, 'content': 'Trace current minus seen for the first test.'},
                           {'level': 3, 'content': 'Focus on the direction of the set difference.'}]},
                {'exercise_number': 10,
                 'title': 'Unique Ordered Names',
                 'description': 'This function should remove duplicate names while keeping the original order, but it '
                                'returns an unordered set.',
                 'expected_behaviour': 'The function should return a list of unique names in the order they first '
                                       'appear.',
                 'starter_code': 'def unique_ordered_names(names):\n    return list(set(names))\n',
                 'test_code': 'assert unique_ordered_names(["Ana", "Sam", "Ana", "Lee"]) == ["Ana", "Sam", "Lee"]\n'
                              'assert unique_ordered_names(["Bob", "Bob"]) == ["Bob"]\n'
                              'assert unique_ordered_names([]) == []\n',
                 'difficulty': 'Hard',
                 'bug_type': 'Order preservation with sets',
                 'learning_goal': 'Understand that sets remove duplicates but do not preserve the original sequence in '
                                  'the same way a list does.',
                 'common_misconception': 'The learner may use a set to remove duplicates without considering ordering '
                                         'requirements.',
                 'bug_explanation': 'The bug was that converting to a set lost the original ordering requirement. The '
                                    'result needed uniqueness and first-seen order.',
                 'hints': [{'level': 1, 'content': 'Think about whether the order of names matters.'},
                           {'level': 2,
                            'content': 'Trace the first list and mark only the first time each name appears.'},
                           {'level': 3, 'content': 'Focus on preserving order while still avoiding duplicates.'}]}]},
 {'name': 'Error Handling ⚠️',
  'description': 'Practise debugging programs that use exceptions, safe fallbacks, and validation logic.',
  'exercises': [{'exercise_number': 1,
                 'title': 'Safe Division',
                 'description': 'This function should return None when dividing by zero, but it catches the wrong '
                                'exception.',
                 'expected_behaviour': 'The function should return the division result, or None when the divisor is '
                                       'zero.',
                 'starter_code': 'def safe_divide(a, b):\n'
                                 '    try:\n'
                                 '        return a / b\n'
                                 '    except ValueError:\n'
                                 '        return None\n',
                 'test_code': 'assert safe_divide(10, 2) == 5\n'
                              'assert safe_divide(5, 0) == None\n'
                              'assert safe_divide(9, 3) == 3\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Exception type',
                 'learning_goal': 'Understand that different runtime problems raise different exception types.',
                 'common_misconception': 'The learner may catch an exception that sounds generally error-related but '
                                         'does not match the actual failure.',
                 'bug_explanation': 'The bug was that the handler watched for the wrong exception type, so division by '
                                    'zero was not handled.',
                 'hints': [{'level': 1, 'content': 'Think about what kind of error division by zero creates.'},
                           {'level': 2, 'content': 'Trace the divisor-zero case inside the try block.'},
                           {'level': 3,
                            'content': 'Focus on whether the except block matches the actual exception raised.'}]},
                {'exercise_number': 2,
                 'title': 'Get Item Safely',
                 'description': 'This function should return None when a list index is invalid, but it handles the '
                                'wrong error.',
                 'expected_behaviour': 'The function should return the item at the index, or None if the index is '
                                       'invalid.',
                 'starter_code': 'def get_item_safe(items, index):\n'
                                 '    try:\n'
                                 '        return items[index]\n'
                                 '    except KeyError:\n'
                                 '        return None\n',
                 'test_code': 'assert get_item_safe(["a", "b"], 0) == "a"\n'
                              'assert get_item_safe(["a", "b"], 5) == None\n'
                              'assert get_item_safe([], 0) == None\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Exception type',
                 'learning_goal': 'Understand which exception is raised by an invalid list index.',
                 'common_misconception': 'The learner may confuse dictionary key errors with list index errors.',
                 'bug_explanation': 'The bug was that the function handled a dictionary-style error while the failing '
                                    'operation was list indexing.',
                 'hints': [{'level': 1, 'content': 'Think about whether the data structure uses keys or indexes.'},
                           {'level': 2, 'content': 'Trace the access items[5].'},
                           {'level': 3, 'content': 'Focus on the exception type linked to an invalid list position.'}]},
                {'exercise_number': 3,
                 'title': 'Convert to Integer Safely',
                 'description': 'This function should return None for invalid integer text, but it handles the wrong '
                                'exception.',
                 'expected_behaviour': 'The function should return an integer when possible, otherwise None.',
                 'starter_code': 'def to_int_safe(text):\n'
                                 '    try:\n'
                                 '        return int(text)\n'
                                 '    except TypeError:\n'
                                 '        return None\n',
                 'test_code': 'assert to_int_safe("10") == 10\n'
                              'assert to_int_safe("abc") == None\n'
                              'assert to_int_safe("5") == 5\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Conversion exception',
                 'learning_goal': 'Understand which exception is raised when text cannot be converted to an integer.',
                 'common_misconception': 'The learner may not distinguish between a wrong type and a wrong value for '
                                         'conversion.',
                 'bug_explanation': 'The bug was that invalid text raised a value-related conversion error that was '
                                    'not being handled.',
                 'hints': [{'level': 1, 'content': 'Think about what int receives when the text is abc.'},
                           {'level': 2, 'content': 'Trace the failing conversion before the except block.'},
                           {'level': 3,
                            'content': 'Focus on whether the problem is the type of the input or the value inside '
                                       'it.'}]},
                {'exercise_number': 4,
                 'title': 'Validate Positive Number',
                 'description': 'This function should reject negative numbers by raising an error, but it checks the '
                                'wrong condition.',
                 'expected_behaviour': 'The function should return the number if it is positive, and raise ValueError '
                                       'otherwise.',
                 'starter_code': 'def require_positive(number):\n'
                                 '    if number > 0:\n'
                                 '        raise ValueError("number must be positive")\n'
                                 '    return number\n',
                 'test_code': 'assert require_positive(5) == 5\n'
                              'try:\n'
                              '    require_positive(-1)\n'
                              '    assert False\n'
                              'except ValueError:\n'
                              '    pass\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Validation condition',
                 'learning_goal': 'Understand how validation checks should match accepted and rejected values.',
                 'common_misconception': 'The learner may reverse the condition that triggers an error.',
                 'bug_explanation': 'The bug was that the function raised an error for valid positive numbers instead '
                                    'of invalid non-positive numbers.',
                 'hints': [{'level': 1, 'content': 'Think about which inputs should be rejected.'},
                           {'level': 2, 'content': 'Trace the function with number 5.'},
                           {'level': 3,
                            'content': 'Focus on whether the error is raised for valid or invalid input.'}]},
                {'exercise_number': 5,
                 'title': 'Return Default Name',
                 'description': 'This function should return a default name when a key is missing, but it catches the '
                                'wrong error.',
                 'expected_behaviour': "The function should return the stored name, or 'Unknown' if the name key is "
                                       'missing.',
                 'starter_code': 'def get_name(user):\n'
                                 '    try:\n'
                                 '        return user["name"]\n'
                                 '    except IndexError:\n'
                                 '        return "Unknown"\n',
                 'test_code': 'assert get_name({"name": "Ana"}) == "Ana"\n'
                              'assert get_name({"email": "ana@example.com"}) == "Unknown"\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Dictionary exception',
                 'learning_goal': 'Understand which exception is raised by a missing dictionary key.',
                 'common_misconception': 'The learner may handle a list-style error when working with a dictionary.',
                 'bug_explanation': 'The bug was that the missing dictionary key raised an error that the except block '
                                    'did not catch.',
                 'hints': [{'level': 1, 'content': "Think about what kind of lookup user['name'] is."},
                           {'level': 2, 'content': 'Trace the dictionary without a name key.'},
                           {'level': 3, 'content': 'Focus on the exception linked to a missing key.'}]},
                {'exercise_number': 6,
                 'title': 'Parse Rating',
                 'description': 'This function should return a rating between 1 and 5, but invalid values are '
                                'accepted.',
                 'expected_behaviour': 'The function should return the integer rating only if it is between 1 and 5, '
                                       'otherwise None.',
                 'starter_code': 'def parse_rating(text):\n'
                                 '    try:\n'
                                 '        rating = int(text)\n'
                                 '        return rating\n'
                                 '    except ValueError:\n'
                                 '        return None\n',
                 'test_code': 'assert parse_rating("5") == 5\n'
                              'assert parse_rating("0") == None\n'
                              'assert parse_rating("6") == None\n'
                              'assert parse_rating("bad") == None\n',
                 'difficulty': 'Medium',
                 'bug_type': 'Validation after conversion',
                 'learning_goal': 'Understand that successful conversion is not the same as valid input.',
                 'common_misconception': 'The learner may stop after parsing the value and forget to check its allowed '
                                         'range.',
                 'bug_explanation': 'The bug was that numeric but out-of-range ratings were returned as valid.',
                 'hints': [{'level': 1, 'content': 'Think about whether every integer is an acceptable rating.'},
                           {'level': 2, 'content': "Trace the input '6'."},
                           {'level': 3,
                            'content': 'Focus on what validation should happen after conversion succeeds.'}]},
                {'exercise_number': 7,
                 'title': 'Safe First Item',
                 'description': 'This function should return None for an empty list, but the fallback runs too late.',
                 'expected_behaviour': 'The function should return the first item, or None if the list is empty.',
                 'starter_code': 'def first_item_safe(items):\n'
                                 '    first = items[0]\n'
                                 '    if len(items) == 0:\n'
                                 '        return None\n'
                                 '    return first\n',
                 'test_code': 'assert first_item_safe(["a", "b"]) == "a"\nassert first_item_safe([]) == None\n',
                 'difficulty': 'Medium',
                 'bug_type': 'Check before risky access',
                 'learning_goal': 'Understand that a risky operation should happen after its safety check.',
                 'common_misconception': 'The learner may write the right check but place it after the operation that '
                                         'can fail.',
                 'bug_explanation': 'The bug was that the function accessed the first item before checking whether the '
                                    'list was empty.',
                 'hints': [{'level': 1, 'content': 'Think about which line can fail for an empty list.'},
                           {'level': 2, 'content': 'Trace the empty list before the if statement.'},
                           {'level': 3,
                            'content': 'Focus on whether the safety check happens before or after the risky access.'}]},
                {'exercise_number': 8,
                 'title': 'Handle Missing Score',
                 'description': 'This function should return 0 when a score is missing, but it uses a fallback that '
                                'never catches the error.',
                 'expected_behaviour': 'The function should return the score for the name, or 0 if the name is not '
                                       'present.',
                 'starter_code': 'def get_score(scores, name):\n'
                                 '    if scores[name]:\n'
                                 '        return scores[name]\n'
                                 '    return 0\n',
                 'test_code': 'assert get_score({"Ana": 5}, "Ana") == 5\n'
                              'assert get_score({"Ana": 5}, "Sam") == 0\n'
                              'assert get_score({"Sam": 0}, "Sam") == 0\n',
                 'difficulty': 'Medium',
                 'bug_type': 'Missing-key handling',
                 'learning_goal': 'Understand why checking a value is different from checking whether a key exists.',
                 'common_misconception': 'The learner may access the value before confirming the key is available.',
                 'bug_explanation': 'The bug was that the dictionary was indexed before handling the missing-name '
                                    'case.',
                 'hints': [{'level': 1,
                            'content': 'Think about what happens before the if condition can decide anything.'},
                           {'level': 2, 'content': 'Trace the missing name Sam in the first dictionary.'},
                           {'level': 3, 'content': 'Focus on checking availability before retrieving the value.'}]},
                {'exercise_number': 9,
                 'title': 'Parse Number Safely',
                 'description': 'This function should return the parsed number or None, but a finally block overwrites '
                                'the result.',
                 'expected_behaviour': 'The function should return an integer when parsing succeeds, otherwise None.',
                 'starter_code': 'def parse_number(text):\n'
                                 '    try:\n'
                                 '        return int(text)\n'
                                 '    except ValueError:\n'
                                 '        return None\n'
                                 '    finally:\n'
                                 '        return 0\n',
                 'test_code': 'assert parse_number("12") == 12\n'
                              'assert parse_number("bad") == None\n'
                              'assert parse_number("0") == 0\n',
                 'difficulty': 'Hard',
                 'bug_type': 'Finally return override',
                 'learning_goal': 'Understand that returning from finally can override earlier returns.',
                 'common_misconception': 'The learner may use finally for cleanup without realising it changes the '
                                         'function result.',
                 'bug_explanation': 'The bug was that the finally block always returned 0, replacing both the success '
                                    'and failure returns.',
                 'hints': [{'level': 1, 'content': 'Think about which return statement runs last.'},
                           {'level': 2, 'content': "Trace the successful parse of '12'."},
                           {'level': 3, 'content': 'Focus on what happens when finally also returns a value.'}]},
                {'exercise_number': 10,
                 'title': 'Specific Error Message',
                 'description': 'This function should explain whether conversion or division failed, but the except '
                                'blocks are in the wrong order.',
                 'expected_behaviour': "The function should return 'bad number' for invalid text and 'zero division' "
                                       'for division by zero.',
                 'starter_code': 'def divide_text(number_text, divisor_text):\n'
                                 '    try:\n'
                                 '        number = int(number_text)\n'
                                 '        divisor = int(divisor_text)\n'
                                 '        return number / divisor\n'
                                 '    except Exception:\n'
                                 '        return "general error"\n'
                                 '    except ValueError:\n'
                                 '        return "bad number"\n'
                                 '    except ZeroDivisionError:\n'
                                 '        return "zero division"\n',
                 'test_code': 'assert divide_text("10", "2") == 5\n'
                              'assert divide_text("bad", "2") == "bad number"\n'
                              'assert divide_text("10", "0") == "zero division"\n',
                 'difficulty': 'Hard',
                 'bug_type': 'Exception order',
                 'learning_goal': 'Understand that broad exception handlers can prevent specific handlers from '
                                  'running.',
                 'common_misconception': 'The learner may place a general except first and not realise it catches '
                                         'everything before later handlers are reached.',
                 'bug_explanation': 'The bug was that the broad handler ran before the specific handlers, so the more '
                                    'helpful error messages were never used.',
                 'hints': [{'level': 1,
                            'content': 'Think about which except block gets the first chance to handle an error.'},
                           {'level': 2, 'content': 'Trace the invalid-number case through the except blocks.'},
                           {'level': 3,
                            'content': 'Focus on whether the most general handler appears before the specific '
                                       'ones.'}]}]},
 {'name': 'Classes and Objects 🧑\u200d💻',
  'description': 'Practise debugging programs that use classes, attributes, methods, and object state.',
  'exercises': [{'exercise_number': 1,
                 'title': 'Create Person Name',
                 'description': "This class should store a person's name, but it stores a fixed value instead.",
                 'expected_behaviour': 'The object should store the name passed to the constructor.',
                 'starter_code': 'class Person:\n    def __init__(self, name):\n        self.name = "name"\n',
                 'test_code': 'person = Person("Ana")\n'
                              'assert person.name == "Ana"\n'
                              'other = Person("Sam")\n'
                              'assert other.name == "Sam"\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Attribute assignment',
                 'learning_goal': 'Understand how constructor parameters should be assigned to object attributes.',
                 'common_misconception': 'The learner may put a parameter name inside quotation marks and turn it into '
                                         'fixed text.',
                 'bug_explanation': 'The bug was that each object stored the literal text name instead of the value '
                                    'passed into the constructor.',
                 'hints': [{'level': 1, 'content': 'Think about which value should be different for each object.'},
                           {'level': 2, 'content': 'Look at whether name is treated as text or as a parameter.'},
                           {'level': 3, 'content': 'Focus on how the constructor stores the incoming value.'}]},
                {'exercise_number': 2,
                 'title': 'Bank Deposit',
                 'description': 'This class should increase the balance when money is deposited, but it only changes a '
                                'local variable.',
                 'expected_behaviour': 'Calling deposit should increase the account balance.',
                 'starter_code': 'class BankAccount:\n'
                                 '    def __init__(self, balance):\n'
                                 '        self.balance = balance\n'
                                 '\n'
                                 '    def deposit(self, amount):\n'
                                 '        balance = self.balance + amount\n',
                 'test_code': 'account = BankAccount(100)\n'
                              'account.deposit(25)\n'
                              'assert account.balance == 125\n'
                              'account.deposit(5)\n'
                              'assert account.balance == 130\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Object state update',
                 'learning_goal': 'Understand the difference between a local variable and an object attribute.',
                 'common_misconception': 'The learner may calculate the new value but not store it back on the object.',
                 'bug_explanation': 'The bug was that the new balance was assigned to a local variable, leaving the '
                                    "object's balance unchanged.",
                 'hints': [{'level': 1,
                            'content': 'Think about which value the object remembers after the method ends.'},
                           {'level': 2, 'content': 'Trace self.balance before and after deposit.'},
                           {'level': 3, 'content': 'Focus on whether the attribute itself is updated.'}]},
                {'exercise_number': 3,
                 'title': 'Rectangle Area Method',
                 'description': 'This class should calculate rectangle area, but the method uses the wrong operation.',
                 'expected_behaviour': 'The area method should return width multiplied by height.',
                 'starter_code': 'class Rectangle:\n'
                                 '    def __init__(self, width, height):\n'
                                 '        self.width = width\n'
                                 '        self.height = height\n'
                                 '\n'
                                 '    def area(self):\n'
                                 '        return self.width + self.height\n',
                 'test_code': 'rect = Rectangle(4, 5)\n'
                              'assert rect.area() == 20\n'
                              'square = Rectangle(3, 3)\n'
                              'assert square.area() == 9\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Method calculation',
                 'learning_goal': 'Practise checking calculations that use object attributes.',
                 'common_misconception': 'The learner may access the right attributes but combine them with the wrong '
                                         'operation.',
                 'bug_explanation': 'The bug was that the method added width and height instead of calculating the '
                                    'area.',
                 'hints': [{'level': 1, 'content': 'Think about the formula for area.'},
                           {'level': 2, 'content': 'Trace the calculation for width 4 and height 5.'},
                           {'level': 3, 'content': 'Focus on the operator used between the attributes.'}]},
                {'exercise_number': 4,
                 'title': 'Counter Increment',
                 'description': 'This class should increase a counter, but the increment method does not change the '
                                'stored count.',
                 'expected_behaviour': 'Calling increment should increase count by 1.',
                 'starter_code': 'class Counter:\n'
                                 '    def __init__(self):\n'
                                 '        self.count = 0\n'
                                 '\n'
                                 '    def increment(self):\n'
                                 '        self.count + 1\n',
                 'test_code': 'counter = Counter()\n'
                              'counter.increment()\n'
                              'assert counter.count == 1\n'
                              'counter.increment()\n'
                              'assert counter.count == 2\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Missing assignment',
                 'learning_goal': 'Understand that calculating a new value does not update an attribute unless it is '
                                  'assigned.',
                 'common_misconception': 'The learner may write an expression and expect it to change the variable '
                                         'automatically.',
                 'bug_explanation': 'The bug was that the expression calculated a value but did not store it back in '
                                    'count.',
                 'hints': [{'level': 1, 'content': 'Think about whether the expression changes the stored value.'},
                           {'level': 2, 'content': 'Trace self.count before and after increment.'},
                           {'level': 3,
                            'content': 'Focus on whether the updated value is assigned back to the attribute.'}]},
                {'exercise_number': 5,
                 'title': 'Student Pass Status',
                 'description': 'This class should decide whether a learner passed, but the boundary is handled '
                                'incorrectly.',
                 'expected_behaviour': 'The passed method should return True when the mark is 50 or above.',
                 'starter_code': 'class StudentResult:\n'
                                 '    def __init__(self, mark):\n'
                                 '        self.mark = mark\n'
                                 '\n'
                                 '    def passed(self):\n'
                                 '        return self.mark > 50\n',
                 'test_code': 'assert StudentResult(50).passed() == True\n'
                              'assert StudentResult(75).passed() == True\n'
                              'assert StudentResult(49).passed() == False\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Boundary condition in method',
                 'learning_goal': 'Understand that methods can contain the same boundary bugs as normal functions.',
                 'common_misconception': 'The learner may focus on the class structure and miss the comparison '
                                         'boundary inside the method.',
                 'bug_explanation': 'The bug was that the method excluded the passing boundary value.',
                 'hints': [{'level': 1, 'content': 'Think about the exact mark where passing begins.'},
                           {'level': 2, 'content': 'Trace StudentResult(50).passed().'},
                           {'level': 3, 'content': 'Focus on whether the comparison includes the boundary value.'}]},
                {'exercise_number': 6,
                 'title': 'Book Description',
                 'description': 'This class should describe a book using its title and author, but the attributes are '
                                'assigned to the wrong values.',
                 'expected_behaviour': "The describe method should return 'title by author'.",
                 'starter_code': 'class Book:\n'
                                 '    def __init__(self, title, author):\n'
                                 '        self.title = author\n'
                                 '        self.author = title\n'
                                 '\n'
                                 '    def describe(self):\n'
                                 '        return self.title + " by " + self.author\n',
                 'test_code': 'book = Book("1984", "George Orwell")\n'
                              'assert book.describe() == "1984 by George Orwell"\n'
                              'book2 = Book("Python Basics", "Ana")\n'
                              'assert book2.describe() == "Python Basics by Ana"\n',
                 'difficulty': 'Medium',
                 'bug_type': 'Attribute assignment mix-up',
                 'learning_goal': 'Understand how constructor parameter order should match attribute assignment.',
                 'common_misconception': 'The learner may use all values but store them in the wrong attributes.',
                 'bug_explanation': 'The bug was that title and author were swapped when the object was created.',
                 'hints': [{'level': 1, 'content': 'Think about which parameter should be stored in each attribute.'},
                           {'level': 2, 'content': 'Trace the first object after __init__ runs.'},
                           {'level': 3,
                            'content': 'Focus on whether self.title and self.author hold the expected values.'}]},
                {'exercise_number': 7,
                 'title': 'Todo List Items',
                 'description': 'Each TodoList object should have its own items, but the list is shared between '
                                'objects.',
                 'expected_behaviour': 'Each TodoList instance should store its own independent list of items.',
                 'starter_code': 'class TodoList:\n'
                                 '    items = []\n'
                                 '\n'
                                 '    def add(self, item):\n'
                                 '        self.items.append(item)\n',
                 'test_code': 'work = TodoList()\n'
                              'home = TodoList()\n'
                              'work.add("email")\n'
                              'assert work.items == ["email"]\n'
                              'assert home.items == []\n'
                              'home.add("laundry")\n'
                              'assert home.items == ["laundry"]\n'
                              'assert work.items == ["email"]\n',
                 'difficulty': 'Medium',
                 'bug_type': 'Class variable vs instance variable',
                 'learning_goal': 'Understand the difference between data shared by a class and data stored on each '
                                  'object.',
                 'common_misconception': 'The learner may put mutable state at class level without realising all '
                                         'objects share it.',
                 'bug_explanation': 'The bug was that all TodoList objects shared the same items list. Each object '
                                    'needed its own list of items.',
                 'hints': [{'level': 1, 'content': 'Think about whether work and home should share the same list.'},
                           {'level': 2, 'content': 'Trace what happens to home.items after work.add runs.'},
                           {'level': 3, 'content': 'Focus on where the items list is created.'}]},
                {'exercise_number': 8,
                 'title': 'Create Product Label',
                 'description': 'This method should return a formatted label, but it only builds the string locally.',
                 'expected_behaviour': 'The label method should return the product name and price as text.',
                 'starter_code': 'class Product:\n'
                                 '    def __init__(self, name, price):\n'
                                 '        self.name = name\n'
                                 '        self.price = price\n'
                                 '\n'
                                 '    def label(self):\n'
                                 '        text = self.name + ": " + str(self.price)\n',
                 'test_code': 'product = Product("Pen", 2)\n'
                              'assert product.label() == "Pen: 2"\n'
                              'book = Product("Book", 5)\n'
                              'assert book.label() == "Book: 5"\n',
                 'difficulty': 'Medium',
                 'bug_type': 'Missing return',
                 'learning_goal': 'Understand that creating a local value inside a method is not enough unless it is '
                                  'returned.',
                 'common_misconception': 'The learner may build the correct string but forget to send it back to the '
                                         'caller.',
                 'bug_explanation': 'The bug was that the method created the label text but did not return it.',
                 'hints': [{'level': 1, 'content': 'Think about what the caller receives from label().'},
                           {'level': 2, 'content': 'Trace the final line of the method.'},
                           {'level': 3, 'content': 'Focus on whether the created text leaves the method.'}]},
                {'exercise_number': 9,
                 'title': 'Withdraw Money',
                 'description': 'This class should prevent overdrawing, but it subtracts before checking the balance.',
                 'expected_behaviour': 'Withdraw should return False and leave the balance unchanged if the amount is '
                                       'greater than the balance.',
                 'starter_code': 'class Account:\n'
                                 '    def __init__(self, balance):\n'
                                 '        self.balance = balance\n'
                                 '\n'
                                 '    def withdraw(self, amount):\n'
                                 '        self.balance = self.balance - amount\n'
                                 '        if amount > self.balance:\n'
                                 '            return False\n'
                                 '        return True\n',
                 'test_code': 'account = Account(100)\n'
                              'assert account.withdraw(30) == True\n'
                              'assert account.balance == 70\n'
                              'assert account.withdraw(90) == False\n'
                              'assert account.balance == 70\n',
                 'difficulty': 'Hard',
                 'bug_type': 'State update order',
                 'learning_goal': 'Understand that validation should happen before changing object state.',
                 'common_misconception': 'The learner may update state first and only then check whether the operation '
                                         'was allowed.',
                 'bug_explanation': 'The bug was that the balance was changed before confirming the withdrawal was '
                                    'valid.',
                 'hints': [{'level': 1, 'content': 'Think about which check should happen before the balance changes.'},
                           {'level': 2, 'content': 'Trace the attempt to withdraw 90 from a balance of 70.'},
                           {'level': 3,
                            'content': 'Focus on whether the object state is changed before or after validation.'}]},
                {'exercise_number': 10,
                 'title': 'Apply Raise',
                 'description': 'This class should increase an employee salary by a percentage, but it treats the '
                                'percentage as a fixed amount.',
                 'expected_behaviour': 'The give_raise method should increase salary by the percentage provided.',
                 'starter_code': 'class Employee:\n'
                                 '    def __init__(self, salary):\n'
                                 '        self.salary = salary\n'
                                 '\n'
                                 '    def give_raise(self, percent):\n'
                                 '        self.salary = self.salary + percent\n',
                 'test_code': 'employee = Employee(1000)\n'
                              'employee.give_raise(10)\n'
                              'assert employee.salary == 1100\n'
                              'employee.give_raise(10)\n'
                              'assert employee.salary == 1210\n',
                 'difficulty': 'Hard',
                 'bug_type': 'Percentage state update',
                 'learning_goal': 'Understand how a percentage update should use the current attribute value.',
                 'common_misconception': 'The learner may add the percentage number directly instead of calculating '
                                         'the percentage amount.',
                 'bug_explanation': 'The bug was that the method added the percentage as if it were a fixed amount. '
                                    'The raise needed to be based on the current salary.',
                 'hints': [{'level': 1, 'content': 'Think about whether 10 means 10 pounds or 10 percent.'},
                           {'level': 2, 'content': 'Trace the first raise from a salary of 1000.'},
                           {'level': 3,
                            'content': 'Focus on calculating the increase from the current salary before updating '
                                       'it.'}]}]},
 {'name': 'Comprehensions and Built-ins 🛠️',
  'description': 'Practise debugging programs that use comprehensions, any/all, enumerate, zip, sorted, and other '
                 'common built-ins.',
  'exercises': [{'exercise_number': 1,
                 'title': 'Build Squares Comprehension',
                 'description': 'This function should build squares, but the comprehension doubles each number.',
                 'expected_behaviour': 'The function should return a list containing the square of each number.',
                 'starter_code': 'def square_numbers(numbers):\n    return [number * 2 for number in numbers]\n',
                 'test_code': 'assert square_numbers([1, 2, 3]) == [1, 4, 9]\n'
                              'assert square_numbers([4]) == [16]\n'
                              'assert square_numbers([]) == []\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Comprehension expression',
                 'learning_goal': 'Understand that the expression part of a comprehension controls each output value.',
                 'common_misconception': 'The learner may focus on the loop part and overlook the expression being '
                                         'produced.',
                 'bug_explanation': 'The bug was that the comprehension produced doubled values instead of squared '
                                    'values.',
                 'hints': [{'level': 1, 'content': 'Think about what each output value should be.'},
                           {'level': 2, 'content': 'Trace the expression for number 3.'},
                           {'level': 3,
                            'content': 'Focus on the expression before the for part of the comprehension.'}]},
                {'exercise_number': 2,
                 'title': 'Filter Positive Numbers',
                 'description': 'This function should keep positive numbers, but it also keeps zero.',
                 'expected_behaviour': 'The function should return only numbers greater than zero.',
                 'starter_code': 'def positive_numbers(numbers):\n'
                                 '    return [number for number in numbers if number >= 0]\n',
                 'test_code': 'assert positive_numbers([1, -2, 0, 3]) == [1, 3]\n'
                              'assert positive_numbers([0, 0]) == []\n'
                              'assert positive_numbers([-1, 5]) == [5]\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Comprehension condition',
                 'learning_goal': 'Understand how the if part of a comprehension filters values.',
                 'common_misconception': 'The learner may include zero when the expected behaviour says greater than '
                                         'zero.',
                 'bug_explanation': 'The bug was that the filter condition allowed zero as well as positive numbers.',
                 'hints': [{'level': 1, 'content': 'Think about whether zero is positive.'},
                           {'level': 2, 'content': 'Trace the filter for number 0.'},
                           {'level': 3, 'content': 'Focus on the condition after if in the comprehension.'}]},
                {'exercise_number': 3,
                 'title': 'Uppercase Names',
                 'description': 'This function should uppercase names, but it lowercases them instead.',
                 'expected_behaviour': 'The function should return all names in uppercase.',
                 'starter_code': 'def uppercase_names(names):\n    return [name.lower() for name in names]\n',
                 'test_code': 'assert uppercase_names(["Ana", "Sam"]) == ["ANA", "SAM"]\n'
                              'assert uppercase_names(["code"]) == ["CODE"]\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Built-in/string method choice',
                 'learning_goal': 'Understand that the method inside a comprehension controls each transformed item.',
                 'common_misconception': 'The learner may use a string method without checking the direction of the '
                                         'transformation.',
                 'bug_explanation': 'The bug was that the comprehension changed each name in the opposite direction.',
                 'hints': [{'level': 1, 'content': 'Think about what case the output should use.'},
                           {'level': 2, 'content': "Trace the transformation for 'Ana'."},
                           {'level': 3, 'content': 'Focus on the method called on each name.'}]},
                {'exercise_number': 4,
                 'title': 'Sort Scores',
                 'description': 'This function should sort scores from highest to lowest, but it sorts them from '
                                'lowest to highest.',
                 'expected_behaviour': 'The function should return the scores in descending order.',
                 'starter_code': 'def sort_scores(scores):\n    return sorted(scores)\n',
                 'test_code': 'assert sort_scores([5, 10, 3]) == [10, 5, 3]\n'
                              'assert sort_scores([1, 2, 3]) == [3, 2, 1]\n'
                              'assert sort_scores([]) == []\n',
                 'difficulty': 'Easy',
                 'bug_type': 'Built-in argument',
                 'learning_goal': 'Understand how built-in function options can change the result order.',
                 'common_misconception': 'The learner may know sorted but forget that the default order may not match '
                                         'the requirement.',
                 'bug_explanation': 'The bug was that the scores were sorted in ascending order rather than descending '
                                    'order.',
                 'hints': [{'level': 1, 'content': 'Think about which score should appear first.'},
                           {'level': 2, 'content': 'Trace the default order produced by sorted.'},
                           {'level': 3, 'content': 'Focus on whether the built-in is told to reverse the order.'}]},
                {'exercise_number': 5,
                 'title': 'Pair Names and Marks',
                 'description': 'This function should pair names with marks, but it zips the wrong lists together.',
                 'expected_behaviour': 'The function should return a list of (name, mark) pairs.',
                 'starter_code': 'def pair_names_marks(names, marks):\n    return list(zip(names, names))\n',
                 'test_code': 'assert pair_names_marks(["Ana", "Sam"], [75, 60]) == [("Ana", 75), ("Sam", 60)]\n'
                              'assert pair_names_marks(["A"], [1]) == [("A", 1)]\n',
                 'difficulty': 'Easy',
                 'bug_type': 'zip inputs',
                 'learning_goal': 'Understand that zip pairs items from corresponding input sequences.',
                 'common_misconception': 'The learner may use the right built-in but accidentally pass the same list '
                                         'twice.',
                 'bug_explanation': 'The bug was that the function paired each name with itself instead of pairing '
                                    'names with marks.',
                 'hints': [{'level': 1, 'content': 'Think about what the second item in each pair should be.'},
                           {'level': 2, 'content': 'Trace the first pair created by zip.'},
                           {'level': 3, 'content': 'Focus on which two lists are passed to zip.'}]},
                {'exercise_number': 6,
                 'title': 'Check for an Even Number',
                 'description': 'This function should check whether any number is even, but it requires all numbers to '
                                'be even.',
                 'expected_behaviour': 'The function should return True if at least one number is even.',
                 'starter_code': 'def any_even(numbers):\n    return all(number % 2 == 0 for number in numbers)\n',
                 'test_code': 'assert any_even([1, 3, 4]) == True\n'
                              'assert any_even([2, 4]) == True\n'
                              'assert any_even([1, 3, 5]) == False\n',
                 'difficulty': 'Medium',
                 'bug_type': 'any vs all',
                 'learning_goal': 'Understand the difference between at least one match and every item matching.',
                 'common_misconception': 'The learner may use any/all without checking whether the requirement is '
                                         'existential or universal.',
                 'bug_explanation': 'The bug was that the function required every number to be even rather than '
                                    'checking for at least one even number.',
                 'hints': [{'level': 1, 'content': 'Think about whether one even number is enough.'},
                           {'level': 2, 'content': 'Trace the list [1, 3, 4].'},
                           {'level': 3, 'content': 'Focus on whether the built-in checks some items or all items.'}]},
                {'exercise_number': 7,
                 'title': 'Check Password Lengths',
                 'description': 'This function should check whether all passwords are long enough, but it accepts the '
                                'list if one password is long enough.',
                 'expected_behaviour': 'The function should return True only when every password has at least 8 '
                                       'characters.',
                 'starter_code': 'def all_passwords_long(passwords):\n'
                                 '    return any(len(password) >= 8 for password in passwords)\n',
                 'test_code': 'assert all_passwords_long(["password", "longword"]) == True\n'
                              'assert all_passwords_long(["password", "short"]) == False\n'
                              'assert all_passwords_long([]) == True\n',
                 'difficulty': 'Medium',
                 'bug_type': 'any vs all',
                 'learning_goal': 'Understand when a condition must hold for every item in a collection.',
                 'common_misconception': 'The learner may accept one valid item even when the task requires the whole '
                                         'collection to be valid.',
                 'bug_explanation': 'The bug was that one long password made the result True even if another password '
                                    'was too short.',
                 'hints': [{'level': 1, 'content': 'Think about whether one valid password is enough.'},
                           {'level': 2, 'content': "Trace the list ['password', 'short']."},
                           {'level': 3,
                            'content': 'Focus on whether the built-in checks at least one item or every item.'}]},
                {'exercise_number': 8,
                 'title': 'Number Items From One',
                 'description': 'This function should number items starting from 1, but it starts from 0.',
                 'expected_behaviour': 'The function should return pairs of item number and item, starting at 1.',
                 'starter_code': 'def numbered_items(items):\n    return list(enumerate(items))\n',
                 'test_code': 'assert numbered_items(["a", "b"]) == [(1, "a"), (2, "b")]\n'
                              'assert numbered_items(["x"]) == [(1, "x")]\n'
                              'assert numbered_items([]) == []\n',
                 'difficulty': 'Medium',
                 'bug_type': 'enumerate start value',
                 'learning_goal': 'Understand that enumerate starts from zero unless told otherwise.',
                 'common_misconception': 'The learner may expect human-friendly numbering to be the default.',
                 'bug_explanation': 'The bug was that enumerate used zero-based numbering while the expected output '
                                    'started at one.',
                 'hints': [{'level': 1, 'content': 'Think about the first number that should appear.'},
                           {'level': 2, 'content': "Trace the default output of enumerate for ['a', 'b']."},
                           {'level': 3,
                            'content': 'Focus on whether the built-in has been given the required starting number.'}]},
                {'exercise_number': 9,
                 'title': 'Build Mark Dictionary',
                 'description': 'This function should build a dictionary from names to marks, but the key and value '
                                'are swapped.',
                 'expected_behaviour': 'The function should return a dictionary where each name maps to its mark.',
                 'starter_code': 'def build_mark_dict(names, marks):\n'
                                 '    return {mark: name for name, mark in zip(names, marks)}\n',
                 'test_code': 'assert build_mark_dict(["Ana", "Sam"], [75, 60]) == {"Ana": 75, "Sam": 60}\n'
                              'assert build_mark_dict(["A"], [1]) == {"A": 1}\n',
                 'difficulty': 'Hard',
                 'bug_type': 'Dictionary comprehension structure',
                 'learning_goal': 'Understand which expression becomes the key and which becomes the value in a '
                                  'dictionary comprehension.',
                 'common_misconception': 'The learner may use the correct variables but place them on the wrong side '
                                         'of the colon.',
                 'bug_explanation': 'The bug was that the dictionary used marks as keys and names as values instead of '
                                    'the other way around.',
                 'hints': [{'level': 1,
                            'content': 'Think about what should be used for lookup later: the name or the mark.'},
                           {'level': 2, 'content': 'Trace the first pair created from zip.'},
                           {'level': 3, 'content': 'Focus on which side of the colon creates the key.'}]},
                {'exercise_number': 10,
                 'title': 'Total Pair Scores',
                 'description': 'This function should add matching scores from two lists, but it only returns the '
                                'first list.',
                 'expected_behaviour': 'The function should return a list where each item is the sum of the matching '
                                       'values from both lists.',
                 'starter_code': 'def total_pair_scores(scores_a, scores_b):\n'
                                 '    return [a for a, b in zip(scores_a, scores_b)]\n',
                 'test_code': 'assert total_pair_scores([1, 2, 3], [10, 20, 30]) == [11, 22, 33]\n'
                              'assert total_pair_scores([5], [7]) == [12]\n'
                              'assert total_pair_scores([], []) == []\n',
                 'difficulty': 'Hard',
                 'bug_type': 'Comprehension expression with zip',
                 'learning_goal': 'Understand how to use both values provided by zip inside the comprehension '
                                  'expression.',
                 'common_misconception': 'The learner may unpack both values but only use one of them in the result.',
                 'bug_explanation': 'The bug was that the comprehension ignored the second score list instead of '
                                    'combining matching scores.',
                 'hints': [{'level': 1, 'content': 'Think about what each output value should be based on.'},
                           {'level': 2, 'content': 'Trace the first pair from the zipped lists.'},
                           {'level': 3,
                            'content': 'Focus on whether the expression uses both values from each pair.'}]}]}]
