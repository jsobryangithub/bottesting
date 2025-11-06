import time
import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

def setup_driver():
    """Sets up a headless Chrome driver."""
    print("Setting up headless Chrome driver...")
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    
    driver = None # Initialize driver as None
    
    try:
        print("Attempt 1: Trying with Selenium Manager (automatic)...")
        driver = webdriver.Chrome(options=chrome_options)
        driver.implicitly_wait(5) # Wait for elements
        print("Selenium Manager success.")
        return driver
        
    except Exception as e:
        print(f"Selenium Manager failed: {e}")
        print("Attempt 2: Trying explicit path for Raspberry Pi...")
        
        try:
            # This is the specific path for chromium-driver on Raspberry Pi
            pi_driver_path = '/usr/bin/chromedriver'
            service = webdriver.ChromeService(executable_path=pi_driver_path)
            driver = webdriver.Chrome(service=service, options=chrome_options)
            driver.implicitly_wait(5) # Wait for elements
            print("Explicit path success.")
            return driver
            
        except Exception as e2:
            print(f"Explicit path also failed: {e2}")
            print("\n--- TROUBLESHOOTING ---")
            print("1. Did you run 'sudo apt-get install chromium-driver'?")
            print(f"2. Does the file exist? Check: ls -l {pi_driver_path}")
            print("--------------------------")
            return None # Return None to main so it can exit gracefully
def test_benign_bot(driver):
    try:
        print("\n--- Running 'Benign Bot' ---")
        # 1. Go to your site
        driver.get("https://yoursite.xyz/testform.html") # Corrected URL
        print(f"Loaded page: {driver.title}")
        
        # 2. Find and click a link
        about_link = driver.find_element(By.LINK_TEXT, "About Us") 
        about_link.click()
        
        print(f"Clicked on: {driver.title}")
        time.sleep(1)
    except Exception as e:
        print(f"Benign Bot test failed: {e}")

def test_xss_bot(driver):
    try:
        print("\n--- Running 'XSS Bot' ---")
        # Using the HTML form you provided in our previous chat
        driver.get("https://yoursite.xyz/testform.html") # Use a local or live form

        search_bar = driver.find_element(By.NAME, "user_name") 

        payload = "<script>alert('XSS-TEST')</script>"
        search_bar.send_keys(payload)
        
        print(f"Injected payload: {payload}")
        time.sleep(1)
    except Exception as e:
        print(f"XSS Bot test failed: {e}")

def test_sqli_bot(driver):
    try:
        print("\n--- Running 'SQLi Bot' ---")
        # Using a local form page for this test
        driver.get("https://yoursite.xyz/testform.html")

        username_field = driver.find_element(By.NAME, "user_name")
        password_field = driver.find_element(By.NAME, "user_password")

        payload = "' OR '1'='1"
        username_field.send_keys(payload)
        password_field.send_keys("password") # Use any dummy password

        print(f"Injected payload: {payload}")
        time.sleep(1)
    except Exception as e:
        print(f"SQLi Bot test failed: {e}")

def test_traversal_bot(driver):
    try:
        print("\n--- Running 'Directory Traversal Bot' ---")
        payload = "../../../etc/passwd"
        test_url = f"https://yoursite.xyz/testform.html/view?file={payload}" # Corrected URL
        
        driver.get(test_url)
        
        print(f"Attempted to access: {test_url}")
        # In a real test, you'd check driver.page_source for 'root:'
        time.sleep(1)
    except Exception as e:
        print(f"Directory Traversal Bot failed: {e}")

def test_velocity_bot():
    """This test uses 'requests', not Selenium, so it's separate."""
    try:
        print("\n--- Running 'Velocity Bot' (Rate Limiting) ---")
        url_to_test = "https://yoursite.xyz/testform.html" # Corrected URL
        request_count = 100

        start_time = time.time()
        for i in range(request_count):
            response = requests.post(url_to_test, data={"username": "bot"}) 
            print(f"Request {i+1}/{request_count} - Status: {response.status_code}")
            
            if response.status_code == 429:
                print("\n!!! SUCCESS: Rate limit hit! (Status 429) !!!\n")
                break
        
        end_time = time.time()
        print(f"Completed {request_count} requests in {end_time - start_time:.2f} seconds.")
    except Exception as e:
        print(f"Velocity Bot failed: {e}")

# --- Main execution ---
if __name__ == "__main__":
    driver = None
    try:
        # Setup the single driver
        driver = setup_driver()
        
        # --- IMPORTANT CHECK ---
        # Only run tests if the driver was successfully created
        if driver:
            print("\nDriver setup complete. Starting tests...")
            
            # Run all tests that use Selenium
            # test_benign_bot(driver) # Uncomment to run
            test_xss_bot(driver)
            test_sqli_bot(driver)
            # test_traversal_bot(driver) # Uncomment to run
        
        else:
            print("\nDriver setup failed. Cannot run Selenium tests.")
            
    except Exception as e:
        print(f"A critical error occurred during tests: {e}")
    finally:
        # Clean up the single driver at the very end
        if driver:
            print("\nAll tests complete. Closing browser.")
            driver.quit()

    # Run the non-Selenium test (this can run even if driver failed)
    test_velocity_bot() # Uncomment to run