from services.json_manager import loadData, saveData
from services.relationship_manager import retoreRelationship
from cli.menu import display,user_Choice
from models.premium import Premium
from models.regular import Regular
from models.user import User
from models.mealPlans import MealPlan
from models.recipe import Recipe
from services.json_manager import DB_FILE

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
retoreRelationship(users, MealPlans, recipes, data["mealPlans"])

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


def  createPlan():
    if current_user is  None:
        print("Please login first")
        return
    plan1= max([plan.plan_id for plan in MealPlans], default=100) + 1
    name=input("Enter meal Plan name")
    if not name.strip():
       print("Meal plan name cannot be empty.")
       return
    plan2=MealPlan(plan1,name)
    
    try:
      current_user.add_mealPlans(plan2)
      MealPlans.append(plan2)

      saveAll(users,MealPlans,recipes)
      print("Meal plan created successfully")

    except ValueError as error:
        print(error)




def viewPlans():
    if current_user is None:
      print("Please login first:")
      return
    print("Logged in user:", current_user.username)
    print("Number of meal plans:", len(current_user.get_mealPlans()))
    print("Your meal plans")

    for plan in current_user.get_mealPlans():
        print(plan.name)

def viewRecipes():
    print("\nAvailable Recipes")

    for recipe in recipes:
        print(f"ID:{recipe.recipe_id}")
        print(f"Name: {recipe.name}")
        print(f"Preparation: {recipe.preparation_timeline} minutes")
        print("==============")

def Recipe():
    if current_user is None:
        print("Please Login first")
        return
    if not current_user.get_mealPlans():
         print("You don't have any meal plans.")
         return

    print("\nYour Meal Plans")

    for plan in current_user.get_mealPlans():
            print(plan.name)
    plan2=int(input("Enter the meal plan_id"))

    selected_p=None

    for plain in current_user.get_mealPlans():
        if plain.plan_id == plan2:
            selected_p=plain
            break


    if selected_p is None:
        print("Meal plan not found.")
        return
    while True:   
        for recipe in recipes:
            print(f"ID: {recipe.recipe_id} - {recipe.name}")

            recipe_d = int(input("Enter recipe ID: "))

            if recipe_d == 0:
                  break
            selected_r = None
            for recipe in recipes:
              if recipe.recipe_id == recipe_d:
                  selected_r = recipe
                  break
        

            if selected_r is None:
                 print("Recipe not found")
                 continue
    
            try:
               selected_p.add_recipe(selected_r)
               saveAll(users, MealPlans, recipes)
               print(f"{selected_r.name} added to {selected_p.name} successfully!")
               print("Database path:", DB_FILE)
            except ValueError as error:
                print(error)
          
while True:
    display()
    choice=user_Choice()
    if choice == "1":
       account()
    elif choice == "2":
           current_user=logged()
    elif choice == "3":
              viewPlans()
    elif choice == "4":
       createPlan()

    elif choice == "5":
        viewRecipes()

    elif choice == "6":
             Recipe()
   
    elif choice == "7":
      print("Goodbye!")
      break

    else:
     print("invalid choice kindly selected one from 1 to 7")
     print("You selected choice",choice)