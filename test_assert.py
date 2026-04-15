import requests as rq
import pytest
import sys
import argparse
import re
import pytest
from playwright.sync_api import sync_playwright
from playwright.sync_api import Page, Browser, expect


def test_element_text():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto("https://playwright.dev/")

        # Проверка текста
        h1_text = page.locator("h1").inner_text()
        print(h1_text)
#        assert h1_text == "Playwright"

        # Проверка что содержит
        if ("Playnotwright" not in h1_text):
            @pytest.mark.soft_assert_level("broken")
        else:
            print('УСПЕШНО')

#        assert "Playnotwright" in h1_text

#        # Проверка длины
#        assert len(h1_text) < 0

        browser.close()

test_element_text()