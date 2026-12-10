
from playwright.sync_api import sync_playwright
import time


def create_repair_order(test_data):

    # 1. Get Test Data
    email = test_data.get("email", "lavy@yopmail.com")
    phone = test_data.get("phone", "9599899387")
    first_name = test_data.get("first_name", "Lavy")
    last_name = test_data.get("last_name", "Test")
    product = test_data.get("product", "Clothing")
    category = test_data.get("category", "Coat")
    style = test_data.get("style", "C0GFB")
    signature_required = test_data.get("signature", True)

    # 2. Login Credentials
    username = "ajender@famcominc.com"
    password = "ASD123qwe!@#"

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        try:

            # Login
            page.goto("https://stage-toast.circulo.tech/index.php/login")

            page.locator("#username").wait_for(state="visible")
            page.locator("#username").fill(username)

            time.sleep(0.5)

            page.locator("#password").fill(password)

            time.sleep(0.5)

            page.get_by_role("button", name="Sign in").click()

            time.sleep(1)

            # Open Repair Orders
            page.goto("https://stage-toast.circulo.tech/#/repair")

            time.sleep(1)

            page.locator(
                '//*[@id="dash_board_class"]/div/div[1]/div/div/div[2]/div/div[1]/form/div/div[1]/div[4]/a'
            ).click()

            time.sleep(0.5)

            # Origin Selection
            page.get_by_role("button", name="Select Select").click()

            time.sleep(0.5)

            page.locator(".search-txt:visible").fill("Bath shop")

            time.sleep(0.5)

            page.locator("li.opt:visible").get_by_text(
                "Bath shop", exact=True
            ).click()

            time.sleep(0.5)

            page.get_by_role("button", name="Submit").click()

            time.sleep(1)

            # Product and Category
            page.locator("#item_pcat_id").wait_for(state="visible")
            page.locator("#item_pcat_id").select_option(product)

            time.sleep(0.5)

            page.locator("#item_category_id").select_option(category)

            time.sleep(0.5)

            # Style Selection
            page.locator(
                "input[placeholder='Search style...']"
            ).fill(style)

            time.sleep(0.5)

            page.get_by_text(style, exact=True).click()

            time.sleep(0.5)

            # Color Selection
            page.locator(
                '//*[@id="dash_board_class"]/div/div[1]/div/div/form/div/div[1]/div[7]/ul/li[1]/div/img'
            ).click()

            time.sleep(0.5)

            # Material Selection
            page.locator("#item_material_id").select_option(
                label="Cotton"
            )

            time.sleep(0.5)

            # Checkbox and Description
            page.locator('input[name="item_is_clean"]').check()

            time.sleep(0.5)

            page.locator("#item_description").fill("Test")

            time.sleep(0.5)

            page.get_by_role("button", name="Next").click()

            time.sleep(1)

            # Body Sections
            page.locator(
                '//*[@id="dash_board_class"]/div/div[1]/div/div/form/div/div[2]/div[3]/div[1]/div/ul/li[1]/div/a/span'
            ).click()

            time.sleep(0.3)

            page.locator(
                '//*[@id="dash_board_class"]/div/div[1]/div/div/form/div/div[2]/div[3]/div[2]/div/ul/li[1]/div/a/span'
            ).click()

            time.sleep(0.3)

            page.locator(
                '//*[@id="dash_board_class"]/div/div[1]/div/div/form/div/div[2]/div[3]/div[3]/div/ul/li[1]/div/a/span'
            ).click()

            time.sleep(0.3)

            page.locator(
                '//*[@id="dash_board_class"]/div/div[1]/div/div/form/div/div[2]/div[3]/div[4]/div/ul/li[1]/div/a/span'
            ).click()

            time.sleep(1)

            # Service Selection
            service = page.locator(
                '//*[@id="dash_board_class"]/div/div[1]/div/div/form/div/div[2]/div[5]/div[2]/table/tbody/tr[1]/td[1]/div/a/div'
            )

            service.wait_for(state="visible", timeout=10000)

            time.sleep(0.5)

            service.click()

            time.sleep(0.5)

            # Confirmation Dialog
            with page.expect_event("dialog") as dialog_info:
                page.get_by_role("button", name="Next").click()

            dialog = dialog_info.value

            print("Confirmation:", dialog.message)

            dialog.accept()

            time.sleep(1)

            # Upload Image
            page.locator("#fileFront").set_input_files(
                r"D:\Product images\martin-blanquer-yOCIkYb1L5g-unsplash.jpg"
            )

            time.sleep(1)

            page.get_by_role("button", name="Next").click()

            time.sleep(1)

            page.get_by_role("button", name="Continue").click()

            time.sleep(1)

            # Customer Information
            page.locator("#user_email").wait_for(state="visible")

            page.locator("#user_email").fill(email)

            time.sleep(0.5)

            page.locator("#user_phone").fill(phone)

            time.sleep(0.5)

            page.locator("#user_first_name").fill(first_name)

            time.sleep(0.5)

            page.locator("#user_last_name").fill(last_name)

            time.sleep(0.5)

            page.locator(
                '//*[@id="dash_board_class"]/div/div[1]/div/div/div[1]/fieldset/div[12]/div/input[2]'
            ).fill("W1S 4SR")

            time.sleep(0.5)

            page.locator(
                '//*[@id="dash_board_class"]/div/div[1]/div/div/div[1]/fieldset/div[13]/div/input'
            ).fill("Paul Smith Ltd")

            time.sleep(0.5)

            page.locator(
                '//*[@id="dash_board_class"]/div/div[1]/div/div/div[1]/fieldset/div[14]/div/input'
            ).fill("16 Royal Arcade")

            time.sleep(0.5)

            page.locator(
                '//*[@id="dash_board_class"]/div/div[1]/div/div/div[1]/fieldset/div[16]/div/input'
            ).fill("London")

            time.sleep(0.5)

            page.get_by_role("button", name="Next").click()

            time.sleep(1)

            # Negative Test: Blank Email or First Name
            if email == "" or first_name == "":

                print("Negative scenario submitted.")
                print("Please check the validation message.")

                time.sleep(3)
                return

            # Order Summary
            page.get_by_role(
                "radio", name=" Store collection"
            ).click()

            time.sleep(0.5)

            page.locator(
                '//*[@id="dash_board_class"]/div/div[1]/div/div/div[2]/fieldset/div[5]/div[1]/input'
            ).click()

            time.sleep(0.5)

            # Signature
            if signature_required:

                page.locator("#signatureCanvas").wait_for(
                    state="visible"
                )

                signature = page.locator("#signatureCanvas")

                box = signature.bounding_box()

                page.mouse.move(
                    box["x"] + 30,
                    box["y"] + 50
                )

                page.mouse.down()

                page.mouse.move(
                    box["x"] + 60,
                    box["y"] + 30,
                    steps=10
                )

                page.mouse.move(
                    box["x"] + 90,
                    box["y"] + 50,
                    steps=10
                )

                page.mouse.move(
                    box["x"] + 120,
                    box["y"] + 25,
                    steps=10
                )

                page.mouse.move(
                    box["x"] + 150,
                    box["y"] + 45,
                    steps=10
                )

                page.mouse.up()

                time.sleep(0.5)

            # Next Button
            page.get_by_role("button", name="Next").click()

            time.sleep(1)

            # Negative Test: Without Signature
            if not signature_required:

                print("Signature negative scenario submitted.")
                print("Please check the signature validation.")

                time.sleep(3)
                return

            # Thank You Page
            page.get_by_text(
                "Go To Repair Orders",
                exact=True
            ).click()

            time.sleep(1)

            print("Repair Order automation completed.")

            time.sleep(3)

        finally:

            browser.close()
