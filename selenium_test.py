#!/usr/bin/env python3
"""
Selenium automation script for the Dynamic Quiz Application (Frugal Testing assignment).
Usage:
  python3 selenium_test.py --url file:///path/to/index.html --outdir ./test_artifacts

Requirements (install via pip):
  pip install selenium webdriver-manager

Notes:
- If using a remote server, serve the index.html via http://localhost:8000 or similar.
- For screen recording, use ffmpeg (instructions in README).
"""

import os
import time
import argparse
import logging
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s: %(message)s')

def save_screenshot(driver, outdir, name):
    path = os.path.join(outdir, f"{name}.png")
    driver.save_screenshot(path)
    logging.info(f"Saved screenshot: {path}")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--url', required=True, help='URL to the quiz (file:// or http://)')
    parser.add_argument('--outdir', default='test_artifacts', help='Directory to save screenshots/logs')
    args = parser.parse_args()

    outdir = args.outdir
    os.makedirs(outdir, exist_ok=True)

    # Setup Chrome driver
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    # options.add_argument("--headless=new")  # comment out if you want to record screen
    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()), options=options)

    try:
        logging.info("Opening quiz URL...")
        driver.get(args.url)
        logging.info(f"Current URL: {driver.current_url}")
        logging.info(f"Title: {driver.title}")
        with open(os.path.join(outdir, "page_info.txt"), "w") as f:
            f.write(f"URL: {driver.current_url}\nTitle: {driver.title}\n")

        save_screenshot(driver, outdir, "landing_page")

        # Start Quiz
        start_btn = WebDriverWait(driver, 5).until(EC.element_to_be_clickable((By.ID, "start-btn")))
        start_btn.click()
        logging.info("Clicked Start Quiz")
        # wait for first question to appear
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.ID, "question-card")))
        save_screenshot(driver, outdir, "first_question_displayed")

        # Loop through questions and select 3rd option (index 2) as example
        # The app allows navigation via Next button
        total_text = driver.find_element(By.ID, "total-questions").text
        total = int(total_text) if total_text.isdigit() else 0
        logging.info(f"Total questions detected: {total}")

        for i in range(total):
            logging.info(f"Processing question {i+1}")
            # wait for options to be present
            opts = WebDriverWait(driver, 5).until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "#options-list .option")))
            # pick the 3rd option if exists, otherwise pick the first
            pick_idx = 2 if len(opts) >= 3 else 0
            opts[pick_idx].click()
            logging.info(f"Selected option index: {pick_idx}")
            save_screenshot(driver, outdir, f"q{i+1}_selected_option")

            # click next or submit if last
            if i < total - 1:
                nxt = driver.find_element(By.ID, "next-btn")
                nxt.click()
                time.sleep(0.5)  # small wait for render
            else:
                # submit
                sub = driver.find_element(By.ID, "submit-btn")
                sub.click()
                # accept confirm dialog if present
                try:
                    alert = driver.switch_to.alert
                    alert.accept()
                except Exception:
                    pass

        # Wait for results area
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.ID, "result-card")))
        save_screenshot(driver, outdir, "result_displayed")

        # Capture stats
        correct = driver.find_element(By.ID, "stat-correct").text
        wrong = driver.find_element(By.ID, "stat-wrong").text
        tot_time = driver.find_element(By.ID, "stat-time").text
        logging.info(f"Results: {correct} | {wrong} | {tot_time}")
        with open(os.path.join(outdir, "results.txt"), "w") as f:
            f.write(f"{correct}\n{wrong}\n{tot_time}\n")

        # Save browser console logs if available
        try:
            logs = driver.get_log('browser')
            with open(os.path.join(outdir, "browser_console.log"), "w") as f:
                for entry in logs:
                    f.write(f"{entry['level']}: {entry['message']}\n")
            logging.info("Saved browser console logs")
        except Exception as e:
            logging.warning(f"Could not retrieve browser logs: {e}")

    except Exception as e:
        logging.exception("Test failed with exception")
        with open(os.path.join(outdir, "error.log"), "w") as f:
            f.write(str(e))
    finally:
        driver.quit()
        logging.info("Test run completed. Driver closed.")

if __name__ == '__main__':
    main()
