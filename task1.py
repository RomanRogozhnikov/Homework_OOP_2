def create_cook_book(filename="files/recipes.txt"):

    cook_book = {}

    try:
        with open(filename, 'r', encoding='utf-8') as file:
            while True:
                dish_name = file.readline().strip()
                if not dish_name:
                    break
                ingredient_count = int(file.readline().strip())
                ingredients = []

                for _ in range(ingredient_count):
                    ingredient_line = file.readline().strip()
                    if not ingredient_line:
                        break

                    parts = [part.strip() for part in ingredient_line.split('|')]
                    if len(parts) == 3:
                        ingredient = {
                            'ingredient_name': parts[0],
                            'quantity': parts[1],
                            'measure': parts[2]
                        }
                        ingredients.append(ingredient)

                cook_book[dish_name] = ingredients


                file.readline()

    except FileNotFoundError:
        print(f"Файл {filename} не найден!")
        return None

    return cook_book

cook_book = create_cook_book()


if cook_book:
    print("cook_book = {")
    for dish, ingredients in cook_book.items():
        print(f"  '{dish}': [")
        for ing in ingredients:
            print(
                f"    {{'ingredient_name': '{ing['ingredient_name']}', 'quantity': {ing['quantity']}, 'measure': '{ing['measure']}'}},")
        print("    ],")
    print("}")
else:
    print("Не удалось создать кулинарную книгу")