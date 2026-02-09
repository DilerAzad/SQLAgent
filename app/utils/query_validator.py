def validate_query(query):

    forbidden = ["drop", "delete", "update", "insert"]

    for word in forbidden:
        if word in query.lower():
            return False

    return True
