class User:
    def __init__(self,user_id,username,email):
        self.user_id =user_id
        self.username=username
        self.email=email
        self.mealPlans=[]

    def add_mealPlans(self,mealPlans):

        if mealPlans.user is not None:
            raise ValueError("User alrady has a profile.")
        
        self.mealPlans.append(mealPlans)
        mealPlans.user=self

    def to_dict(self):
          return  {
                 "User_id":self.user_id,
                 "Username":self.username,
                 "email":self.email

            }
    def get_mealPlans(self):
         return self.mealPlans



        
    @classmethod
    def from_dict(cls,data):
            return cls(
                data["user_id"],
               data["username"],
               data["email"]
            )