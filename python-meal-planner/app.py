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

users=[User.from_dict() for user in ["users"]],

MealPlans=[
  MealPlan.from_dict() for plan in ["mealPlans"]
  ],

recipes =[
     Recipe.from_dict() for plan in ["recipes"]
]

retoreRelationship(users, MealPlans, recipes, data["mealPlans"])
saveAll(users,MealPlans,recipes)

print("Data loaded, relationships restored and saved successfully!")