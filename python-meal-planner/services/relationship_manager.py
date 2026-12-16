def retoreRelationship(users, mealPlans, recipes):


    users_by_id = {user.user_id: user for user in users}

    mealPlans_id = {
    plan.plan_id:  plan for plan in mealPlans
    }

    recipes_id = {
    recipe.recipe_id : recipe for recipe in recipes
    }

    for plan in mealPlans:
        user= users_by_id.get(plan.user_id)