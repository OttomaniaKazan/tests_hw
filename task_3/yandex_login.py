from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException

def yandex_auth_by_phone(phone: str, timeout: int) -> str:

    if not phone.isdigit():
        return 'In phone must be only digit symbols'
    
    with webdriver.Chrome() as driver:
        driver.get('https://passport.yandex.ru/auth/')

        phone_input = WebDriverWait(driver, timeout).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, '[data-testid="text-field-input"]'))
        )
        phone_input.clear()
        phone_input.send_keys(phone) 

        enter_button = WebDriverWait(driver, timeout).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, '[data-testid="split-add-user-next-phone"]'))
        )
        enter_button.click()

        try:
            WebDriverWait(driver, timeout).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, 
                                               '[data-testid="code-input"], .AccountsInfoHasNoAccounts-phone, [data-testid="error-message"]'))
            )
        except TimeoutException:
            pass

        if driver.find_elements(By.CSS_SELECTOR, '[data-testid="code-input"]'):
            return 'Success'
        if driver.find_elements(By.CSS_SELECTOR, '.AccountsInfoHasNoAccounts-phone'):
            return 'No Account Exist'
        if driver.find_elements(By.CSS_SELECTOR, '[data-testid="error-message"]'):
            return 'Error phone number'

    return 'Unknown error'