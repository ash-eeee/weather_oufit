import requests
import os
from dotenv import load_dotenv  # 這是用來讀取 .env 檔的工具

# 載入設定
load_dotenv()
API_KEY = os.getenv("OPENWEATHER_API_KEY")
CITY = "Taipei"

# 2. 組合 API 的網址 (units=metric 代表我們要攝氏溫度)
url = f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"

# 3. 發送請求並拿回資料
response = requests.get(url)
data = response.json()

# 4. 檢查是否成功抓到資料 (200 代表 OK)
if response.status_code == 200:
    # 從這大堆資料 (JSON) 中抓出我們要的資訊
    temp = data['main']['temp']
    weather_desc = data['weather'][0]['description']
    
    print(f"--- {CITY} 天氣回報 ---")
    print(f"目前的溫度是: {temp}°C")
    print(f"天氣狀況: {weather_desc}")
    
    # 5. 加上你的第一版「穿搭判斷邏輯」
    if temp < 15:
        print("Outfit Advice: Super cold! Please wear a coat.")
    elif temp < 22:
        print("Outfit Advice: A bit cool, preferably long sleeves with jacket.")
    else:
        print("Outfit Advice: Nice weather, T-shirts are just fine.")

else:
    print(f"喔不！抓不到資料。錯誤代碼：{response.status_code}")
    print("可能原因：API Key 還沒生效（通常要等15分鐘）或是你打錯字了。")