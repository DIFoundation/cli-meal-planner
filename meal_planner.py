from utils import search_meals_by_name, search_meals_by_ingredient, get_meal_details, save_json, load_json

MEAL_PLAN_FILE = "meal_plan.json"
FAV_FILE = "meals.json"

# Load existing data
meal_plan = load_json(MEAL_PLAN_FILE)
favorites = load_json(FAV_FILE)

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

def display_meal(meal):
    print(f"\nName: {meal['strMeal']}")
    print(f"Category: {meal['strCategory']}")
    print(f"Cuisine: {meal['strArea']}")
    print("Ingredients:")
    for i in range(1, 21):
        ingredient = meal.get(f"strIngredient{i}")
        measure = meal.get(f"strMeasure{i}")
        if ingredient and ingredient.strip():
            print(f" - {ingredient} : {measure}")
    print(f"Instructions:\n{meal['strInstructions']}\n")

def add_to_favorites(meal):
    favorites[meal["idMeal"]] = meal
    save_json(FAV_FILE, favorites)
    print(f"{meal['strMeal']} added to favorites.")

def add_to_meal_plan(day, meal):
    if day not in meal_plan:
        meal_plan[day] = []
    meal_plan[day].append(meal)
    save_json(MEAL_PLAN_FILE, meal_plan)
    print(f"{meal['strMeal']} added to {day}'s plan.")

def view_meal_plan():
    shopping_list = {}
    for day, meals in meal_plan.items():
        print(f"\n{day}:")
        for meal in meals:
            print(f" - {meal['strMeal']}")
            for i in range(1, 21):
                ingredient = meal.get(f"strIngredient{i}")
                measure = meal.get(f"strMeasure{i}")
                if ingredient and ingredient.strip():
                    shopping_list[ingredient] = shopping_list.get(ingredient, 0) + 1
    print("\nCombined Shopping List:")
    for ingredient, count in shopping_list.items():
        print(f" - {ingredient} x {count}")

def main():
    while True:
        print("\n1. Search meal by name\n2. Search meal by ingredient\n3. View favorites\n4. View weekly plan\n5. Exit")
        choice = input("Select an option: ")

        if choice == "1":
            name = input("Enter meal name: ")
            meals = search_meals_by_name(name)
            if meals:
                for idx, meal in enumerate(meals):
                    print(f"{idx + 1}. {meal['strMeal']}")
                sel = int(input("Select a meal number to view details: ")) - 1
                meal_details = get_meal_details(meals[sel]["idMeal"])
                display_meal(meal_details)
                add_fav = input("Add to favorites? (y/n): ")
                if add_fav.lower() == 'y':
                    add_to_favorites(meal_details)
                add_plan = input("Add to meal plan? (y/n): ")
                if add_plan.lower() == 'y':
                    day = input(f"Enter day ({'/'.join(DAYS)}): ")
                    add_to_meal_plan(day, meal_details)
            else:
                print("No meals found.")

        elif choice == "2":
            ingredient = input("Enter ingredient: ")
            meals = search_meals_by_ingredient(ingredient)
            if meals:
                for idx, meal in enumerate(meals):
                    print(f"{idx + 1}. {meal['strMeal']}")
                sel = int(input("Select a meal number to view details: ")) - 1
                meal_details = get_meal_details(meals[sel]["idMeal"])
                display_meal(meal_details)
            else:
                print("No meals found.")

        elif choice == "3":
            if favorites:
                for meal in favorites.values():
                    display_meal(meal)
            else:
                print("No favorites yet.")

        elif choice == "4":
            view_meal_plan()

        elif choice == "5":
            break

        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()