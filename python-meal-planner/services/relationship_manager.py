def retoreRelationship(users, mealPlans, recipes,mealPlan_data):


    users_by_id = {user.user_id: user for user in users}

    mealPlans_id = {
    plan.plan_id:  plan for plan in mealPlans
    }

    recipes_id = {
    recipe.recipe_id : recipe for recipe in recipes
    }

    for planData in mealPlan_data:
        user= users_by_id.get(planData["user_id"])
        plan= mealPlans_id.get(planData["plan_id"])

        if plan and user :
            user.add_mealPlans(plan)


    for planData in mealPlan_data:
        plan= mealPlans_id.get(planData["plan_id"])


        if plan:
            for recipe_id in planData["recipe_ids"]:
                recipe = recipes_id.get(recipe_id)

                if recipe:
                     plan.recipes.append(recipe)