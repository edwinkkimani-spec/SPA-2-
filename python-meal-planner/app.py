from models.recipe import Recipe


recipe2 = Recipe(1, "Edwin", "35")


print(recipe2.preparation_timeline)

recipe2.preparation=20
print(recipe2.preparation_timeline)

try:
    recipe2._preparation_timeline=-20
except ValueError as error:
    print(error)