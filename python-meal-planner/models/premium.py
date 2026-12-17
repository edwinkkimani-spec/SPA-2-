from models.user import User

class Premium(User):
   def __init__(self, user_id, username, email):
      super().__init__(user_id, username, email,"Premium") 

   def level(self):
      return "Vip"
   def add_mealPlans(self, mealPlans):
      super().add_mealPlans(mealPlans)