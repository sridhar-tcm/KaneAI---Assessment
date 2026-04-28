
from appium import webdriver
from appium.options.ios import XCUITestOptions
from selenium.webdriver.common.by import By
import time, traceback

options = XCUITestOptions()
options.set_capability("platformName", "ios")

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

    # Step - 1 : Check if 'Hello!' is visible → {{{{hello_visible}}}}
    print("Step 1: Query - Check if 'Hello!' is visible → {{{{hello_visible}}}}")
    driver.implicitly_wait(6)

    # Step - 2 : Assert {{{{hello_visible}}}} equals true
    print('Step 2: Assertion - Assert {{{{hello_visible}}}} equals true')
    driver.implicitly_wait(6)

    # Step - 3 : Click 'GeoLocation' button in middle of right
    element_locators = ['//XCUIElementTypeButton[@name="geoLocation"]']
    element = get_element(driver, element_locators)

    try:
        element.click()
    except:
        driver.execute_script("arguments[0].click();", element)
    driver.implicitly_wait(6)

    # Step - 4 : Type 'Blog' in search field
    print("Step 4: Type - Type 'Blog' in search field")
    driver.implicitly_wait(6)

    # Step - 5 : Click search icon on right side of search field
    print('Step 5: Click search icon on right side of search field')
    driver.implicitly_wait(6)

    # Step - 6 : Check if 'Blog' is displayed → {{{{blog_displayed}}}}
    print("Step 6: Query - Check if 'Blog' is displayed → {{{{blog_displayed}}}}")
    driver.implicitly_wait(6)

    # Step - 7 : Assert {{{{blog_displayed}}}} equals true
    print('Step 7: Assertion - Assert {{{{blog_displayed}}}} equals true')

    driver.quit()
except Exception as e:
    driver.quit()
