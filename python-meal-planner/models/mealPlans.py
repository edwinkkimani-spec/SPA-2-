class MealPlan:
    def __init__(self,plan_id,name):
        self.name=name
        self.plan_id=plan_id
        self.user=None
        self.recipe =[]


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
                   data["user_id"],
                  data["username"],
                  data["email"]
               )