# Project Name: Daraz Web Scraper

### 1. Project Overview
* **Target Website:** https://www.daraz.pk
* **Data Fields Extracted:** Product Name, Price, Product Link
* **Tools Used:** Python, Selenium, webdriver-manager

### 2. Setup Instructions
1. Clone this repo: `git clone <your-repository-link>`
2. Install dependencies: `pip install -r requirements.txt`
3. Run script: `python scraper.py`

### 3. Challenges & Solutions
* One major challenge was that the target website loads product data dynamically using JavaScript, which made it impossible to scrape using traditional requests and BeautifulSoup. This was solved by using Selenium WebDriver to automate a real browser session so that all dynamic content could load properly before extraction.

“Project fully tested and cleaned for submission”