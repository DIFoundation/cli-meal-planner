import requests
import json
import os

API_BASE = "https://www.themealdb.com/api/json/v1/1/"

def search_meals_by_name(name):
    url = f"{API_BASE}search.php?s={name}"
    response = requests.get(url).json()
    return response.get("meals")

def search_meals_by_ingredient(ingredient):
    url = f"{API_BASE}filter.php?i={ingredient}"
    response = requests.get(url).json()
    return response.get("meals")

def get_meal_details(meal_id):
    url = f"{API_BASE}lookup.php?i={meal_id}"
    response = requests.get(url).json()
    return response["meals"][0]

def save_json(filename, data):
    with open(filename, "w") as f:
        json.dump(data, f, indent=4)

def load_json(filename):
    if not os.path.exists(filename):
        return {}

    try:
        with open(filename, "r") as f:
            content = f.read().strip()
            if not content:  # File is empty
                return {}
            return json.loads(content)
    except json.JSONDecodeError:
        return {}