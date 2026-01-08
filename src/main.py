import requests
from bs4 import BeautifulSoup
from config import setting


res = requests.get(setting.url, headers=setting.headers)
soup = BeautifulSoup(res.text, "html.parser")

location = soup.find('h2', class_='title').text.strip()
loc = location.split()
current_time = soup.find('div', class_='title-container').text.strip()
cur = " ".join(current_time.split())
cur_f = cur.split()

temperature = soup.find("div", class_="temp")
condition = soup.find("div", class_="phrase").text.strip()
cond = " ".join(condition.split())

with open("result/result.txt", "w", encoding="utf-8") as f:
    if temperature and condition:
        f.write("\n!! CURRENT WEATHER !!\n\n")
        f.write(f"Location : {loc[0]}\n")
        f.write(f"Time : {cur_f[2]}\n")
        f.write(f"Temperature : {temperature.text.strip()}\n")
        f.write(f"Condition : {cond}\n\n")
    else:
        f.write("Weather data not found")
