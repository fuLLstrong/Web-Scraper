import requests
from bs4 import BeautifulSoup

def scrape_quotes():
    url = "http://quotes.toscrape.com/"
    print(f"Connecting to {url}...")
    
    try:
        response = requests.get(url)
        # Check if the request was successful (Status 200)
        if response.status_code != 200:
            print("Failed to retrieve the webpage.")
            return

        # Parse the HTML content
        soup = BeautifulSoup(response.text, "html.parser")
        
        # Find all quote elements (specific to this website's structure)
        quotes = soup.find_all("div", class_="quote")

        print(f"\nFound {len(quotes)} quotes:\n" + "-"*30)

        for i, item in enumerate(quotes, 1):
            text = item.find("span", class_="text").get_text()
            author = item.find("small", class_="author").get_text()
            print(f"{i}. {text}\n   — {author}\n")

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    scrape_quotes()
