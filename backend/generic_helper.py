

import re


def get_str_from_food_dict(food_dict: dict):
    result = ", ".join([f"{int(value)} {key}" for key,
                       value in food_dict.items()])
    return result


def extract_session_id(session_str: str):
    match = re.search(r"/sessions/(.*?)/contexts/", session_str)
    if match:
        extracted_string = match.group(1)  # <--- CHANGED FROM 0 TO 1
        return extracted_string

    return ""


"""

def get_str_from_food_dict(food_dict: dict):
    result = ", ".join([f"{int(value)} {key}" for key, value in food_dict.items()])
    return result


def extract_session_id(session_str: str):
    match = re.search(r"/sessions/(.*?)/contexts/", session_str)
    if match:
        extracted_string = match.group(0)
        return extracted_string

    return ""

"""

"""
def tempfunction(name, amount, duedate):
    print(f"the name is {name}")
    print(f"your bill of {amount:} is due for {duedate}")


tempfunction("rishav", 13, "01/01")
"""
