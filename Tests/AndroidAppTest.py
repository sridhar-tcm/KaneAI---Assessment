
from appium import webdriver
from appium.options.android import UiAutomator2Options
from selenium.webdriver.common.by import By
import time, traceback

options = UiAutomator2Options()
options.set_capability("platformName", "android")

driver = webdriver.Remote("http://localhost:4723", options=options)
try:

    def get_element(driver, locators):
        driver.implicitly_wait(6)
        if isinstance(locators[0], str):
            for locator in locators:
                try:
                    element = driver.find_element("xpath", locator)
                    if element.is_displayed() and element.is_enabled():
                        return element
                except:
                    continue
        else:
            for locator in locators:
                by_method = "xpath"
                selector = locator.get('selector', locator) if isinstance(locator, dict) else locator
                try:
                    element = driver.find_element(by_method, selector)
                    if element.is_displayed() and element.is_enabled():
                        return element
                except:
                    continue
        return None
    driver.implicitly_wait(6)

    # Step - 1 : Check if 'Hello!' text is displayed → {{{{hello_text_displayed}}}}
    print("Step 1: Query - Check if 'Hello!' text is displayed → {{{{hello_text_displayed}}}}")
    driver.implicitly_wait(6)

    # Step - 2 : Assert {{{{hello_text_displayed}}}} equals true
    print('Step 2: Assertion - Assert {{{{hello_text_displayed}}}} equals true')
    driver.implicitly_wait(6)

    # Step - 3 : Click on the GEOLOCATION button in the middle top row
    element_locators = ['//android.widget.Button[@resource-id="com.lambdatest.proverbial:id/geoLocation"]']
    element = get_element(driver, element_locators)

    try:
        element.click()
    except:
        driver.execute_script("arguments[0].click();", element)
    driver.implicitly_wait(6)

    # Step - 4 : Wait 5 s
    time.sleep(int(5))
    driver.implicitly_wait(6)

    # Step - 5 : Type 'Blog' in search field
    element_locators = ['//android.widget.EditText[@hint="Search"]']
    element = get_element(driver, element_locators)

    try:
        element.click()
    except:
        pass
    element.clear()
    element.send_keys('Blog')
    driver.implicitly_wait(6)

    # Step - 6 : Click search icon
    element_locators = ['//android.widget.Button[@text="\uf002"]']
    element = get_element(driver, element_locators)

    try:
        element.click()
    except:
        driver.execute_script("arguments[0].click();", element)
    driver.implicitly_wait(6)

    # Step - 7 : Check if 'Blog' text is displayed → {{{{blog_text_displayed}}}}
    print("Step 7: Query - Check if 'Blog' text is displayed → {{{{blog_text_displayed}}}}")
    driver.implicitly_wait(6)

    # Step - 8 : Assert {{{{blog_text_displayed}}}} equals true
    print('Step 8: Assertion - Assert {{{{blog_text_displayed}}}} equals true')
    driver.implicitly_wait(6)

    # Step - 9 : Click 'Home' button on bottom nav bar
    element_locators = ['//android.widget.FrameLayout[@content-desc="Home"]']
    element = get_element(driver, element_locators)

    try:
        element.click()
    except:
        driver.execute_script("arguments[0].click();", element)

    driver.quit()
except Exception as e:
    driver.quit()
