from models.regular import Regular
from models.premium import Premium

regular = Regular(1, "Edwin", "edwin@example.com")
Vip = Premium(2, "John", "john@example.com")


print(user1.profile.profile_id)
print(profile1.user.username)

try:
  user2.add_profile(profile1)
except ValueError as error:
   print(f"Validation successful:{error}")