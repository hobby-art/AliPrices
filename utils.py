import csv
import json
from datetime import datetime


def empty_list_check() -> bool:
    with open("products.csv", "r", encoding="UTF-8", newline="") as file:
        reader = csv.reader(file)

        rows = list(reader)
        if not rows:
            print("The list is empty.")
            return False
        else:
            return True


def get_list_items(index: int) -> list[str]:
    with open("products.csv", "r", encoding="UTF-8", newline="") as file:
        reader = csv.reader(file)
        rows = list(reader)
        items: list[str] = []
        for row in rows:
            items.append(row[index])
        return items


def show_result(names: list[str], prices: list[str]) -> None:
    max_name_len = max(len(name) for name in names) if names else 0
    padding = max_name_len + 5

    for name, price in zip(names, prices):
        print(f"{name:.<{padding}}{price}")


def format_prices(raw_prices: list[str]) -> list[str]:
    clean_prices: list[str] = []
    for price in raw_prices:
        price = price.replace("грн.", "").replace(",", "").replace("US $", "")
        clean_prices.append(price)
    return clean_prices


def write_to_history(names: list[str], raw_prices: list[str]) -> None:
    clean_prices = format_prices(raw_prices)
    today_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    session_data = dict(zip(names, clean_prices))

    new_entry = {"date": today_date}
    new_entry.update(session_data)

    try:
        with open("history.json", "r", encoding="UTF-8") as file:
            data = json.load(file)
    except json.JSONDecodeError:
        print(
            "Could not write to 'history.json'. Something wrong with the file's content.\n"
            "If entries were manually removed, make sure that empty square brackets [] are present."
        )
        return

    data.append(new_entry)

    with open("history.json", "w", encoding="UTF-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)
