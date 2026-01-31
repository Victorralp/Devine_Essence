from playwright.sync_api import sync_playwright, expect
import time

def verify_cart_feedback():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Capture logs
        page.on("console", lambda msg: print(f"Console: {msg.text}"))
        page.on("pageerror", lambda err: print(f"Page Error: {err}"))

        try:
            page.goto("http://localhost:5173/product/1")
            page.wait_for_load_state("networkidle")

            # Screenshot before click
            page.screenshot(path="verification_before.png")

            # Find Add to Cart button
            add_btn = page.get_by_role("button", name="Add to Cart")

            if add_btn.count() > 0:
                add_btn.click()
                time.sleep(0.5)
                page.screenshot(path="verification_feedback.png")

                added_btn = page.get_by_role("button", name="Added!")
                if added_btn.is_visible():
                    print("SUCCESS: Button text changed to 'Added!'")
                else:
                    print("FAILURE: Button text did not change")
            else:
                print("FAILURE: 'Add to Cart' button not found")

        except Exception as e:
            print(f"Error: {e}")

        browser.close()

if __name__ == "__main__":
    verify_cart_feedback()
