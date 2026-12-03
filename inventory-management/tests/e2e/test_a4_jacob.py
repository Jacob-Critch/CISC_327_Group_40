from datetime import date
from playwright.sync_api import expect, sync_playwright

# TEST 1: Test Add Supplier Successful Scenario
def test_add_supplier_successful_scenario():
    with sync_playwright() as playwright:
        # SETUP: Prepare browser
        browser = playwright.chromium.launch(headless = False)
        page = browser.new_page()

        # STEP 1: Open Suppliers page
        page.goto("http://127.0.0.1:5000/ui/suppliers")
        page.screenshot(path = "tests/e2e/developmentAids/1.1 - Suppliers.png")

        # STEP 2: Fill Name field
        locator = page.get_by_label("Name")
        fill = "John Doe"
        locator.fill(fill)
        page.screenshot(path = "tests/e2e/developmentAids/1.2 - Suppliers.png")
        expect(locator).to_have_value(fill)

        # Step 3: Fill Contact Email field
        locator = page.get_by_label("Contact Email")
        fill = "johndoe@email.com"
        locator.fill(fill)
        page.screenshot(path = "tests/e2e/developmentAids/1.3 - Suppliers.png")
        expect(locator).to_have_value(fill)

        # Step 4: Add Supplier
        page.get_by_text("Add Supplier").click()
        locator = page.get_by_role("row").get_by_role("cell")
        page.screenshot(path = "tests/e2e/developmentAids/1.4 - Suppliers.png")
        expect(locator.nth(0)).to_have_text("1")
        expect(locator.nth(1)).to_have_text("John Doe")
        expect(locator.nth(2)).to_have_text("johndoe@email.com")
        expect(locator.nth(3)).to_be_enabled()
        
        # END: Close browser
        browser.close()

# TEST 2: Test Excessive OUT Transaction Boundary Scenario
def test_excessive_out_transaction_boundary_scenario():
    with sync_playwright() as playwright:
        # SETUP: Prepare browser
        browser = playwright.chromium.launch(headless = False)
        page = browser.new_page()

        # STEP 1: Open Products page
        page.goto("http://127.0.0.1:5000/ui/products")
        page.screenshot(path = "tests/e2e/developmentAids/2.1 - Products.png")

        # STEP 2: Fill Name field
        locator = page.get_by_label("Name")
        fill = "Product"
        locator.fill(fill)
        page.screenshot(path = "tests/e2e/developmentAids/2.2 - Products.png")
        expect(locator).to_have_value(fill)

        # STEP 3: Fill SKU field
        locator = page.get_by_label("SKU")
        fill = "A"
        locator.fill(fill)
        page.screenshot(path = "tests/e2e/developmentAids/2.3 - Products.png")
        expect(locator).to_have_value(fill)

        # STEP 4: Fill Unit Price field
        locator = page.get_by_label("Unit Price")
        fill = "1"
        locator.fill(fill)
        page.screenshot(path = "tests/e2e/developmentAids/2.4 - Products.png")
        expect(locator).to_have_value(fill)

        # STEP 5: Fill Quantity on Hand field
        locator = page.get_by_label("Quantity on Hand")
        fill = "1"
        locator.fill(fill)
        page.screenshot(path = "tests/e2e/developmentAids/2.5 - Products.png")
        expect(locator).to_have_value(fill)

        # STEP 6: Add Product
        page.get_by_text("Add Product").click()
        locator = page.get_by_role("row").get_by_role("cell")
        page.screenshot(path = "tests/e2e/developmentAids/2.6 - Products.png")
        expect(locator.nth(0)).to_have_text("1")
        expect(locator.nth(1)).to_have_text("Product")
        expect(locator.nth(2)).to_have_text("A")
        expect(locator.nth(3)).to_have_text("1.0")
        expect(locator.nth(4)).to_have_text("1")
        expect(locator.nth(5)).to_be_enabled()

        # STEP 7: Open Transactions page
        page.goto("http://127.0.0.1:5000/ui/transactions")
        page.screenshot(path = "tests/e2e/developmentAids/2.7 - Transactions.png")

        # STEP 8: Fill Product ID field
        locator = page.get_by_label("Product ID")
        fill = "1"
        locator.fill(fill)
        page.screenshot(path = "tests/e2e/developmentAids/2.8 - Transactions.png")
        expect(locator).to_have_value(fill)

        # STEP 9: Select Type option
        locator = page.get_by_label("Type")
        option = "OUT"
        locator.select_option(option)
        page.screenshot(path = "tests/e2e/developmentAids/2.9 - Transaction.png")
        expect(locator).to_have_value(option)

        # STEP 10: Fill Quantity field
        locator = page.get_by_label("Quantity")
        fill = "2"
        locator.fill(fill)
        page.screenshot(path = "tests/e2e/developmentAids/2.10 - Transactions.png")
        expect(locator).to_have_value(fill)

        # STEP 11: Record Transaction
        page.get_by_role("button").click()
        locator = page.get_by_role("row").get_by_role("cell")
        page.screenshot(path = "tests/e2e/developmentAids/2.11 - Transactions.png")
        expect(locator.nth(0)).to_have_text("1")
        expect(locator.nth(1)).to_have_text("1")
        expect(locator.nth(2)).to_have_text("-")
        expect(locator.nth(3)).to_have_text("OUT")
        quantity = int(locator.nth(4).text_content())
        assert quantity <= 1
        expect(locator.nth(5)).to_have_text(date.today().isoformat())

        # STEP 12: Reopen Products Page
        page.goto("http://127.0.0.1:5000/ui/products")
        page.screenshot(path = "tests/e2e/developmentAids/2.12 - Products.png")

        # STEP 13: Verify Quantity on Hand
        quantityOnHand = int(page.get_by_role("row").get_by_role("cell").nth(4).text_content())
        page.screenshot(path = "tests/e2e/developmentAids/2.13 - Products.png")
        assert quantityOnHand >= 0

        # END: Close browser
        browser.close()
