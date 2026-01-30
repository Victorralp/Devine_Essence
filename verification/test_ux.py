from playwright.sync_api import sync_playwright
import time
import sys

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()

        # 1. Navigate to a product page
        print("Navigating to product page...")
        page.goto("http://localhost:5173/product/1")

        # 2. Add to cart
        print("Adding to cart...")
        # Wait for button to be visible
        page.wait_for_selector("button:has-text('Add to Cart')")
        page.click("button:has-text('Add to Cart')")

        # 3. Verify cart badge updates in Navbar (wait for it to appear)
        print("Waiting for cart badge...")
        try:
            page.wait_for_selector(".cart-badge", timeout=5000)
            badge_text = page.locator(".cart-badge").inner_text()
            print(f"Cart badge shows: {badge_text}")
            if badge_text != "1":
                print(f"Error: Expected badge to be '1', got '{badge_text}'")
                page.screenshot(path="verification/product_fail.png")
                sys.exit(1)
        except Exception as e:
            print(f"Error waiting for badge: {e}")
            page.screenshot(path="verification/product_fail.png")
            sys.exit(1)

        # 4. Navigate to Cart
        print("Navigating to cart...")
        page.goto("http://localhost:5173/cart")

        # 5. Verify ARIA label
        print("Verifying ARIA label...")
        try:
            # We expect "Decrease quantity of Herbal Soap"
            # Note: "Herbal Soap" is the name of product 1 in products.ts
            target_aria_label = "Decrease quantity of Herbal Soap"

            # Wait for the element
            page.wait_for_selector(f"button[aria-label='{target_aria_label}']", timeout=5000)

            print("Success! Found accessible button.")
            page.screenshot(path="verification/cart_success.png")

        except Exception as e:
            print(f"Failed to find ARIA label: {e}")
            page.screenshot(path="verification/cart_fail.png")
            print("Dumping page content for debug:")
            print(page.content())
            sys.exit(1)

        browser.close()

if __name__ == "__main__":
    run()
