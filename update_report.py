
import os
import re
import time

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))

CSS_FILE = os.path.join(PROJECT_DIR, "reports", "report.css")
HTML_FILE = os.path.join(PROJECT_DIR, "reports", "report.html")


def update_report():

    if not os.path.exists(CSS_FILE):
        print("CSS file not found!")
        return

    if not os.path.exists(HTML_FILE):
        print("HTML report not found. Generate it once using pytest.")
        return

    with open(CSS_FILE, "r", encoding="utf-8") as file:
        custom_css = file.read()

    with open(HTML_FILE, "r", encoding="utf-8") as file:
        html = file.read()

    pattern = r"(<style[^>]*>)(.*?)(</style>)"

    match = re.search(pattern, html, flags=re.DOTALL | re.IGNORECASE)

    if not match:
        print("Could not find the style section in report.html.")
        return

    original_css = match.group(2)

    # Remove previously inserted custom CSS
    marker = "/* AUTOMATIC CUSTOM CSS START */"
    if marker in original_css:
        original_css = original_css.split(marker)[0]

    updated_css = (
        original_css.rstrip()
        + "\n\n"
        + marker
        + "\n"
        + custom_css
        + "\n/* AUTOMATIC CUSTOM CSS END */\n"
    )

    updated_html = (
        html[:match.start()]
        + match.group(1)
        + updated_css
        + match.group(3)
        + html[match.end():]
    )

    with open(HTML_FILE, "w", encoding="utf-8") as file:
        file.write(updated_html)

    print("Report CSS updated successfully!")


def watch_css():

    print("\nAUTOMATIC REPORT CSS UPDATER")
    print("Watching reports/report.css...")
    print("Save CSS to update report.html.")
    print("Press CTRL+C to stop.\n")

    last_modified = os.path.getmtime(CSS_FILE)

    try:
        while True:
            time.sleep(1)

            current_modified = os.path.getmtime(CSS_FILE)

            if current_modified != last_modified:
                last_modified = current_modified
                time.sleep(0.5)
                update_report()

    except KeyboardInterrupt:
        print("\nAutomatic updater stopped.")


if __name__ == "__main__":
    update_report()

    if os.path.exists(CSS_FILE):
        watch_css()
