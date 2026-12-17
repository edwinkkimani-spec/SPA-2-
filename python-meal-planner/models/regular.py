from models.user import User

class Regular(User):
    def __init__(self, user_id, username, email):
        super().__init__(user_id, username, email,"Regular")

    def  level(self):
        return  "Regular access"
    def add_mealPlans(self, mealPlans):
        if len(self.mealPlans)>=3:
         raise ValueError("Regular users can only have 3 meal plans")
        super().add_mealPlans(mealPlans)