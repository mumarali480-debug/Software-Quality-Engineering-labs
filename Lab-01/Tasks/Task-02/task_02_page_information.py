"""Lab 01 - Example 2: Maximize Window & Read Page Info.

Source: SQE_Lab_01.pdf, pages 5-6.
Status: extracted supplied code; PDF page breaks and indentation normalized.
This original example prints to the terminal; it does not create output files.
"""

from selenium import webdriver

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://www.python.org")

print("Current URL:", driver.current_url)
print("Page Title:", driver.title)

driver.quit()
