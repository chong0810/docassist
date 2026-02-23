# profile_card.py
# Mini-project: Build a profile card from user input (Lesson 2)

DEBUG = False  # set to True to print debug info

print("=== Profile Card Builder ===")

# 1) Collect inputs (input() always returns a string)
name = input("What is your name? ")
city = input("What city do you live in? ")
favorite_food = input("What is your favorite food? ")
birth_year_text = input("What year were you born? ")

# 2) Clean up inputs (strip removes spaces at the ends)
name = name.strip()
city = city.strip()
favorite_food = favorite_food.strip()
birth_year_text = birth_year_text.strip()

# Optional: normalize formatting
name = name.title()              # "daniel hong" -> "Daniel Hong"
city = city.title()              # "colorado springs" -> "Colorado Springs"
favorite_food = favorite_food.lower()  # "Ramen" -> "ramen"

# Debug prints: shows values + types (useful when things go wrong)
if DEBUG:
    print("DEBUG name =", name, "type =", type(name))
    print("DEBUG city =", city, "type =", type(city))
    print("DEBUG favorite_food =", favorite_food, "type =", type(favorite_food))
    print("DEBUG birth_year_text =", birth_year_text, "type =", type(birth_year_text))

# 3) Validate + convert birth year (avoid crashing on bad input)
while True:
    if birth_year_text.isdigit():
        birth_year = int(birth_year_text)  # "2000" -> 2000
        break
    else:
        print("Please enter a year using digits only (example: 2001).")
        birth_year_text = input("What year were you born? ").strip()

# 4) Compute approximate age
current_year = 2026
age = current_year - birth_year

# 5) Build the profile card output
line = "-" * 34  # repeats "-" 34 times

print("\n" + line)
print(f"Name:           {name}")
print(f"City:           {city}")
print(f"Favorite food:  {favorite_food}")
print(f"Age (approx):   {age}")
print(line)

print(f"\nNice to meet you, {name}! 😄")