import os
import csv
from datetime import datetime

BASE = "reports"
SS = os.path.join(BASE, "screenshots")
XML = os.path.join(BASE, "xml")

os.makedirs(SS, exist_ok=True)
os.makedirs(XML, exist_ok=True)

CSV_FILE = os.path.join(BASE, "app_tree.csv")

if not os.path.exists(CSV_FILE):
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Screen", "Screenshot", "XML", "Timestamp"])


def capture_screen(driver, name):
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")

    screenshot = os.path.join(SS, f"{name}_{ts}.png")
    xmlfile = os.path.join(XML, f"{name}_{ts}.xml")

    driver.save_screenshot(screenshot)

    with open(xmlfile, "w", encoding="utf-8") as f:
        f.write(driver.page_source)

    with open(CSV_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([name, screenshot, xmlfile, ts])