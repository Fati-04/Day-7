 #804 — Secret API Key in Code
import os
import requests
from dotenv import load_dotenv

load_dotenv()  # تحميل المتغيرات من ملف .env

API_KEY = os.getenv("API_KEY")  # نحصل على المفتاح من الوسط

def get_data(city):
    return requests.get(f"https://api.example.com/{city}?key={API_KEY}").json()
