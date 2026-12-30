"""Month 1 Day 1: Python refresher through a tiny expense tracker."""
import json
from pathlib import Path

DATA_FILE = Path("expenses.json")


def load_expenses() -> list[dict]:
    if not DATA_FILE.exists():
        return []
    return json.loads(DATA_FILE.read_text())


def save_expenses(expenses: list[dict]) -> None:
    DATA_FILE.write_text(json.dumps(expenses, indent=2))


def add_expense(expenses: list[dict], amount: float, category: str, note: str) -> None:
    expenses.append({"amount": amount, "category": category, "note": note})


def total_by_category(expenses: list[dict]) -> dict[str, float]:
    totals: dict[str, float] = {}
    for e in expenses:
        totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]
    return totals


if __name__ == "__main__":
    expenses = load_expenses()
    while True:
        try:
            amount = float(input("Amount: "))
            if amount <= 0:
                print("Amount must be greater than 0. Try again.")
                continue
            break
        except ValueError:
            print("Please enter a number, like 150 or 499.50.")
    category = input("Category: ")
    note = input("Note: ")
    add_expense(expenses, amount, category, note)
    save_expenses(expenses)
    print("\n--- Spending summary ---")
    totals = total_by_category(expenses)
    for category, total in sorted(totals.items(), key=lambda item: item[1], reverse=True):
        print(f"{category:<12} ₹{total:,.2f}")
    print(f"{'TOTAL':<12} ₹{sum(totals.values()):,.2f}")
    # TODO 1: read amount/category/note from input() instead of hard-coding
    # TODO 2: reject amount <= 0 with a clear message (try/except)
    # TODO 3: print a formatted summary, highest category first