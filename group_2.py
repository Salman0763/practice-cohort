import requests

# ================================================================
#  GROUP 2 — YOUR TASKS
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


def get_posts_by_user(user_id, min_title_length):

    response = requests.get(f"{BASE_URL}/posts", params={"userId": user_id})

    if response.status_code == 200:
        posts = response.json()

        if len(posts) > 0:
            result = []

            for post in posts:
                if len(post["title"]) >= min_title_length:
                    if post["userId"] == user_id:

                        post_info = {}
                        post_info["id"] = post["id"]
                        post_info["title"] = post["title"]

                        if len(post["body"]) > 100:
                            post_info["size"] = "long"
                        else:
                            if len(post["body"]) > 50:
                                post_info["size"] = "medium"
                            else:
                                post_info["size"] = "short"

                        result.append(post_info)

            return result

        else:
            return []

    else:
        return []


def get_post_with_comments(post_id, include_comments):

    response = requests.get(f"{BASE_URL}/posts/{post_id}")

    if response.status_code == 200:
        post = response.json()

        result = {}
        result["id"] = post["id"]
        result["title"] = post["title"]

        if include_comments == True:
            comments_response = requests.get(f"{BASE_URL}/posts/{post_id}/comments")

            if comments_response.status_code == 200:
                comments = comments_response.json()

                if len(comments) > 0:
                    result["total_comments"] = len(comments)

                    if len(comments) > 3:
                        result["comment_level"] = "high"
                    else:
                        if len(comments) > 1:
                            result["comment_level"] = "medium"
                        else:
                            result["comment_level"] = "low"
                else:
                    result["total_comments"] = 0
                    result["comment_level"] = "none"
            else:
                result["total_comments"] = 0
                result["comment_level"] = "unknown"

        return result

    else:
        return None
