import openpyxl
import re
import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import NoSuchElementException, TimeoutException
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


GROUP_NAME = "<your-desired-group-name>"
DELAY = 3  # Seconds to wait between actions


# ----------------------------------------------------------- #
def open_whatsapp_web():
    options = Options()
    # options.add_argument(f"--user-data-dir={USER_DATA_PATH}")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])

    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://web.whatsapp.com")

    print("[INFO] Waiting for WhatsApp to pass the splash screen...")

    # We wait for the 'pane-side' or the 'main' app container to appear
    # This ensures the splash screen you sent is GONE.
    try:
        WebDriverWait(driver, 100).until(
            EC.presence_of_element_located((By.XPATH, "//div[@id='pane-side'] | //div[@role='navigation']"))
        )
        print("[INFO] WhatsApp Web Interface Loaded.")
    except Exception:
        print("[ERROR] Failed to load interface. Check if QR scan is needed.")
    return driver


def extract_number():
    INPUT_FILE = os.path.expanduser("/Users/<user-name>/Downloads/<file-name>.xlsx")

    phone_re = re.compile(r'(?<!\d)(?:\+91[-\s]?)?[6-9]\d{9}(?!\d)')

    wb = openpyxl.load_workbook(INPUT_FILE)
    mobile_numbers = []

    for ws in wb.worksheets:
        for row in ws.iter_rows():
            for cell in row:
                if cell.value is None:
                    continue
                matches = phone_re.findall(str(cell.value))
                for m in matches:
                    num = re.sub(r'\D', '', m)
                    if num.startswith("91") and len(num) > 10:
                        num = num[-10:]
                    mobile_numbers.append(num)

    mobile_numbers = list(dict.fromkeys(mobile_numbers))
    return mobile_numbers


def create_group(driver, contact_list, group_name):
    try:
        added_contacts = []
        not_found_contacts = []


        total_contacts = len(contact_list)
        processed = 0

        print(f"[START] Total contacts to process: {total_contacts}")

        btn = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[@aria-label='New chat']")))

        btn.click()
        time.sleep(0.5)

        # STEP 2: SELECT 'NEW GROUP'
        # This usually appears in a dropdown or a new pane
        new_group_btn = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//*[contains(text(), 'New group')]"))
        )
        new_group_btn.click()
        time.sleep(0.5)

        search_box = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, "//input[@placeholder='Search name or number']"))
        )

        start_time = time.time()

        # STEP 3: ADD PARTICIPANTS
        for contact in contact_list:
            processed += 1
            cycle_start = time.time()
            print(f"[INFO] Searching for {contact}...")

            search_box.send_keys(contact)
            time.sleep(2)

            try:
                #driver.find_element(By.XPATH, "//*[contains(text(), 'No contacts found')]")
                driver.find_element(By.XPATH, "//span[contains(@class,'_ao3e') and contains(text(),'No contacts found')]")
                print(f"[WARN] Contact not found")
                not_found_contacts.append(contact)
                search_box.send_keys(Keys.COMMAND + "a")
            except NoSuchElementException:
                search_box.send_keys(Keys.ENTER)
                print(f"[INFO] Contact found")

                added_contacts.append(contact)
                # time.sleep(0.5)

            cycle_time = time.time() - cycle_start
            elapsed_time = time.time() - start_time

            avg_time = elapsed_time / processed
            remaining_contacts = total_contacts - processed
            eta = remaining_contacts * avg_time
            print(
                f"[INFO] Added contacts count: {len(added_contacts)} | "
                f"Cycle Time: {cycle_time:.2f}s | "
                f"Avg Time: {avg_time:.2f}s | "
                f"ETA: {eta:.2f}s"
            )

            print(f"[INFO] Moving to next contact...\n")
            # time.sleep(0.2)

        print("\n[INFO] Finished processing contact list.")

        print("\n========== SUMMARY ==========")
        print(f"Total Contacts: {total_contacts}")
        print(f"Successfully Added: {len(added_contacts)}")
        print(f"Not Found: {len(not_found_contacts)}")

        print("\nAdded Contacts:")
        print(added_contacts)

        print("\nNot Found Contacts:")
        print(not_found_contacts)
        print("================================")

        # STEP 4: PROCEED
        # The 'Next' arrow button
        next_arrow = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//div[@aria-label='Next']"))
        )
        next_arrow.click()
        time.sleep(2)

        # STEP 5: GROUP NAME & FINISH
        group_name_input = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, "//div[@contenteditable='true']"))
        )
        group_name_input.send_keys(group_name)
        time.sleep(1)

        confirm_btn = WebDriverWait(driver, 20).until(
            EC.element_to_be_clickable((By.XPATH, "//div[@aria-label='Create group']"))
        )
        confirm_btn.click()
        print(f"[DONE] Group '{group_name}' created!")

    except Exception as e:
        print(f"[ERROR] Automation broke at: {e}")

def chunk_list(items, chunk_size=1000):
    for i in range(0, len(items), chunk_size):
        yield items[i:i + chunk_size]




if __name__ == "__main__":
    browser = open_whatsapp_web()
    wait = WebDriverWait(browser, 300)
    # create_group_1(browser, numbers, GROUP_NAME)
    numbers_list = extract_number()

    for index, group_numbers in enumerate(chunk_list(numbers_list, 1000), start=1):
        group_name = f"{GROUP_NAME}_{index}"
        create_group(browser, group_numbers, group_name)
        time.sleep(8)

    # create_group(browser, numbers_list, GROUP_NAME)
    #

    browser.quit()
