from services.json_manager import loadData, saveData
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
