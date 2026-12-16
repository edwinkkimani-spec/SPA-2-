class User:
    def __init__(self,user_id,username,email,account_type="Regular"):
        self.user_id =user_id
        self.username=username
        self.email=email
        self.account_type=account_type
        self.mealPlans=[]

    def add_mealPlans(self,mealPlans):

        if mealPlans.user is not None:
            raise ValueError("The meal plan belongs to a user")
        
        self.mealPlans.append(mealPlans)
        mealPlans.user=self

    def to_dict(self):
          return  {
                 "user_id":self.user_id,
                 "username":self.username,
                 "email":self.email,
                 "account_type": self.account_type

            }
    def get_mealPlans(self):
         return self.mealPlans



        
    @classmethod
    def from_dict(cls,data):
        from models.premium import Premium
        from models.regular import Regular
        account_type=data.get("account_type","Regular")
        if account_type == "Premium":
                 return Premium(
                      data["user_id"],
                      data["username"],
                      data["email"]
                 )

        return Regular(
                     data["user_id"],
                     data["username"],
                     data["email"]  
                 )

