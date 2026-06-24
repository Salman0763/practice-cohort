import requests

# ================================================================
#  GROUP 4 — YOUR TASKS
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


def get_comments_for_post(post_id, min_length):

    response = requests.get(f"{BASE_URL}/comments", params={"postId": post_id})

    if response.status_code == 200:
        comments = response.json()

        if len(comments) > 0:
            result = []

            for comment in comments:
                if comment["body"] != "":
                    if len(comment["body"]) >= min_length:
                        if "@" in comment["email"]:
                            item = {}
                            item["id"] = comment["id"]
                            item["name"] = comment["name"]
                            item["email"] = comment["email"]

                            if len(comment["body"]) > 100:
                                item["size"] = "long"
                            else:
                                if len(comment["body"]) > 50:
                                    item["size"] = "medium"
                                else:
                                    item["size"] = "short"

                            result.append(item)

            return result

        else:
            return []

    else:
        if response.status_code == 404:
            return []
        else:
            return []


def check_posts(max_posts):

    response = requests.get(f"{BASE_URL}/posts")

    if response.status_code == 200:
        posts = response.json()
        results = []
        count = 0

        for post in posts:
            if count >= max_posts:
                break

            try:
                if post["title"] != "":
                    if len(post["title"]) > 0:

                        comments_response = requests.get(
                            f"{BASE_URL}/comments",
                            params={"postId": post["id"]}
                        )

                        if comments_response.status_code == 200:
                            comments = comments_response.json()

                            item = {}
                            item["post_id"] = post["id"]
                            item["title"] = post["title"]

                            if len(comments) > 0:
                                item["has_comments"] = True
                                item["total"] = len(comments)
                            else:
                                item["has_comments"] = False
                                item["total"] = 0

                            results.append(item)
                            count = count + 1

            except Exception as e:
                print(f"Something went wrong for post {post['id']}: {e}")

        return results

    else:
        return []
