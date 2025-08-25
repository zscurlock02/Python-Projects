import requests

URL = 'https://www.amazon.com/Samsung-Computing-Workstations-VAP4T0B-AM/dp/B0DX2GJ1YR/'

headers = {"User-Agent": 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/90.0.4430.93 Safari/537.36'}

page = requests.get(URL, headers=headers)
print(page.content)