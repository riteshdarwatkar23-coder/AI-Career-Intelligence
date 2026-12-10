import requests

def collect_jobs():
    response = requests.get("https://jsonplaceholder.typicode.com/posts")
    response.raise_for_status()
    data = response.json()

    return data
