class User:
    def __init__(self,user_id,username,email):
        self.user_id =user_id
        self.username=username
        self.email=email
        self.mealPlans=[]

    def add_mealPlan(self,profile):

        if self.profile is not None:
            raise ValueError("User alrady has a profile.")
        
        if profile.user is not None:
            raise ValueError("This profile belongs to another user")

        self.profile = profile
        profile.user = self

        def display_info(self):
            print(f"User ID: {self.user_id}")
            print(f"Username: {self.username}")
            print(f"Email: {self.email}")