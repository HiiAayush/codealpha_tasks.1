import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://quotes.toscrape.com/"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

quotes = []
for quote in soup.find_all("div", class_="quote"):
    text = quote.find("span", class_="text").text
    author = quote.find("small", class_="author").text
    tags = ", ".join(tag.text for tag in quote.find_all("a", class_="tag"))
    quotes.append([text, author, tags])

df = pd.DataFrame(quotes, columns=["Quote", "Author", "Tags"])
df.to_csv("quotes_data.csv", index=False)
print("Quotes data saved successfully!")
