import csv
import json

from playwright.sync_api import TimeoutError, sync_playwright

import utils


def main():
    print("\n\nType 'help' to see available commands.\n")

    while True:
        command = input("Write a command:\n> ")

        match command:
            case "scan":
                scan()
            case "scanb":
                scan(False)
            case "add":
                addItem()
            case "remove":
                removeItem()
            case "view":
                viewItems()
            case "prev":
                show_last_entry()
            case "help":
                showHelp()
            case _:
                print("Unknown command. Try again.")
                continue


def scan(is_headless: bool = True) -> None:
    if not utils.empty_list_check():
        return
    print("Getting links...")
    links = utils.get_list_items(1)
    prices: list[str] = []

    print("Opening browser...")
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=is_headless)
        page = browser.new_page()
        print("Visiting links...")

        for link_number, link in enumerate(links, start=1):
            try:
                page.goto(link)
                price_locator = page.locator('[class*="price-default--current--"]')
                price_text = price_locator.inner_text()
                prices.append(price_text)
                print(f"Link {link_number}/{len(links)} - OK")
            except TimeoutError:
                prices.append("ERROR")
                print(f"Link {link_number}/{len(links)} - ERROR")
                continue

        browser.close()
        print("Done!")

    print("")
    names = utils.get_list_items(0)
    utils.show_result(names, prices)
    utils.write_to_history(names, prices)


def addItem() -> None:
    print("Write product name:")
    item_name = input(">")
    print("Paste product link:")
    item_link = input(">")
    with open("products.csv", "a", encoding="UTF-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([item_name, item_link])
    print("----- Item added -----")


def removeItem() -> None:
    if not utils.empty_list_check():
        return

    viewItems()

    try:
        item_number = int(input("Type the number of product to remove it: "))
    except Exception:
        print("Looks like you entered a weird number. Try again.")
        return

    with open("products.csv", "r", encoding="UTF-8", newline="") as file:
        reader = csv.reader(file)
        rows = list(reader)

        if item_number in range(1, len(rows) + 1):
            rows.pop(item_number - 1)
        else:
            print("No such number in list.")
            return

    with open("products.csv", "w", encoding="UTF-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(rows)

    print("----- Item removed -----")


def viewItems() -> bool:
    if not utils.empty_list_check():
        return False

    with open("products.csv", "r", encoding="UTF-8", newline="") as file:
        reader = csv.reader(file)

        rows = list(reader)
        row_number = 1
        print("\n----- Items list -----")
        for row in rows:
            if row:
                print(str(row_number) + ". " + row[0])
                row_number += 1

        print("----- End of list -----")
        return True


def show_last_entry() -> None:
    with open("history.json", "r", encoding="UTF-8") as file:
        data = json.load(file)
        last_session = data[-1]
        for key, value in last_session.items():
            print(f"{key} - {value}")


def showHelp() -> None:
    print(
        "scan - to start prices scan\n"
        "scanb - to start prices scan with opening a browser\n"
        "add - to add a product\n"
        "remove - to remove a product\n"
        "view - to view the list of all products\n"
        "prev - show previous scan results\n"
        "help - show available commands\n"
        "To stop the program (during the process also) press Ctrl+C\n"
    )


if __name__ == "__main__":
    main()
