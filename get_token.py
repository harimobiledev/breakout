import requests

url = "https://api.upstox.com/v2/login/authorization/token"

data = {
    "code": "i_PBEN",
    "client_id": "455bfc20-d34c-4861-8d29-d660873122a4",
    "client_secret": "heyzayf3sw",
    "redirect_uri": "http://127.0.0.1",
    "grant_type": "authorization_code"
}

headers = {
    "accept": "application/json",
    "Content-Type": "application/x-www-form-urlencoded"
}

print(requests.post(url, data=data, headers=headers).text)