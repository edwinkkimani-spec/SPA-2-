def retoreRelationship(users, mealPlans, recipes,mealPlan_data):


    users_by_id = {user.user_id: user for user in users}

    mealPlans_id = {
    plan.plan_id:  plan for plan in mealPlans
    }

    recipes_id = {
    recipe.recipe_id : recipe for recipe in recipes
    }

    for planData in mealPlan_data:
        user= users_by_id.get(planData.data["user_id"])
        plan= mealPlans_id.get(planData.data["plan_id"])

        if plan and user :
            user.add_mealPlans(plan)