if __name__ == '__main__':

    # 1.
    natural_10 = set(range(1, 11))
    print("1. Множина натуральних чисел (перші 10):", natural_10)

    # 2.
    print("\n2. Різниця pop() для множини та кортежу:")
    my_set = {1, 2, 3, 4, 5}
    print(f"   Множина до pop(): {my_set}")
    removed = my_set.pop()  # Видаляє ВИПАДКОВИЙ елемент
    print(f"   Видалено: {removed}, множина після: {my_set}")

    my_tuple = (1, 2, 3, 4, 5)
    try:
        my_tuple.pop()
    except AttributeError as e:
        print(f"   Кортеж: AttributeError - кортежі не мають методу pop()")


    # 3.
    print("\n3. Різниця кортежів та множин для баскетболістів/бігунів:")

    basketball_tuple = ("високий", "високий", "швидкий")
    runner_tuple = ("швидкий", "витривалий", "високий")

    basketball_set = {"високий", "високий", "швидкий"}
    runner_set = {"швидкий", "витривалий", "високий"}

    print(f"   Кортеж баскетболіста: {basketball_tuple}")
    print(f"   Множина баскетболіста: {basketball_set}")
    print("   Проблеми з множинами:")
    print("   - Втрачається порядок ознак (пріоритетність)")
    print("   - Втрачається частота ознак (двічі 'високий')")
    print("   - Неможливо індексувати: set[0] - помилка")

    # 4.
    print("\n4. difference() та intersection():")
    A = {1, 2, 3, 4, 5}
    B = {4, 5, 6, 7, 8}

    difference_AB = A.difference(B)  # або A - B
    intersection_AB = A.intersection(B)  # або A & B

    print(f"   A = {A}")
    print(f"   B = {B}")
    print(f"   A.difference(B) = {difference_AB}  (елементи A, яких немає в B)")
    print(f"   A.intersection(B) = {intersection_AB}  (спільні елементи)")

    # 5.
    print("\n5. Множина непарних чисел (цикл):")
    odd_numbers = set()
    for i in range(1, 21):
        if i % 2 != 0:
            odd_numbers.add(i)
    print(f"   {odd_numbers}")

    # Або через set comprehension:
    odd_comprehension = {i for i in range(1, 21) if i % 2 != 0}
    print(f"   Через comprehension: {odd_comprehension}")

    # 6.
    print("\n6. Перевірка наявності елемента:")
    fruits = {"яблуко", "банан", "вишня"}

    # Спосіб 1: оператор in
    if "банан" in fruits:
        print("   Спосіб 1 (in): 'банан' є в множині")

    # Спосіб 2: метод issubset() для одного елемента
    if {"банан"}.issubset(fruits):
        print("   Спосіб 2 (issubset): 'банан' є в множині")

    # 7.
    print("\n7. Видалення дублів у списку:")
    list_with_duplicates = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
    unique_list = list(set(list_with_duplicates))
    print(f"   До: {list_with_duplicates}")
    print(f"   Після: {unique_list}")

    # 8.
    print("\n8. Очищення множини без clear():")
    my_set = {1, 2, 3, 4, 5}
    print(f"   До: {my_set}")

    # Спосіб 1: різниця з самою собою
    my_set -= my_set.copy()
    print(f"   Після (my_set -= my_set.copy()): {my_set}")

    # Спосіб 2: присвоєння нової порожньої множини
    my_set = {1, 2, 3}
    my_set = set()
    print(f"   Після (my_set = set()): {my_set}")

    # Спосіб 3: видалення по одному
    my_set = {1, 2, 3}
    while my_set:
        my_set.pop()
    print(f"   Після (pop у циклі): {my_set}")

    # 9.
    print("\n9. update() vs union():")
    set1 = {1, 2, 3}
    set2 = {3, 4, 5}

    # union() - повертає НОВУ множину, оригінал не змінюється
    set1_copy = set1.copy()
    result = set1_copy.union(set2)
    print(f"   union(): результат = {result}, оригінал = {set1_copy}")

    # update() - ЗМІНЮЄ оригінальну множину
    set1_copy = set1.copy()
    set1_copy.update(set2)
    print(f"   update(): оригінал змінено = {set1_copy}")

    # 10.
    print("\n10. Shallow vs Deep копія:")
    import copy

    simple_set = {1, 2, 3}
    shallow = simple_set.copy()
    deep = copy.deepcopy(simple_set)
    print(f"   Проста множина: shallow і deep однакові")

    original = {frozenset([1, 2]), frozenset([3, 4])}
    shallow_copy = original.copy()
    deep_copy = copy.deepcopy(original)

    print(f"   Оригінал: {original}")
    print(f"   id оригіналу: {id(original)}")
    print(f"   id shallow: {id(shallow_copy)} (інший об'єкт)")
    print(f"   id deep: {id(deep_copy)} (інший об'єкт)")
    print("   Для множин з незмінними елементами різниці практично немає")

    print("\n11. frozenset():")
    regular_set = {1, 2, 3}
    frozen = frozenset([1, 2, 3])

    print(f"   Звичайна множина: {regular_set}")
    print(f"   Frozenset: {frozen}")

    dict_with_frozen = {frozen: "значення"}
    set_of_sets = {frozenset([1, 2]), frozenset([3, 4])}
    print(f"   Словник з frozenset-ключем: {dict_with_frozen}")
    print(f"   Множина з frozenset: {set_of_sets}")

    try:
        frozen.add(4)
    except AttributeError:
        print("   frozenset не можна змінювати (немає add, remove тощо)")

    # 12. Приклад SuperSet (надмножина)
    print("\n12. SuperSet (надмножина):")
    superset = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
    subset1 = {1, 2, 3}
    subset2 = {4, 5, 6}
    not_subset = {1, 2, 100}

    print(f"   Надмножина: {superset}")
    print(f"   Підмножина 1: {subset1}")
    print(f"   Підмножина 2: {subset2}")

    print(f"\n   superset.issuperset(subset1): {superset.issuperset(subset1)}")
    print(f"   superset.issuperset(subset2): {superset.issuperset(subset2)}")
    print(f"   superset.issuperset(not_subset): {superset.issuperset(not_subset)}")

    print(f"\n   superset >= subset1: {superset >= subset1}")
    print(f"   superset > subset1: {superset > subset1}  (строга надмножина)")

    all_permissions = {"read", "write", "delete", "admin"}
    user_permissions = {"read", "write"}
    admin_permissions = {"read", "write", "delete", "admin"}

    print(f"\n   Практичний приклад (права доступу):")
    print(f"   Користувач має всі права: {all_permissions.issubset(user_permissions)}")
    print(f"   Адмін має всі права: {all_permissions.issubset(admin_permissions)}")
