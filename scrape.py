import undetected_chromedriver as uc
import time
from bs4 import BeautifulSoup
import os
import stat

def scrape_website(website):
    print("Launching Chrome browser...")

    options = uc.ChromeOptions()

    # Fix for FileExistsError on Windows with undetected_chromedriver.
    # This error occurs when a previous run leaves a locked/stale driver file.
    appdata_path = os.getenv('APPDATA')
    if appdata_path and os.name == 'nt':  # Check for APPDATA and if OS is Windows
        uc_path = os.path.join(appdata_path, 'undetected_chromedriver', 'undetected_chromedriver.exe')
        if os.path.exists(uc_path):
            try:
                # Ensure the file is writable before trying to remove it
                os.chmod(uc_path, stat.S_IWRITE)
                os.remove(uc_path)
                print(f"Successfully removed stale driver file: {uc_path}")
            except Exception as e:
                print(f"Warning: Could not remove stale driver file. Error: {e}")

    # Headless is required for live servers. 'version_main' removed as 144 is invalid.
    options.add_argument("--headless=new")
    driver = uc.Chrome(options=options)

    try:
        driver.get(website)
        print("Page loaded ...")
        html = driver.page_source
        time.sleep(10)

        return html
    finally:
        driver.quit()

def extract_body_content(html_content):
    soup = BeautifulSoup(html_content, 'html.parser')
    body_content = soup.body
    if body_content:
        return str(body_content)
    return ""

def clean_body_content(body_content):
    soup = BeautifulSoup(body_content, 'html.parser')

    for script_or_style in soup(["script", "style"]):
        script_or_style.extract()

    cleaned_content = soup.get_text(separator="\n")
    cleaned_content = "\n".join(
        line.strip() for line in cleaned_content.splitlines() if line.strip()
    )

    return cleaned_content

def split_dom_content(dom_content, max_length=6000):
    return [dom_content[i:i + max_length] for i in range(0, len(dom_content), max_length)]

