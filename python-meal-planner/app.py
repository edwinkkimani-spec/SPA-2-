from services.json_manager import loadData, saveData
from services.relationship_manager import retoreRelationship
from cli.menu import display,user_Choice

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
while True:
    display()
    choice=user_Choice()
    if choice == "1":

      print("Create Account selected")
    elif choice == "2":
      print("View My Meal plans selcted")

    elif choice == "3":
      print("Create Meal plan selected")

    elif choice == "4":
      print("View Recipes Selected")

    elif choice == "5":
      print("Goodbye!")
      break

    else:
     print("invalid choice kindly selected one from 1 to 5")
     print("You selected choice",choice)