from models.user import User

class Regular(User):
    def __init__(self, user_id, username, email):
        super().__init__(user_id, username, email,"Regular")

    def  level(self):
        return  "Regular access"