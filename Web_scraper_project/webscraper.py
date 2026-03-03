import requests
from bs4 import BeautifulSoup

url = "https://news.ycombinator.com/"

def scrape_web():
    print(f"Fetching data from {url}...")

    response = requests.get(url)

    soup = BeautifulSoup(response.text, 'html.parser')

    articles = soup.find_all('span', class_ = 'titleline')

    print("\n--- Top Stories Found---\n")

    for i, article in enumerate(articles[:10], 1):
        link_tag = article.find('a')
        title = link_tag.text
        link = link_tag['href']

        print(f"{i}. {title}")
        print(f" Link: {link}\n")


if __name__ == "__main__":
    scrape_web()