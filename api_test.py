import requests

base_url = "http://127.0.0.1:8000/api/"

login_data = {
    "username": "veuzuser1",
    "password": "veuzpass123"
}

res = requests.post(base_url + "login/", json=login_data)
print("Login response:", res.json())

token = res.json().get("access")
if not token:
    print("❌ Login failed. No token received.")
    exit()

headers = {
    "Authorization": f"Bearer {token}"
}

res = requests.get(base_url + "profile/", headers=headers)
print("Profile response:",  res.json())