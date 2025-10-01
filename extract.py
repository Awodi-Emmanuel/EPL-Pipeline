import requests

def extract_data():
    """
    Extract data from a public API (JSONPlaceholder).
    
    Returns:
        list: A list of dictionaries containing post data.
    """
    url = "https://jsonplaceholder.typicode.com/posts"
    response = requests.get(url)
    
    if response.status_code == 200:
        return response.json()
    else:
        raise Exception(f"Failed to fetch data. Status code: {response.status_code}")
