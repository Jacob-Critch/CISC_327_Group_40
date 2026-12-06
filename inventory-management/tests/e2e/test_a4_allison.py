from playwright.sync_api import expect, sync_playwright
import sys


# Testing creating a product with UI and ensuring it displays
def test_add_product_e2e_successful_scenario():
    with sync_playwright() as playwright:
        # Prepare browser
        browser = playwright.chromium.launch(headless = False)
        context = browser.new_context(record_video_dir="tests/e2e/screen_recordings/")
        page = context.new_page()

        # Open products page
        page.request.post("http://127.0.0.1:5000/reset")
        page.goto("http://127.0.0.1:5000/ui/products")
        page.screenshot(path = "tests/e2e/screen_recordings/AddProductsUISuccessful_1.png")

        # Fill name field
        locator = page.get_by_label("Name")
        fill = "Test_Product"
        locator.fill(fill)
        page.screenshot(path = "tests/e2e/screen_recordings/AddProductsUISuccessful_2.png")
        expect(locator).to_have_value(fill)

        # Fill SKU field
        locator = page.get_by_label("SKU")
        fill = "AAAA"
        locator.fill(fill)
        page.screenshot(path = "tests/e2e/screen_recordings/AddProductsUISuccessful_4.png")
        expect(locator).to_have_value(fill)

        # Fill unit price field
        locator = page.get_by_label("Unit Price")
        fill = str(10.0)
        locator.fill(fill)
        page.screenshot(path = "tests/e2e/screen_recordings/AddProductsUISuccessful_5.png")
        expect(locator).to_have_value(fill)

        # Fill quantity on hand field
        locator = page.get_by_label("Quantity on Hand")
        fill = str(1)
        locator.fill(fill)
        page.screenshot(path = "tests/e2e/screen_recordings/AddProductsUISuccessful_6.png")
        expect(locator).to_have_value(fill)

        # Add Product
        page.get_by_text("Add Product").click()
        locator = page.get_by_role("row").get_by_role("cell")
        page.screenshot(path = "tests/e2e/screen_recordings/AddProductsUISuccessful_7.png")
        expect(locator.nth(0)).to_have_text("1")
        expect(locator.nth(1)).to_have_text("Test_Product")
        expect(locator.nth(2)).to_have_text("AAAA")
        expect(locator.nth(3)).to_have_text("10.0")
        expect(locator.nth(4)).to_have_text("1")
        expect(locator.nth(5)).to_have_text("Delete")
        expect(locator.nth(5)).to_be_enabled()
        
        # Close browser
        video = page.video
        page.close()
        video.save_as("tests/e2e/screen_recordings/AddProductsUISuccessful.webm")
        context.close()
        browser.close()

# Testing creating a product with boundary unit price and quantity and ensuring it displays
def test_add_product_e2e_boundary_values_success():
    with sync_playwright() as playwright:
        # Prepare browser
        browser = playwright.chromium.launch(headless = False)
        context = browser.new_context(record_video_dir="tests/e2e/screen_recordings/")
        page = context.new_page()

        # Open products page
        page.request.post("http://127.0.0.1:5000/reset")
        page.goto("http://127.0.0.1:5000/ui/products")
        page.screenshot(path = "tests/e2e/screen_recordings/AddProductsUIBoundarySuccessful_1.png")

        # Fill name field
        locator = page.get_by_label("Name")
        fill = "Test_Product"
        locator.fill(fill)
        page.screenshot(path = "tests/e2e/screen_recordings/AddProductsUIBoundarySuccessful_2.png")
        expect(locator).to_have_value(fill)

        # Fill SKU field
        locator = page.get_by_label("SKU")
        fill = "AAAA"
        locator.fill(fill)
        page.screenshot(path = "tests/e2e/screen_recordings/AddProductsUIBoundarySuccessful_3.png")
        expect(locator).to_have_value(fill)

        # Fill unit price field
        locator = page.get_by_label("Unit Price")
        fill = str(sys.float_info.max)
        locator.fill(fill)
        page.screenshot(path = "tests/e2e/screen_recordings/AddProductsUIBoundarySuccessful_4.png")
        expect(locator).to_have_value(fill)

        # Fill quantity on hand field
        locator = page.get_by_label("Quantity on Hand")
        fill = str(sys.maxsize)
        locator.fill(fill)
        page.screenshot(path = "tests/e2e/screen_recordings/AddProductsUIBoundarySuccessful_5.png")
        expect(locator).to_have_value(fill)

        # Add Product
        page.get_by_text("Add Product").click()
        locator = page.get_by_role("row").get_by_role("cell")
        page.screenshot(path = "tests/e2e/screen_recordings/AddProductsUIBoundarySuccessful_6.png")
        expect(locator.nth(0)).to_have_text("1")
        expect(locator.nth(1)).to_have_text("Test_Product")
        expect(locator.nth(2)).to_have_text("AAAA")
        expect(locator.nth(3)).to_have_text(str(sys.float_info.max))
        expect(locator.nth(4)).to_have_text(str(sys.maxsize))
        expect(locator.nth(5)).to_have_text("Delete")
        expect(locator.nth(5)).to_be_enabled()
        
        # Close browser
        video = page.video
        page.close()
        video.save_as("tests/e2e/screen_recordings/AddProductsUIBoundarySuccessful.webm")
        context.close()
        browser.close()