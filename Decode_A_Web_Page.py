import requests
from bs4 import BeautifulSoup


def decode_web_page(url):
    try:
        # Step 1: Send request to the website
        response = requests.get(url)

        # Step 2: Check if the request was successful (status code 200)
        if response.status_code != 200:
            print("Failed to retrieve the webpage.")
            return

        # Step 3: Get the HTML content as text
        html_content = response.text

        # Step 4: Parse HTML using BeautifulSoup
        soup = BeautifulSoup(html_content, "html.parser")

        # Step 5: Print page title (if exists)
        if soup.title:
            print("Page Title:", soup.title.string)
        else:
            print("No title found.")

        # Step 6: Find and print all paragraphs
        paragraphs = soup.find_all("p")

        print("\nParagraphs:")
        if paragraphs:
            for p in paragraphs:
                print(p.get_text().strip())
        else:
            print("No paragraphs found.")

    except requests.exceptions.RequestException:
        print("Error: Unable to connect to the website.")
    except Exception as e:
        print("Unexpected error:", e)


# Ask user to enter a URL
url = input("Enter a website URL: ")
decode_web_page(url)