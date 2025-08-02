import requests

base_url = "http://127.0.0.1:8000/api/"

# Step 1: Login to get token
login_data = {
    "username": "veuzuser1",
    "password": "testchat12345"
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

# Step 2: Create new employee
employee_data = {
    "name": "John Doe",
    "email": "john@example.com",
    "role": "Developer",
    "salary": "50000.00"
}

res = requests.post(base_url + "employees/", json=employee_data, headers=headers)
print("Create Employee raw response:", res.text)
print("Create Employee response:", res.status_code)

# Step 3: Get list of employees
res = requests.get(base_url + "employees/", headers=headers)
print("List Employees response:", res.status_code,res.json())