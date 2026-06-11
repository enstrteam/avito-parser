import asyncio
from functools import partial

from loguru import logger
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from consumer.core.config import settings


def _build_options() -> Options:
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    return options


def _fetch_html(url: str) -> str:
    driver = webdriver.Remote(
        command_executor=settings.selenium_grid_url,
        options=_build_options(),
    )
    try:
        driver.get(url)
        return driver.page_source
    finally:
        driver.quit()


class SeleniumClient:
    async def fetch_html(self, url: str) -> str:
        logger.info("Fetching URL: {}", url)
        loop = asyncio.get_running_loop()
        html = await loop.run_in_executor(None, partial(_fetch_html, url))
        logger.info("Fetched {} bytes from {}", len(html), url)
        return html
