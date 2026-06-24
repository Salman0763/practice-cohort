import requests

# ================================================================
#  GROUP 3 — YOUR TASKS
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


def get_todos(user_id, only_completed):

    if user_id <= 0:
        return None
    else:
        response = requests.get(f"{BASE_URL}/todos", params={"userId": user_id})

        if response.status_code == 200:
            todos = response.json()

            if len(todos) == 0:
                return []
            else:
                result = []

                for todo in todos:
                    if only_completed == True:
                        if todo["completed"] == True:
                            item = {}
                            item["id"] = todo["id"]
                            item["title"] = todo["title"]
                            item["done"] = True
                            result.append(item)
                    else:
                        if todo["completed"] == False:
                            item = {}
                            item["id"] = todo["id"]
                            item["title"] = todo["title"]
                            item["done"] = False
                            result.append(item)

                return result

        else:
            return None


def get_todo_status_summary(user_id):

    response = requests.get(f"{BASE_URL}/todos", params={"userId": user_id})

    if response.status_code == 200:
        todos = response.json()

        if len(todos) > 0:
            completed_count = 0
            pending_count = 0

            for todo in todos:
                if todo["completed"] == True:
                    completed_count = completed_count + 1
                else:
                    pending_count = pending_count + 1

            if completed_count > pending_count:
                status = "mostly done"
            else:
                if completed_count == pending_count:
                    status = "halfway"
                else:
                    status = "mostly pending"

            summary = {}
            summary["completed"] = completed_count
            summary["pending"] = pending_count
            summary["status"] = status

            return summary

        else:
            return {"completed": 0, "pending": 0, "status": "no todos"}

    else:
        return None
