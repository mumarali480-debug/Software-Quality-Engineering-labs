"""Lab 03 - Example 1: Text Input, Clear, and Submit.

Source: SQE_Lab_03_Interacting_with_Form_Elements.pdf, page 3.
Status: Code extracted from the PDF; only this provenance docstring was added.

Open Google, find the search field, type a query, clear it, type a second
query, press Enter, and print the results page title.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()
driver.get("https://www.google.com")

search = driver.find_element(By.NAME, "q")
search.send_keys("Selenium WebDriver tutorial")
time.sleep(1)
search.clear()
search.send_keys("Software Quality Engineering")
search.send_keys(Keys.RETURN)
time.sleep(2)

print("Results page title:", driver.title)
driver.quit()
