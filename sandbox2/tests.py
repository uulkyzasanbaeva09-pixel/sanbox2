import requests
from sqlalchemy import select
from model import User
from database import engine
import  datetime
import time


# response = requests.post('http://127.0.0.1:8000/register', json={
#   "email": "ivan@mail.com",
#   "name": "Иван",
#   "password": "123456"
# })

# print(response.text)

# response = requests.post('http://127.0.0.1:8000/login', json={
#   "username": "Иван",
#   "password": "123456"
# })

# print(response.text)
