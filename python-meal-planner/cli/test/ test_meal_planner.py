from models.mealPlans import MealPlan
from models.recipe import Recipe

def test_meal_plan_creation():
    plan = MealPlan(101, "Monday Plan")

    assert plan.name == "Monday Plan"
    assert plan.plan_id == 101
    assert plan.recipes == []
def test_add_recipe():
    plan = MealPlan(101, "Monday Plan")
    recipe = Recipe(1, "Chicken Salad", 30)

    plan.add_recipe(recipe)

    assert recipe in plan.recipes
def test_addition():
    assert 2 + 3 == 5