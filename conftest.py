from selenium import webdriver
from selenium.webdriver.common.desired_capabilities import DesiredCapabilities
import pytest

@pytest.yield_fixture()
def setUp():
    print("\nRunning method level setUp")
    yield
    print("\nRunning method level tearDown")


@pytest.yield_fixture(scope="class")
def oneTimeSetUp(request, browser, baseURL):
    print("\nRunning one time setUp")
    print("\nRunning tests on Grid")

    if baseURL == 'live':
        _baseURL = "https://community.pekama.com/"
        print("\nRunning tests on production")
    else:
        _baseURL = "https://communitystaging.pekama.com/"
        print("\nRunning tests on staging")

    if browser == 'firefox':
        caps = DesiredCapabilities().FIREFOX
        caps["marionette"] = True
        driver = webdriver.Firefox(desired_capabilities=caps)
        driver.maximize_window()
    else:
        driver = webdriver.Chrome()
        driver.maximize_window()

    # driver = webdriver.Remote('http://selenium-hub:4444/wd/hub', desired_capabilities=caps)

    driver.get(_baseURL)

    if request.cls is not None:
        request.cls.driver = driver

    yield driver
    driver.quit()
    print("\nRunning one tearDown")


def pytest_addoption(parser):
    parser.addoption("--browser")
    parser.addoption("--baseURL")


@pytest.fixture(scope="session")
def browser(request):
    return request.config.getoption("--browser")


@pytest.fixture(scope="session")
def baseURL(request):
    return request.config.getoption("--baseURL")
