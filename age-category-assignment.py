# age_category.py

def main():
    print("Age Category Assignment")

    name = input("Enter your name: ")

    try:
        age = int(input("Enter your age: "))

        if 0 <= age <= 12:
            category = "Child"
        elif 13 <= age <= 19:
            category = "Teen"
        elif 20 <= age <= 59:
            category = "Adult"
        elif age >= 60:
            category = "Senior"
        else:
            print("Error: Age cannot be negative.")
            return

        print("\nSummary:")
        print(f"Name: {name}")
        print(f"Age: {age}")
        print(f"Category: {category}")

    except ValueError:
        print("Invalid input! Please enter a valid integer for age.")

if __name__ == "__main__":
    main()

