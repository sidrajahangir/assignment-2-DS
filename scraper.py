from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
import csv
import re

BASE_URL = "https://www.daraz.pk/catalog/?q=mobile&page="

options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

data = []

def clean_price(text):
    match = re.search(r"Rs\.?\s?([\d,]+)", text)
    if match:
        return match.group(1).replace(",", "")
    return "N/A"


def scrape_page(page_num):
    print(f"Scraping page {page_num}")

    driver.get(BASE_URL + str(page_num))
    time.sleep(6)

    products = driver.find_elements(By.CSS_SELECTOR, "div[data-qa-locator='product-item']")

    for p in products:
        try:
            text = p.text.split("\n")

            name = text[0] if text else "N/A"

            price = clean_price(p.text)

            try:
                link = p.find_element(By.TAG_NAME, "a").get_attribute("href")
            except:
                link = "N/A"

            data.append([name, price, link])

        except:
            continue

# final improvement: pagination + data cleaning added
def remove_duplicates():
    seen = set()
    clean = []

    for row in data:
        name_key = row[0].strip().lower()

        if name_key not in seen:
            seen.add(name_key)
            clean.append(row)

    return clean

def save_csv(final_data):
    with open("data.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Product Name", "Price", "Link"])
        writer.writerows(final_data)
    print("Total unique products saved:", len(final_data))
    # scraping logic added for Daraz products
def main():
    print("Starting Daraz scraper...")

    for i in range(1, 7):
        scrape_page(i)
    driver.quit()
    final_data = remove_duplicates()
    save_csv(final_data)
if __name__ == "__main__":
    main()