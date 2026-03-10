import requests

url = "http://127.0.0.1:8000/inference"

data = {
    "sepal_lenght": 5.1,
    "sepal_width": 3.1,
    "petal_lenght": 1.4 ,
    "petal_width": 0.2 
}

response = requests.post(url, json=data)

if response.status_code == 200:
    print(response.json())
else:
    print(f"Errore: {response.json()}")