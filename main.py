import json
import random
from datetime import datetime

def load_data():
    # Opens the JSON file in read mode
    try:
        with open('tips.json', 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        print("Error: tips.json file not found.")
        return None

def save_to_file(content):
    # Appends the generated content to output.txt
    with open('output.txt', 'a') as file:
        file.write(content + "\n")
    print("--- Result saved to output.txt ---")

def main():
    data = load_data()
    if not data:
        return

    print("Welcome to the Smart Student Assistant!")
    name = input("Please enter your name: ")
    print(f"\nHello, {name}! Let's make today productive.")

    while True:
        print("\nMenu Options:")
        print("1. Generate Study Tips")
        print("2. Generate Motivation Quote")
        print("3. Display Current Date & Time")
        print("4. Exit")
        
        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            tip = random.choice(data['tips'])
            result = f"Study Tip for {name}: {tip}"
            print(f"\n{result}")
            save_to_file(result)

        elif choice == '2':
            quote = random.choice(data['quotes'])
            result = f"Motivation for {name}: {quote}"
            print(f"\n{result}")
            save_to_file(result)

        elif choice == '3':
            now = datetime.now()
            time_string = now.strftime("%Y-%m-%d %H:%M:%S")
            result = f"Current Date & Time: {time_string}"
            print(f"\n{result}")
            save_to_file(result)

        elif choice == '4':
            print("Goodbye! Happy studying.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()