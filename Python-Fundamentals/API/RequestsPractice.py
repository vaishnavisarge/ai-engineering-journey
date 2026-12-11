import requests

BASE_URL="https://jsonplaceholder.typicode.com"

#1. GET method -fetch food items

def get_food_items():
    print("\n --AVAILABLE FOODS--")

    params={
        "userId": 1,
        "_limit":5
    }

    headers={
        "Accept": "application/json"
    }

    try:

        response= requests.get(
            f"{BASE_URL}/posts",
            params=params,
            headers=headers,
            timeout=10
        )

        print("Status Code:", response.status_code)

        response.raise_for_status()

        food_data= response.json()

        for items in food_data:
            print("ID:", items["id"])
            print("Food:", items["title"])
            print("---------")

    except requests.exceptions.RequestException as error:
        print("GET error:", error)


#2. POST REQUSET- Place a food order
def place_order():
    print("\n ---PLACE NEW ORDER----")

    order={
        "title":"Sandwich",
        "body":"Quantity: 2 | Total: 160",
        "userId": 1
    }

    headers={
        "Content-Type":"application/json"
    }

    try:
        response= requests.post(
            f"{BASE_URL}/posts",
            json=order,
            headers=headers,
            timeout=10
        )

        print("Status code:", response.status_code)

        if response.status_code==201:

            order_details= response.json()
            print("Order placed successfully!")
            print("Order ID:", order_details["id"])
            print("Order Name:", order_details["title"])

        else:
            print("Order failed!")

    except requests.exceptions.RequestException as error:
        print("POST Error: ", error)

get_food_items()
place_order()
