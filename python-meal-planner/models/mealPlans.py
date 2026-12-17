class MealPlan:
    def __init__(self,plan_id,name):
        self.name=name
        self.plan_id=plan_id
        self.user=None
        self.recipes=[]
      
    def addRecipe(self,recipe):
          if recipe in self.recipes:
            raise ValueError("This recipe is already in the meal plan.")
          self.recipes.append(recipe)
    def to_dict(self):
          return  {
             "plan_id":self.plan_id,
             "name":self.name,
             "user_id": self.user.user_id if self.user else None,
             "recipe_ids": [recipe.recipe_id for recipe in self.recipes]
            }
    @classmethod
    def from_dict(cls,data):
               return cls(
                  data["plan_id"],
                  data["name"]
               )