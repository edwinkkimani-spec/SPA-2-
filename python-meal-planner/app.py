from services.json_manager import loadData, saveData
from services.relationship_manager import retoreRelationship

from models.user import User
from models.mealPlans import MealPlan
from models.recipe import Recipe

def saveAll(users,mealPlans,recipes):

    data ={
        "users": [user.to_dict() for user in users],

        "mealPlans": [plan.to_dict() for plan in mealPlans],

        "recipes": [recipe.to_dict() for recipe in recipes]
    }

    saveData(data)

data=loadData()

users=[User.from_dict(item) for item in data ["users"]]

MealPlans=[
  MealPlan.from_dict(item) for item in data ["mealPlans"]
  ]

recipes =[
     Recipe.from_dict(item) for item in data ["recipes"]
]

print("Users:", len(users))
print("Meal plans:", len(MealPlans))
print("Recipes:", len(recipes))
print(type(MealPlans))
retoreRelationship(users, MealPlans, recipes, data["mealPlans"])
print("User:", users[0].username)

print("Meal plans belonging to user:")
for plan in users[0].get_mealPlans():
    print(plan.name)

print("Recipes in each meal plan:")
for plan in MealPlans:
    print(plan.name)
    for recipe in plan.recipes:
        print(" -", recipe.name)
saveAll(users,MealPlans,recipes)

print("Data loaded, relationships restored and saved successfully!")