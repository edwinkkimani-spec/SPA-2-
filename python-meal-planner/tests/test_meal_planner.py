from models.mealPlans import MealPlan

def test_meal_plan_creation():
    plan = MealPlan(101, "Monday Plan")

    assert plan.plan_id == 101
    assert plan.name == "Monday Plan"
    assert plan.recipes == []
from models.recipe import Recipe

def test_add_recipe():
    plan = MealPlan(102, "Tuesday Plan")
    recipe = Recipe(1, "Chicken Salad", 30)

    plan.addRecipe(recipe)

    assert recipe in plan.recipes