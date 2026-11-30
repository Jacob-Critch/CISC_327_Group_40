from playwright.sync_api import expect, sync_playwright

# TEST 1: Test Add Supplier Successful Scenario
def test_add_supplier_successful_scenario():
    with sync_playwright() as playwright:
        # SETUP: Prepare browser
        browser = playwright.chromium.launch()
        page = browser.new_page()

        # STEP 1: Open Suppliers page
        page.goto("http://127.0.0.1:5000/ui/suppliers")
        page.screenshot(path = "tests/e2e/developmentAids/Suppliers - 1.png")

        # STEP 2: Fill Name field
        locator = page.get_by_label("Name")
        fill = "John Doe"
        locator.fill(fill)
        page.screenshot(path = "tests/e2e/developmentAids/Suppliers - 2.png")
        expect(locator).to_have_value(fill)

        # Step 3: Fill Contact Email field
        locator = page.get_by_label("Contact Email")
        fill = "johndoe@email.com"
        locator.fill(fill)
        page.screenshot(path = "tests/e2e/developmentAids/Suppliers - 3.png")
        expect(locator).to_have_value(fill)

        # Step 4: Add Supplier
        page.get_by_text("Add Supplier").click()
        locator = page.get_by_role("row").filter(has_text = "1").get_by_role("cell")
        page.screenshot(path = "tests/e2e/developmentAids/Suppliers - 4.png")
        expect(locator.nth(0)).to_have_text("1")
        expect(locator.nth(1)).to_have_text("John Doe")
        expect(locator.nth(2)).to_have_text("johndoe@email.com")
        expect(locator.nth(3)).to_be_enabled()
        
        # END: Close browser
        browser.close()
