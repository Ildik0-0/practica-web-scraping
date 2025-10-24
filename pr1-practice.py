DBENGINES = 'https://db-engines.com/en/ranking'
QUOTES = 'http://quotes.toscrape.com/search.aspx'


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, WebDriverException
from bs4 import BeautifulSoup
import requests
 
r = requests.get('https://db-engines.com/en/ranking', auth=('user', 'pass'))
r.status_code

def bd_incrementos(umbral):
	""""""

def citas_celebres(autor):
    """"""
    driver = webdriver.Chrome()
    driver.get("https://quotes.toscrape.com/search.aspx")
    search_box = driver.find_element("name", "author")
    search_box.send_keys(autor)
    search_box.send_keys(Keys.RETURN)
    try:
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CLASS_NAME, "quote"))
        )
        soup = BeautifulSoup(driver.page_source, 'html5lib')
        citas_divs = soup.find_all("div", class_="quote")
        citas = [cita.find("span", class_="text").get_text() for cita in citas_divs]
        return citas
    finally:
        driver.quit()



def tags_por_autor():
    """"""

citas_celebres()
 