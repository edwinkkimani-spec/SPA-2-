from models.user import User

class Regular(User):
    def __init__(self, user_id, username, email):
        super().__init__(user_id, username, email)

    def  level(self):
        return  "Regular access"