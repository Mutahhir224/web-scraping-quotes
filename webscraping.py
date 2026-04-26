import requests
from bs4 import BeautifulSoup
import pandas as pd


base_url = "http://quotes.toscrape.com/page/{}/"

quotes = []
authors = []
tags_list = []

for page in range(1, 6):  # first 5 pages
    url = base_url.format(page)
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    for item in soup.find_all("div", class_="quote"):
        quote = item.find("span", class_="text").text
        author = item.find("small", class_="author").text
        tags = [tag.text for tag in item.find_all("a", class_="tag")]

        quotes.append(quote)
        authors.append(author)
        tags_list.append(", ".join(tags))

df = pd.DataFrame({
    "Quote": quotes,
    "Author": authors,
    "Tags": tags_list
})

df.to_csv("quotes_dataset.csv", index=False)

print("Dataset ready ✅")
print("\nTop Authors:\n")
print(df["Author"].value_counts().head(10))
from collections import Counter

all_tags = ",".join(df["Tags"]).split(", ")

tag_counts = Counter(all_tags)

print("\nTop Tags:\n")
print(tag_counts.most_common(10))

import matplotlib.pyplot as plt
df["Author"].value_counts().head(10).plot(kind="bar")

plt.title("Top 10 Authors")
plt.xlabel("Authors")
plt.ylabel("Number of Quotes")

plt.xticks(rotation=45)
plt.tight_layout()

plt.show()