import requests

base_url = "http://127.0.0.1:8000/api/"

register_data = {
    "username": "veuzuser1",
    "email": "veuzuser1@example.com",
    "password": "veuzpass123"
}

res = requests.post(base_url + "register/", json=register_data)
print("Register status:", res.status_code)
print("Response:", res.json() )