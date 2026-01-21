contacts = {
    "Олександр": {"телефон": "+380501234567", "місто": "Київ", "email": "alex@gmail.com"},
    "Марія": {"телефон": "+380671112233", "місто": "Львів", "email": "maria@ukr.net"},
    "Андрій": {"телефон": "+380931234567", "місто": "Київ", "email": "andrii@gmail.com"},
    "Оксана": {"телефон": "+380501111111", "місто": "Одеса", "email": "oksana@mail.com"},
    "Дмитро": {"телефон": "+380672222222", "місто": "Харків", "email": "dmytro@gmail.com"}
}
print("1. Словник контактів:")
for name, info in contacts.items():
    print(f"   {name}: {info}")

print("\n2. Пошук даних про себе (Олександр):")
my_data = contacts["Олександр"]
print(f"   {my_data}")

my_data_safe = contacts.get("Олександр", "Не знайдено")
print(f"   Через get(): {my_data_safe}")

print("\n3. Чи є Сураєв серед друзів?")
if "Сураєв" in contacts:
    print("   Так, Сураєв є в контактах!")
else:
    print("   Ні, Сураєва немає в контактах :(")

print("\n4. Словник як ітератор:")

print("   По ключах:")
for name in contacts:
    print(f"      {name}")

print("   По значеннях:")
for info in contacts.values():
    print(f"      {info['телефон']}")

print("   По парах (ключ, значення):")
for name, info in contacts.items():
    print(f"      {name} -> {info['місто']}")

print("\n5. Друзі з Києва:")
kyiv_friends = [name for name, info in contacts.items() if info["місто"] == "Київ"]
if kyiv_friends:
    print(f"   Знайдено: {', '.join(kyiv_friends)}")
else:
    print("   Немає друзів з Києва")

print("\n6. Пошук за номером телефону:")
search_phone = "+380671112233"

found_person = None
for name, info in contacts.items():
    if info["телефон"] == search_phone:
        found_person = name
        break

if found_person:
    print(f"   Номер {search_phone} належить: {found_person}")
else:
    print(f"   Номер {search_phone} не знайдено")

print("\n7. Доступ до неіснуючого ключа:")

try:
    data = contacts["Невідомий"]
except KeyError as e:
    print(f"   contacts['Невідомий'] -> KeyError: {e}")

data = contacts.get("Невідомий")
print(f"   contacts.get('Невідомий') -> {data}")

data = contacts.get("Невідомий", "Контакт не знайдено")
print(f"   contacts.get('Невідомий', 'Контакт не знайдено') -> {data}")

print("\n8. Кілька записів з однаковим ключем:")

test_dict = {
    "Олег": "перший запис",
    "Олег": "другий запис",
    "Олег": "третій запис"
}
print(f"   Результат: {test_dict}")
print("   Висновок: залишається лише останнє значення!")

contacts_multi = {
    "Олег": [
        {"телефон": "+380501111111", "тип": "робочий"},
        {"телефон": "+380672222222", "тип": "особистий"}
    ]
}
print(f"   Рішення (список значень): {contacts_multi}")

print("\n9. Об'єднання словників:")
dict1 = {"a": 1, "b": 2, "c": 3}
dict2 = {"c": 30, "d": 4, "e": 5}

print(f"   dict1: {dict1} (кількість: {len(dict1)})")
print(f"   dict2: {dict2} (кількість: {len(dict2)})")
print(f"   Сума: {len(dict1)} + {len(dict2)} = {len(dict1) + len(dict2)}")

merged = {**dict1, **dict2}  # або dict1 | dict2 в Python 3.9+
print(f"   Об'єднаний: {merged} (кількість: {len(merged)})")
print(f"   {len(merged)} < {len(dict1) + len(dict2)}, бо ключ 'c' був в обох!")

print("\n10. Різниця pop() для Dictionary та List:")

my_list = [10, 20, 30, 40]
print(f"   List до: {my_list}")
removed_list = my_list.pop()
print(f"   list.pop() -> {removed_list}, List після: {my_list}")
removed_list = my_list.pop(0)
print(f"   list.pop(0) -> {removed_list}, List після: {my_list}")

my_dict = {"a": 1, "b": 2, "c": 3}
print(f"\n   Dict до: {my_dict}")
removed_dict = my_dict.pop("b")
print(f"   dict.pop('b') -> {removed_dict}, Dict після: {my_dict}")

try:
    my_dict.pop()
except TypeError as e:
    print(f"   dict.pop() без ключа -> TypeError: потрібен ключ")

print("\n11. Shallow копія словника:")
import copy

original = {
    "ім'я": "Олександр",
    "телефони": ["+380501234567", "+380671234567"],
    "адреса": {"місто": "Київ", "вулиця": "Хрещатик"}
}

shallow = original.copy()
deep = copy.deepcopy(original)

print(f"   Оригінал: {original}")

shallow["телефони"].append("+380991111111")
shallow["адреса"]["вулиця"] = "Бульвар Шевченка"

print(f"\n   Після зміни shallow копії:")
print(f"   Оригінал: {original}")
print(f"   Shallow:  {shallow}")
print(f"   Deep:     {deep}")

print("\n   Висновок: shallow копія змінила оригінал!")
print("   (вкладені об'єкти посилаються на ті ж дані)")

print("\n12. Аналоги Dictionary в інших мовах програмування:")

