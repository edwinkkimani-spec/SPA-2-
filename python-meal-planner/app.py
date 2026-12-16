

from services.json_manager import loadData, saveData

# Load existing data
data = loadData()

# Add a new user
data["users"].append({
    "user_id": 1,
    "username": "Edwin",
    "email": "edwin@example.com"
})

# Save updated data
saveData(data)

# Display saved data
print(data)
