import requests

# ================================================================
#  GROUP 1 — YOUR TASKS
#
#  1. The functions below have too many nested if/else blocks.
#     Simplify them using guard clauses (early returns).
#
#  2. Add a docstring to every function explaining:
#       - What the function does
#       - What each argument is
#       - What it returns
#       - An example of how to call it
# ================================================================

BASE_URL = "https://jsonplaceholder.typicode.com"


def get_user_summary(user_id, include_address, include_company):

    response = requests.get(f"{BASE_URL}/users/{user_id}")

    if response.status_code == 200:
        user = response.json()

        summary = {}
        summary["name"] = user["name"]
        summary["email"] = user["email"]

        if include_address == True:
            if user["address"]["city"] != "":
                summary["city"] = user["address"]["city"]
            else:
                summary["city"] = "Unknown"
        else:
            summary["city"] = "Not included"

        if include_company == True:
            if user["company"]["name"] != "":
                summary["company"] = user["company"]["name"]
            else:
                summary["company"] = "No company"
        else:
            summary["company"] = "Not included"

        return summary

    else:
        if response.status_code == 404:
            return None
        else:
            return None


def find_user_by_username(username):

    response = requests.get(f"{BASE_URL}/users")

    if response.status_code == 200:
        users = response.json()

        if len(users) > 0:
            for user in users:
                if user["username"].lower() == username.lower():
                    if user["id"] > 0:
                        if user["email"] != "":
                            return {"found": True, "id": user["id"], "email": user["email"]}
                        else:
                            return {"found": True, "id": user["id"], "email": "No email"}
                    else:
                        return {"found": False}

            return {"found": False}

        else:
            return {"found": False}

    else:
        return {"found": False}
