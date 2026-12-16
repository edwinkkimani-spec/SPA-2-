from models.recipe import Recipe

# Create a Recipe object
recipe = Recipe(1, 25, "Chicken Salad")

# Convert the object into a dictionary
recipe_data = recipe.to_dict()
print("Dictionary:", recipe_data)

# Reconstruct the object
new_recipe = Recipe.from_dict(recipe_data)

print("Recipe name:", new_recipe.name)
print("Preparation time:", new_recipe.preparation_timeline)

try:
    recipe.preparation_timeline = -10
except ValueError as error:
    print(error)