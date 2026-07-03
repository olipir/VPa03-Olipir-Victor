import requests
url = input("URL: ")
try: print(requests.get(url).status_code)
except: print("Ошибка")