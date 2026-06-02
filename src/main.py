import requests

try:
    response = requests.get(
        "https://dummyjson.com/quotes/random"
    )

    if response.status_code == 200:
        data = response.json()

        print("\nQuote:")
        print(data["quote"])
        print(f"\n— {data['author']}")

    else:
        print("Failed to fetch quote.")

except Exception as e:
    print(f"Error: {e}")
