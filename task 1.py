import requests

# 1. Fetch GitHub repos of a user
def fetch_github_repos(username):
    url = f"https://api.github.com/users/{username}/repos"
    response = requests.get(url)
    if response.status_code == 200:
        repos = response.json()
        print(f"\nRepositories of {username}:")
        for repo in repos:
            print("-", repo["name"])
    else:
        print("Error fetching repos:", response.status_code)

# 2. Fetch jokes using Joke API
def fetch_joke():
    url = "https://official-joke-api.appspot.com/random_joke"
    response = requests.get(url)
    if response.status_code == 200:
        joke = response.json()
        print("\nHere’s a joke for you:")
        print(joke["setup"])
        print(joke["punchline"])
    else:
        print("Error fetching joke:", response.status_code)

if _name_ == "_main_":
    # Replace with your GitHub username
    fetch_github_repos("octocat")  # Example user
    fetch_joke()