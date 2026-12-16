from services.json_manager import loadData, saveData
from services.relationship_manager import retoreRelationship
from cli.menu import display,user_Choice
from models.premium import Premium
from models.regular import Regular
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

def account(): 

    username=input("Enter your username").strip()
    email=input("Enter your email").strip()

      
    for user in users:
          if user.email.strip().lower() == email.lower():
            print("An account with this email already exists.")
            return
    print("1.Regular Access")
    print("2.Premium Access")

    choices=input("Choose account type")
    user_id = max([user.user_id for user in users], default=0) + 1

    if choices == "1":
       user=Regular(user_id,username,email)

    elif choices == "2":
        user=Premium(user_id,username,email)
    else:
       print("Invalid account choice.")
       return

    users.append(user)
    saveAll(users,MealPlans,recipes)
    print("Data loaded, relationships restored and saved successfully!")
    print(f"Account created successfully for {username}")

def logged():
    email=input("Enter your email: ").strip()
    for user in users:
              if user.email.lower() == email.lower():
                print(f"Welcome,{user.username}!")
                return user
    print("Account not found")
    return None
current_user = None
while True:
    display()
    choice=user_Choice()
    if choice == "1":
       account()
    elif choice == "2":
           current_user=logged()
    elif choice == "3":
              if current_user is None:
               print("Please Login first")
              else:
                  print(Meal)

    elif choice == "4":
      print("View Recipes Selected")

    elif choice == "5":
      print("Goodbye!")
      break

    else:
     print("invalid choice kindly selected one from 1 to 5")
     print("You selected choice",choice)