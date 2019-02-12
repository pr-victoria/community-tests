from selenium import webdriver
from selenium.webdriver.common.desired_capabilities import DesiredCapabilities
import selenium.webdriver.support.ui as ui
from selenium.webdriver import ChromeOptions
import pytest

@pytest.yield_fixture()
def setUp():
    print("\nRunning method level setUp")
    yield
    print("\nRunning method level tearDown")


@pytest.yield_fixture(scope="class")
def oneTimeSetUp(request, osType, browser, baseURL):
    print("\nRunning one time setUp")

    if baseURL == 'live':
        _baseURL = "https://community.pekama.com/"
        print("\nRunning tests on production")
    else:
        _baseURL = "https://communitystaging.pekama.com/"
        print("\nRunning tests on staging")

    if osType == 'win':
        chromedriver_path = './/chromedriver.exe'
        geckodriver_path = './/geckodriver.exe'

    else:
        chromedriver_path = './/chromedriver'
        geckodriver_path = './/geckodriver'

    if browser == 'chrome':
        options = ChromeOptions()
        # options.set_capability("unexpectedAlertBehaviour", "accept")
        driver = webdriver.Chrome(executable_path=chromedriver_path)
        driver.maximize_window()
        driver.get(_baseURL)
        print("\nRunning tests on chrome")
    else:
        caps = DesiredCapabilities().FIREFOX
        caps["marionette"] = True
        driver = webdriver.Firefox(capabilities=caps, executable_path=geckodriver_path)
        driver.maximize_window()
        driver.implicitly_wait(3)
        driver.get(_baseURL)
        print("\nRunning tests on FF")

    if request.cls is not None:
        request.cls.driver = driver

    yield driver
    driver.quit()
    print("\nRunning one tearDown")


def pytest_addoption(parser):
    parser.addoption("--browser")
    parser.addoption("--osType", help="Type of operating system")
    parser.addoption("--baseURL")


@pytest.fixture(scope="session")
def browser(request):
    return request.config.getoption("--browser")


@pytest.fixture(scope="session")
def osType(request):
    return request.config.getoption("--osType")


@pytest.fixture(scope="session")
def baseURL(request):
    return request.config.getoption("--baseURL")
