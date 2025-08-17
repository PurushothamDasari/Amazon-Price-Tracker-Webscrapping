from bs4 import BeautifulSoup
import requests,smtplib,os
from dotenv import load_dotenv

load_dotenv()

# you can use your amazon product url here.
url="https://amzn.in/d/eB7ZgUl"

email = os.environ.get("EMAIL")
password = os.environ.get("EMAILPASSWORD")
send_to_email = os.environ.get("SEND_TO_EMAIL")

# get your header from here https://httpbin.org/headers
header = {
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
        "Accept-Encoding": "gzip, deflate, br, zstd",
        "Accept-Language": "en-US,en;q=0.9",
        "Priority": "u=0, i",
        "Sec-Ch-Ua": "\"Not)A;Brand\";v=\"8\", \"Chromium\";v=\"138\", \"Google Chrome\";v=\"138\"",
        "Sec-Ch-Ua-Mobile": "?0",
        "Sec-Ch-Ua-Platform": "\"Windows\"",
        "Sec-Fetch-Dest": "document",
        "Sec-Fetch-Mode": "navigate",
        "Sec-Fetch-Site": "none",
        "Sec-Fetch-User": "?1",
        "Upgrade-Insecure-Requests": "1",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36",
}

response = requests.get(url,headers=header)
response.raise_for_status()
print(response.status_code)
soup = BeautifulSoup(response.content, "html.parser")
price_details=soup.find(name="span", class_="a-offscreen")
price_without_currency = (price_details.get_text()).strip("₹")
price_as_float=float(price_without_currency)

# provide your budget here.
my_budget=100

if price_as_float < my_budget:
    y=soup.find(name="span", id="productTitle").get_text()
    product_name=""
    for word in y.split():
        product_name+=f"{word} "
    message=f"The {product_name} is now available for rupee {price_as_float}.\nBuy your product here: {url}"
    print(message)
    # I am using gmail as my email provider, if you are using a different provider then use the smtp email address for it.
    with smtplib.SMTP("smtp.gmail.com", port=587) as connection:
        connection.starttls()
        connection.login(email, password)
        connection.sendmail(
            from_addr=email,
            to_addrs=send_to_email,
            msg=f"Subject:Amazon Price Drop!\n\n{message.encode('utf-8')}"
        )