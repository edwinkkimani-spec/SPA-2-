from models.user import User
from models.profile import Profile

user1 = User(1, "Edwin", "edwin@example.com")
user2 = User(2, "John", "john@example.com")

profile1 = Profile(101, "Food enthusiast", "0712345678")

user1.add_profile(profile1)

print(user1.profile.profile_id)
print(profile1.user.username)

try:
  user2.add_profile(profile1)
except ValueError as error:
   print(f"Validation successful:{error}")