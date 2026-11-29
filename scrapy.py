
import requests
from bs4 import BeautifulSoup

# Read our local HTML file
with open("index.html", "r", encoding="utf-8") as file:
    html_content = file.read()

# Parse HTML
soup = BeautifulSoup(html_content, "html.parser")

# Extract restaurant name
restaurant = soup.find("h1").get_text(strip=True)

print("RESTAURANT:", restaurant)
print("\nFOOD MENU")
print("-" * 40)

# Find all food items
food_items = soup.find_all("div", class_="food-item")

for food in food_items:

    name = food.find("h3", class_="food-name").get_text(strip=True)

    description = food.find(
        "p", class_="description"
    ).get_text(strip=True)

    price = food.find(
        "span", class_="price"
    ).get_text(strip=True)

    print("Food:", name)
    print("Description:", description)
    print("Price: TZS", price)
    print("-" * 40)


# Extract contact information
print("\nCONTACT INFORMATION")
print("-" * 40)

phone = soup.find("p", class_="phone").get_text(strip=True)
email = soup.find("p", class_="email").get_text(strip=True)
address = soup.find("p", class_="address").get_text(strip=True)

print(phone)
print(email)
print(address)
