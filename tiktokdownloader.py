from selenium import webdriver
import time
from bs4 import BeautifulSoup
import requests
from urllib.request import urlopen

#Description: provide a tiktok link and it downloads all of them

#source
    #original Github (from vincent)
    #https://github.com/codewithvincent1/tiktokVideoScraper/blob/main/scrape_video.py
    #original video used
    #https://www.youtube.com/watch?v=UsT11sOD1JA&t=1014s

#run script with ➡️ python3 tiktokdownloader.py 🧪 💥

#instructions
#1. 🧪 add link to tiktok (must change)
    #driver.get("targetTiktok-link") should look like this driver.get("https://www.tiktok.com/@dumbgeniuspod")
#2.💥 change the destination of where these files will be made (must change)
    # in mp4File function change open(f"downloadedtiktoks/dumbgenius{id}.mp4", "wb")
#3. (may need to change)  downloadVideo objects like cookies, headers, params, & data
    #follow instructions in 11:20 for vincent video https://youtu.be/UsT11sOD1JA?t=680 
#4. (may need to change)  captcha may pop up, so make the time.sleep(15) longer to do manually once
#5. this class may change, so make sure to inspect the page and find the correct class 
    #videos = soup.find_all("div", {"class": "tiktok-yz6ijl-DivWrapper"})


def downloadVideo(link, id):
    cookies = {
            '__cflb': '02DiuEcwseaiqqyPC5qr2kcTPpjPMVimtTyuqMXxgdkmq',
    }

    headers = {
        'authority': 'ssstik.io',
        'accept': '*/*',
        'accept-language': 'en-US,en;q=0.6',
        'content-type': 'application/x-www-form-urlencoded; charset=UTF-8',
        # 'cookie': '__cflb=02DiuEcwseaiqqyPC5qr2kcTPpjPMVimtTyuqMXxgdkmq',
        'hx-current-url': 'https://ssstik.io/en',
        'hx-request': 'true',
        'hx-target': 'target',
        'hx-trigger': '_gcaptcha_pt',
        'origin': 'https://ssstik.io',
        'referer': 'https://ssstik.io/en',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-origin',
        'sec-gpc': '1',
        'user-agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/108.0.0.0 Safari/537.36',
    }

    params = {
        'url': 'dl',
    }

    data = {
        'id': link,
        'locale': 'en',
        'tt': 'bmp1NXhi',
    }

    response = requests.post('https://ssstik.io/abc', params=params, cookies=cookies, headers=headers, data=data)
    downloadSoup = BeautifulSoup(response.text, "html.parser")

    downloadLink = downloadSoup.a["href"]

    mp4File = urlopen(downloadLink)
    # Feel free to change the download directory💥
    with open(f"downloadedtiktoks/dumbgenius{id}.mp4", "wb") as output:
        while True:
            data = mp4File.read(4096)
            if data:
                output.write(data)
            else:
                break


driver = webdriver.Chrome()

# Change the tiktok link🧪
driver.get("https://www.tiktok.com/@dumbgeniuspod")

# IF YOU GET A TIKTOK CAPTCHA, CHANGE THE TIMEOUT HERE
# to 60 seconds, just enough time for you to complete the captcha yourself.
time.sleep(15)

scroll_pause_time = 1
screen_height = driver.execute_script("return window.screen.height;")
i = 1

while True:
    driver.execute_script("window.scrollTo(0, {screen_height}*{i});".format(screen_height=screen_height, i=i))  
    i += 1
    time.sleep(scroll_pause_time)
    scroll_height = driver.execute_script("return document.body.scrollHeight;")  
    if (screen_height) * i > scroll_height:
        break 

soup = BeautifulSoup(driver.page_source, "html.parser")
# this class may change, so make sure to inspect the page and find the correct class
videos = soup.find_all("div", {"class": "tiktok-yz6ijl-DivWrapper"})

print(len(videos))
for index, video in enumerate(videos):
    downloadVideo(video.a["href"], index)
    time.sleep(10)


#run script with ➡️ python3 tiktokdownloader.py