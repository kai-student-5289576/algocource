if __name__ == '__main__':

    nested_tuple = ((1, 2, 3), ("a", "b"), (True, False))
    print("1. Вкладені кортежі:", nested_tuple, "\n")

    # 2. К
    mixed_tuple = (42, "hello", 3.14, True, None, [1, 2], {"key": "value"}, (1, 2))
    print("2. Кортеж з різними типами:", mixed_tuple, "\n")

    # 3. П
    first_three = mixed_tuple[:3]
    print("3. Перші три елементи:", first_three, "\n")

    # 4. В
    without_none = tuple(item for item in mixed_tuple if item is not None)
    print("4. Без None:", without_none, "\n")

    # 5. К
    single_tuple = (42,)
    print("5. Кортеж з одним елементом:", single_tuple, "| тип:", type(single_tuple), "\n")

    # 6. Ф
    numbers = (1, 2, 2, 3, 2, 4, 2)
    count_twos = numbers.count(2)
    print("6. count(2) для", numbers, "=", count_twos, "\n")

    # 7. Ф
    fruits = ("яблуко", "банан", "вишня", "банан")
    banana_index = fruits.index("банан")
    print("7. index('банан') для", fruits, "=", banana_index, "\n")

    # 8. Ф
    sample = (1, 2, 3, 4, 5)
    print("8. len() для", sample, "=", len(sample), "\n")

    # 9. Ф
    unsorted = (5, 2, 8, 1, 9)
    sorted_list = sorted(unsorted)
    sorted_tuple = tuple(sorted(unsorted))
    print("9. sorted() для", unsorted, "=", sorted_list, "(список)")
    print("   Як кортеж:", sorted_tuple, "\n")

    # 10.
    tuple1 = (1, 2, 3)
    tuple2 = (4, 5, 6)
    concatenated = tuple1 + tuple2
    print("10. Конкатенація:", tuple1, "+", tuple2, "=", concatenated, "\n")

    # 11.
    test1 = (True, False, True)
    test2 = (True, True, True)
    test3 = (False, False, False)
    test4 = (0, "", None)
    test5 = (1, "hello", [1])

    print("11. Різниця any() та all():")
    print(f"    {test1}: any={any(test1)}, all={all(test1)}")
    print(f"    {test2}: any={any(test2)}, all={all(test2)}")
    print(f"    {test3}: any={any(test3)}, all={all(test3)}")
    print("    any() - True, якщо хоча б один елемент True")
    print("    all() - True, якщо всі елементи True", "\n")

    # 12.
    numbers_tuple = (5, 2, 8, 1)
    strings_tuple = ("banana", "apple", "cherry")

    print("12. min() та max():")
    print(f"    Числа {numbers_tuple}: min={min(numbers_tuple)}, max={max(numbers_tuple)}")
    print(f"    Рядки {strings_tuple}: min={min(strings_tuple)}, max={max(strings_tuple)}", "\n")

    mixed = (1, "hello", 3.14)
    print(f"    Змішані типи {mixed}:")


