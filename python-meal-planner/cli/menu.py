from rich.console import Console
from rich.panel import Panel

console = Console()
def display():
    menu = """
    1. Create Account
    2. Login
    3. View Logged in
    4. Create Meal Plan
    5. View Recipes
    6. Assign Recipe
    7. Exit
    """
    console.print(Panel(menu, title="Meal Planner", border_style="cyan"))

def user_Choice():
    choice =input("Enter your choice (1-7)")
    return choice

