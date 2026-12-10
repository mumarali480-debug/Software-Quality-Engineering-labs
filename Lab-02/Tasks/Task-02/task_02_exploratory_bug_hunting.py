"""Lab 02 - Task 2: Exploratory Bug Hunting.

Source: STQA_Lab_Manual_02.pdf, page 6; deliverable counts on page 8.
Python support added for a manual task; no supplied Python solution exists.

The script measures one login-to-Products observation for standard_user and
performance_glitch_user in separate sessions. It then opens problem_user for
hands-on exploration of Products, Cart, Checkout, sorting, and cart badges.
Enter your own observations in the terminal. Results are not prefilled as bugs.
"""

import argparse
import csv
import json
from datetime import datetime
from pathlib import Path
from time import perf_counter

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


FIELDS = ["ID", "Account", "Area", "Observation", "Expected Result",
          "Steps to Reproduce", "Evidence"]


def login(driver, username):
    driver.get("https://www.saucedemo.com/")
    wait = WebDriverWait(driver, 40)
    wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys(username)
    driver.find_element(By.CSS_SELECTOR, '[data-test="password"]').send_keys("secret_sauce")
    started = perf_counter()
    driver.find_element(By.CSS_SELECTOR, '[data-test="login-button"]').click()
    wait.until(EC.url_contains("inventory.html"))
    title = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "title")))
    assert title.text == "Products", "Products was not displayed"
    return perf_counter() - started


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--resume", type=Path, help="Continue adding observations to an existing Task 2 CSV")
    args = parser.parse_args()
    lab = Path(__file__).resolve().parents[2]
    results = lab / "Output" / "results"
    screenshots = lab / "Output" / "screenshots"
    results.mkdir(parents=True, exist_ok=True)
    screenshots.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    csv_path = args.resume.resolve() if args.resume else results / ("raw_observations_" + stamp + ".csv")
    timings = []
    observations = []
    if args.resume:
        if not csv_path.is_file():
            parser.error("The --resume CSV does not exist.")
        with csv_path.open(encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream)
            if set(reader.fieldnames or []) != set(FIELDS):
                parser.error("Use the original raw-observations CSV, not a classified or report file.")
            observations = [row for row in reader if row.get("Observation", "").strip()]
        print("Resuming", len(observations), "observations from", csv_path)

    def next_number():
        used = {row["ID"] for row in observations}
        number = 1
        while f"DEF_{number:02d}" in used:
            number += 1
        return number

    def save():
        with csv_path.open("w", encoding="utf-8-sig", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(observations)
        if timings:
            (results / ("login_timings_" + stamp + ".json")).write_text(
                json.dumps({"measurements": timings,
                            "note": "One sample per fresh browser session; includes login response and page rendering. This is not a benchmark or a defect threshold."},
                           indent=2), encoding="utf-8")

    def attach_screenshot(driver, record, path):
        # The entered observation has already been saved. Evidence capture is
        # best-effort so a browser/screenshot problem cannot erase written work.
        try:
            if driver.save_screenshot(str(path)):
                record["Evidence"] = path.relative_to(lab).as_posix()
            else:
                print("Screenshot was not saved; your observation is still recorded.")
        except Exception as exc:
            print("Screenshot could not be captured:", exc)
        save()

    # Collect measured observations without labeling a slow response as a defect.
    for username in ["standard_user", "performance_glitch_user"]:
        if any(row.get("Account") == username and row.get("Area") == "Login / Products load time"
               for row in observations):
            continue
        driver = webdriver.Chrome()
        try:
            elapsed = login(driver, username)
            screenshot = screenshots / ("task_02_" + username + "_" + stamp + ".png")
            timings.append({"account": username, "seconds": elapsed})
            record = {
                "ID": f"DEF_{next_number():02d}", "Account": username,
                "Area": "Login / Products load time",
                "Observation": f"Login click to visible Products heading: {elapsed:.3f} seconds (one sample).",
                "Expected Result": "Compare accounts under similar conditions; the manual specifies no numeric performance threshold.",
                "Steps to Reproduce": f"Open SauceDemo; log in as {username}; measure until Products is visible.",
                "Evidence": "",
            }
            observations.append(record)
            save()
            attach_screenshot(driver, record, screenshot)
            print(username + ":", round(elapsed, 3), "seconds")
        finally:
            driver.quit()

    if len(timings) == 2:
        print("Difference (performance_glitch_user - standard_user):",
              round(timings[1]["seconds"] - timings[0]["seconds"], 3), "seconds")
    print("Now explore the open browser manually; type actual observations below.")
    print("Record successful behavior too. A raw observation is not automatically a defect.")
    driver = webdriver.Chrome()
    try:
        driver.maximize_window()
        login(driver, "problem_user")
        areas = [
            ("Products", "Compare product names, images, details, and prices."),
            ("Sorting", "Try sorting names A-Z/Z-A and prices low-high/high-low. Compare actual order."),
            ("Cart", "Add and remove products. Check the badge count and Cart contents."),
            ("Checkout", "Walk through Checkout with test data and note any field or navigation problems."),
            ("Additional observations", "Return to any area and record remaining independent observations."),
        ]
        for area, instruction in areas:
            print("\n" + area + ": " + instruction)
            print("One observation per entry; press Enter on a blank observation to continue.")
            while True:
                observation = input("Observation: ").strip()
                if not observation:
                    break
                expected = input("Expected behavior: ").strip()
                steps = input("Reproduction steps (separate steps with semicolons): ").strip()
                number = next_number()
                screenshot = screenshots / (f"task_02_DEF_{number:02d}_" + stamp + ".png")
                record = {
                    "ID": f"DEF_{number:02d}", "Account": "problem_user", "Area": area,
                    "Observation": observation, "Expected Result": expected,
                    "Steps to Reproduce": steps, "Evidence": "",
                }
                observations.append(record)
                save()
                attach_screenshot(driver, record, screenshot)
    finally:
        try:
            save()
        finally:
            driver.quit()
    print("\nSaved", len(observations), "raw observations:", csv_path)
    if len(observations) < 8:
        print("The manual asks for at least 8 raw observations. Add further real observations before submission.")
        print("Continue this same file with --resume", csv_path)
    print("Run Task 3 to decide which observations are defects and classify them.")


if __name__ == "__main__":
    main()
