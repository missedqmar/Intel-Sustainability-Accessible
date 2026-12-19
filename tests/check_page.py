"""Optional browser checks for the static page. Run from the repository root."""

from pathlib import Path

from playwright.sync_api import expect, sync_playwright


def check_page(page):
    page.goto(Path("index.html").resolve().as_uri())
    toggle = page.get_by_role("button", name="Dark mode")
    toggle.click()
    expect(toggle).to_have_attribute("aria-pressed", "true")
    expect(page.locator(".timeline")).to_have_css("scroll-behavior", "auto")

    # Each milestone should open its own dialog and restore the tab position.
    page.locator(".timeline").focus()
    buttons = page.locator(".timeline-card button")
    expect(buttons).to_have_count(9)
    for button in buttons.all():
        page.keyboard.press("Tab")
        expect(button).to_be_focused()
        page.keyboard.press("Enter")
        dialog = page.locator(button.get_attribute("data-bs-target"))
        expect(dialog).to_be_focused()
        page.keyboard.press("Escape")
        expect(dialog).to_be_hidden()
        expect(button).to_be_focused()

    for lang, direction in [("AR-EG", "rtl"), ("ku-Latn", "ltr"), ("ku-Arab", "rtl"), ("en", "ltr")]:
        page.evaluate("lang => document.documentElement.lang = lang", lang)
        expect(page.locator("html")).to_have_attribute("dir", direction)

    assert page.evaluate("bootstrap.Carousel.getInstance(document.querySelector('#impactCarousel')) !== null")
    page.locator(".carousel-control-next").click()
    expect(page.locator(".carousel-item.active h3")).to_have_text("Water Stewardship")
    page.locator(".carousel-control-prev").click()
    expect(page.locator(".carousel-item.active h3")).to_have_text("Carbon & Energy")

    email = page.get_by_role("textbox", name="Email address")
    email.fill("reader@example.com")
    email.press("Enter")
    expect(page.get_by_role("status")).to_contain_text("Valid email format")
    expect(email).to_have_value("")

    for width in [320, 768, 769, 1440]:
        page.set_viewport_size({"width": width, "height": 768})
        assert page.evaluate("document.documentElement.scrollWidth") <= width, width
        expect(page.locator(".timeline")).to_have_css("flex-direction", "column" if width <= 768 else "row")


if __name__ == "__main__":
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        check_page(browser.new_page(reduced_motion="reduce"))
        browser.close()
