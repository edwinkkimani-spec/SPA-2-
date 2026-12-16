
from models.user import User
from models.mealPlans import MealPlan

# Create a user
user1 = User(1, "Edwin", "edwin@example.com")

# Create meal plans
plan1 = MealPlan(101, "Monday Meal Plan")
plan2 = MealPlan(102, "Tuesday Meal Plan")
plan3 = MealPlan(103, "Friday Meal Plan")

# Connect meal plans to the user
user1.add_mealPlans(plan1)
user1.add_mealPlans(plan2)
user1.add_mealPlans(plan3)

# Display meal plans
for plan in user1.mealPlans:
    print(plan.name)

# Check ownership
print(plan1.user.username)
