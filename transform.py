import copy

def transform_data(data, user_id=1):
    """
    Transform the extracted data by:
    - Making a deep copy (to preserve original data).
    - Filtering posts by userId.
    - Cleaning title and body text.
    
    Args:
        data (list): Original extracted data.
        user_id (int): The userId to filter by.
    
    Returns:
        list: Transformed list of dictionaries.
    """
    transformed_data = copy.deepcopy(data)  # Deep copy for safety

    filtered = [
        {
            "userId": post["userId"],
            "id": post["id"],
            "title": post["title"].strip().title(),
            "body": post["body"].replace("\n", " ").strip()
        }
        for post in transformed_data if post["userId"] == user_id
    ]

    return filtered
