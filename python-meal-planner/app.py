from models.regular import Regular
from models.premium import Premium

regular = Regular(1, "Edwin", "edwin@example.com")
Vip = Premium(2, "John", "john@example.com")


print(regular.username)
print(regular.email)

print(regular.level())
print(Vip.level())