import requests

def fetch_cat_fact():
    url = "https://catfact.ninja/fact"
    
    print("Fetching data from API...")
    
    try:
        
        response = requests.get(url)
        
        
        if response.status_code == 200:
            data = response.json()
            fact = data.get("fact")
            length = data.get("length")
            
            # Display clean, formatted output
            print("\n")
            print("🐾 RANDOM CAT FACT 🐾")
            print(f"Fact: {fact}")
            print(f"Words/Characters: {length}")
            print("\n")
            
        else:
            print(f"Failed to fetch data. Status code: {response.status_code}")
            
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    fetch_cat_fact()