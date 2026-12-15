import requests
from pathlib import Path
import json

def fetch_data(url, page = 1, limit = 20):
    data = []

    while True:
        try:
            response = requests.get(
                    url,
                    params={"_page": page, "_limit": limit},
                    timeout=10
                )
            response.raise_for_status()
        except requests.exceptions.Timeout as e:
            print(f"Przekroczono czas oczekiwania: {e}")
            raise
        except requests.exceptions.HTTPError as e:
            print(f"Błąd HTTP {e}")
            raise
        except requests.exceptions.RequestException as e:
            print(f"Wystąpił błąd podczas komunikacji z API: {e}" )
            raise
        
        response_json = response.json()

        if not response_json:
            break

        data.extend(response_json)
        page += 1

    return data


posts = fetch_data("https://jsonplaceholder.typicode.com/posts")

unique_user_ids = {
    post["userId"]
    for post in posts
}

print(len(posts))
print(type(posts))
print(posts[1])
print(posts[-1])
print(unique_user_ids)


print("------------Zadanie 2 -----------------")

def validate_post(post):
    required_fields = ["userId", "id", "title", "body"]
    has_required_fields = all(
        field in post
        for field in required_fields
    )

    if not has_required_fields:
        return False
    
    return(
        isinstance(post["userId"], int)
        and not isinstance(post["userId"], bool)
        and post["userId"] > 0
        and isinstance(post["id"], int)
        and not isinstance(post["id"], bool)
        and post["id"] > 0
        and isinstance(post["title"], str)
        and bool(post["title"].strip())
        and isinstance(post["body"], str)
        and bool(post["body"].strip())
    )


def validate_posts(posts):
    is_valid = all(
        validate_post(post)
        for post in posts
    )
    return is_valid


test_posts = [
    {
        "userId": 1,
        "id": 1,
        "title": "First post",
        "body": "Post content"
    },
    {
        "userId": 0,
        "id": 2,
        "title": "Second post",
        "body": "Post content"
    },
    {
        "userId": 2,
        "id": 3,
        "title": "",
        "body": "Post content"
    },
    {
        "userId": True,
        "id": 4,
        "title": "Fourth post",
        "body": "Post content"
    },
    {
        "userId": 3,
        "id": 5,
        "title": "   ",
        "body": "Post content"
    }
]

is_valid_posts = [
    validate_post(post)
    for post in test_posts
]

is_valid_all_posts = validate_posts(test_posts)


print(is_valid_posts)
print(f"Wartość bool wszystkich postów: {is_valid_all_posts}")


print("------------Zadanie 3 -----------------")

def partition_posts(posts):
    valid_posts = []
    invalid_posts = []

    for post in posts:
        if validate_post(post):
            valid_posts.append(post)
        else:
            invalid_posts.append(post)

    return valid_posts, invalid_posts

valid_posts, invalid_posts = partition_posts(test_posts)

invalid_posts_ids = [
    post["id"]
    for post in invalid_posts
]

print(f"Liczba poprawnych rekordów: {len(valid_posts)}")
print(f"Liczba niepoprawnych rekordów: {len(invalid_posts)}")
print(f"Id niepoprawnych rekordów: {invalid_posts_ids}")


print("-------------------------Zadanie 4 ---------------------------------")

# Path("data").mkdir(exist_ok=True)

# with open("data/valid_posts.json", "w", encoding="utf-8") as file:
#     json.dump(valid_posts, file, ensure_ascii=False, indent=4)

# with open("data/invalid_posts.json", "w", encoding="utf-8") as file:
#     json.dump(invalid_posts, file, ensure_ascii=False, indent=4)

# with open("data/valid_posts.json", "r", encoding="utf-8") as file:
#     read_valid_posts = json.load(file)

# with open("data/invalid_posts.json", "r", encoding="utf-8") as file:
#     read_invalid_posts = json.load(file)

# print(f"Poprawne rekordy po odczycie: {len(read_valid_posts)}")
# print(f"Niepoprawne rekordy po odczycie: {len(read_invalid_posts)}")

print("--------------Zdanie 5--------------------------")

def validate_post_with_errors(post):
    required_fields = ["userId", "id", "title", "body"]
    errors = []

    missing_fields = [
        field
        for field in required_fields
        if field not in post
    ]

    if missing_fields:
        for field in missing_fields:
            errors.append("Brakuje pola: " + field)
        return errors

    if not isinstance(post["userId"], int) or isinstance(post["userId"], bool):
        errors.append("userId musi byc liczbą całkowitą")
    elif post["userId"] <= 0 :
        errors.append("userId musi być większe od 0")

    if not isinstance(post["id"], int) or isinstance(post["id"], bool):
        errors.append("id musi byc liczbą całkowitą")
    elif post["id"] <= 0 :
        errors.append("id musi być większe od 0")

    if not isinstance(post["title"], str):
        errors.append("title musi być tekstem")
    elif not bool(post["title"].strip()):
        errors.append("title nie może być pusty")

    if not isinstance(post["body"], str):
        errors.append("body musi być tekstem")
    elif not bool(post["body"].strip()):
        errors.append("body nie moży być pusty")

    return errors


def partition_posts_v2(posts):
    valid_posts = []
    rejected_posts = []

    for post in posts:
        error = validate_post_with_errors(post)
        if error:
            post_and_error = {
                "post": post,
                "errors": error
            }
            rejected_posts.append(post_and_error)
        else:
            valid_posts.append(post)

    return valid_posts, rejected_posts



def save_to_json(data, file_path):
    Path(file_path).parent.mkdir(parents=True, exist_ok=True)

    try:
        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)

        print(f"Plik {file_path} został zapisany prawidłowo")
        return True

    except OSError as e:
        print(f"Wystąpił nieoczekiwany błąd pliku: {e}")
        return False

def generate_quality_report(valid_posts, rejected_posts):

    valid_count = len(valid_posts)
    rejected_count = len(rejected_posts)
    total_count = valid_count + rejected_count

    report = {
        "total_records": total_count,
        "valid_records": valid_count,
        "rejected_records": rejected_count,
        "valid_percentage": round((valid_count / total_count * 100), 2) if total_count > 0 else 0,
        "rejected_percentage": round((rejected_count / total_count * 100), 2) if total_count > 0 else 0
        }
    
    return report





def main():
    posts = fetch_data("https://jsonplaceholder.typicode.com/posts")


    valid_posts, rejected_posts = partition_posts_v2(posts)
    report = generate_quality_report(valid_posts, rejected_posts)

    Path("data").mkdir(parents=True, exist_ok=True)

    save_to_json(valid_posts, "data/valid_posts.json")
    save_to_json(rejected_posts, "data/rejected_posts.json")
    save_to_json(report, "data/data_quality_report.json")

    print("\n========== DATA QUALITY REPORT ==========")

    for key, value in report.items():
        print(f"{key}: {value}")

    print("=========================================")

if __name__ == "__main__":
    main()

print("")

print("-----------------------------------------------------------")


