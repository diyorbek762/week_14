def check_ingredients(pantry_list, recipe_list):
    recipe_set = { item.lower() for item in recipe_list}
    pantry_set = { item.lower() for item in pantry_list}
    missing_items = recipe_set - pantry_set
    available_items = pantry_set & recipe_set
    missing_items=list(missing_items)
    available_items=list(available_items)
    missing_items.sort()
    available_items.sort()
    return missing_items, available_items

pantry = ["Eggs", "flour", "Milk", "eggs", "salt"]
recipe = ["flour", "milk", "Sugar", "Eggs", "butter"]
check_ingredients(pantry, recipe)
missing, available = check_ingredients(pantry, recipe)
print(f"Need to buy: {missing}")
print(f"Already have: {available}")