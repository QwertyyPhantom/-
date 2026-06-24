import json
import os

DATA_FILE = "recipes.json"

# ── Збереження даних ────────────────────────────────────────────────────────

def load_data():
    """Завантажує записи з JSON-файлу.
    Якщо файл не існує — повертає порожній список."""
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_data(records):
    """Записує список записів у JSON-файл."""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)


# ── Допоміжні функції ───────────────────────────────────────────────────────

def next_id(records):
    """Генерує наступний унікальний ідентифікатор."""
    if not records:
        return 1
    return max(r["id"] for r in records) + 1

def print_recipes(records):
    """Виводить список рецептів у вигляді таблиці."""
    if not records:
        print(" Рецептів немає.")
        return
    print(f" {'ID':<4} {'Назва':<25} {'Час (хв)':<10} {'Інгредієнти'}")
    print(" " + "-" * 75)
    for r in records:
        # Обрізаємо занадто довгий список інгредієнтів для компактного виводу таблиці
        ingredients = r['ingredients']
        if len(ingredients) > 30:
            ingredients = ingredients[:27] + "..."
        print(f" {r['id']:<4} {r['name']:<25} {r['time']:<10} {ingredients}")


# ── Основна логіка ──────────────────────────────────────────────────────────

def add_recipe():
    """Запитує дані у користувача і додає новий рецепт."""
    print("\n--- Додавання нового рецепту ---")
    name = input(" Назва рецепту: ").strip()
    if not name:
        print(" Помилка: назва не може бути порожньою.")
        return

    try:
        time_minutes = int(input(" Час приготування (у хвилинах): ").strip())
        if time_minutes <= 0:
            raise ValueError
    except ValueError:
        print(" Помилка: введіть ціле додатне число.")
        return

    ingredients = input(" Інгредієнти (через кому): ").strip()
    if not ingredients:
        print(" Помилка: інгредієнти не можуть бути порожніми.")
        return

    instructions = input(" Інструкція з приготування: ").strip()

    records = load_data()
    records.append({
        "id": next_id(records),
        "name": name,
        "time": time_minutes,
        "ingredients": ingredients,
        "instructions": instructions
    })
    save_data(records)
    print(" ✓ Рецепт успішно додано.")


def show_all():
    """Виводить усі рецепти у вигляді списку."""
    print_recipes(load_data())


def search_recipes():
    """Шукає рецепти за назвою або інгредієнтом."""
    print("\n Шукати за:")
    print(" 1 — назвою")
    print(" 2 — інгредієнтом")
    choice = input(" Ваш вибір: ").strip()
    
    records = load_data()
    
    if choice == "1":
        query = input(" Введіть назву (або її частину): ").strip().lower()
        result = [r for r in records if query in r["name"].lower()]
    elif choice == "2":
        query = input(" Введіть інгредієнт: ").strip().lower()
        result = [r for r in records if query in r["ingredients"].lower()]
    else:
        print(" Невідомий вибір.")
        return
        
    print("\n--- Результати пошуку ---")
    print_recipes(result)


def view_recipe():
    """Показує повну інформацію про конкретний рецепт."""
    try:
        rec_id = int(input("\n Введіть ID рецепту для перегляду: ").strip())
    except ValueError:
        print(" Помилка: введіть ціле число.")
        return
        
    records = load_data()
    recipe = next((r for r in records if r["id"] == rec_id), None)
    
    if not recipe:
        print(" Рецепт з таким ID не знайдено.")
        return
        
    print("\n" + "=" * 50)
    print(f" Назва: {recipe['name']}")
    print(f" Час приготування: {recipe['time']} хв")
    print("-" * 50)
    print(f" Інгредієнти:\n {recipe['ingredients']}")
    print("-" * 50)
    print(f" Інструкція:\n {recipe['instructions'] if recipe['instructions'] else 'Не додана'}")
    print("=" * 50)


def delete_recipe():
    """Видаляє рецепт за ідентифікатором."""
    try:
        rec_id = int(input(" ID рецепту для видалення: ").strip())
    except ValueError:
        print(" Помилка: введіть ціле число.")
        return
        
    records = load_data()
    new_records = [r for r in records if r["id"] != rec_id]
    
    if len(new_records) == len(records):
        print(" Рецепт не знайдено.")
        return
        
    save_data(new_records)
    print(" ✓ Рецепт видалено.")


# ── Меню ────────────────────────────────────────────────────────────────────

def menu():
    """Головний цикл програми з текстовим меню."""
    actions = {
        "1": add_recipe,
        "2": show_all,
        "3": search_recipes,
        "4": view_recipe,
        "5": delete_recipe,
    }
    
    while True:
        print("\n" + "=" * 40)
        print(" Бібліотека рецептів")
        print("=" * 40)
        print(" 1. Додати рецепт")
        print(" 2. Переглянути всі рецепти (список)")
        print(" 3. Пошук рецепту")
        print(" 4. Відкрити деталі рецепту")
        print(" 5. Видалити рецепт")
        print(" 0. Вийти")
        
        choice = input("\n Ваш вибір: ").strip()
        
        if choice == "0":
            print(" Смачного! До побачення!")
            break
            
        action = actions.get(choice)
        if action:
            action()
        else:
            print(" Невідома команда.")

if __name__ == "__main__":
    menu()