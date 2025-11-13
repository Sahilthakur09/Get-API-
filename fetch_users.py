import requests
import sys


def fetch_users(only_cities_starting_with_s: object = False) -> None:
    url = "https://jsonplaceholder.typicode.com/users"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching users from API: {e}")
        sys.exit(1)

    try:
        users = response.json()
    except ValueError:
        print("Error: Received non-JSON response from API")
        sys.exit(1)

    if not isinstance(users, list) or len(users) == 0:
        print("No users found in the API response.")
        sys.exit(1)

    count = 1
    for user in users:
        name = user.get("name", "<no name>")
        username = user.get("username", "<no username>")
        email = user.get("email", "<no email>")
        city = user.get("address", {}).get("city", "<no city>")

        if only_cities_starting_with_s:
            if not city or not city.startswith("S"):
                continue

        print(f"User {count}:")
        print(f"Name: {name}")
        print(f"Username: {username}")
        print(f"Email: {email}")
        print(f"City: {city}")
        print("------------------------")
        count += 1


if __name__ == "__main__":
    # Optional: you can pass a command-line arg to enable the bonus part
    only_s = False
    if len(sys.argv) > 1 and sys.argv[1].lower() == "--only-s":
        only_s = True

    fetch_users(only_cities_starting_with_s=only_s)

