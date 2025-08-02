import requests

url = "http://127.0.0.1:8000/api/profile/"

headers = {
    "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzU0MDYzNTAxLCJpYXQiOjE3NTQwNjMyMDEsImp0aSI6IjdlOTFlMmYxNDY0NDQzMDE5NWZlMDNhZjhiNzUxZjc5IiwidXNlcl9pZCI6MSwidXNlcm5hbWUiOiJ0ZXN0dXNlciJ9.qH39DFdwnj045M9ZWdTWYS6awViRxwXK8I8mNsPCohQ"}

response = requests.get(url, headers=headers)
print("Status Code:", response.status_code)
print("Response:", response.json())