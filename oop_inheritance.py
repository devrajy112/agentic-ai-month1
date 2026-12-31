"""Day 3 - Inheritance and polymorphism.

Builds on Day 2's oop_core.py. Run from the repo root:
    python oop_inheritance.py
"""

from oop_core import Budget, Expense


class RecurringExpense(Expense):
    """Inheritance: a RecurringExpense IS an Expense, plus a frequency."""

    def __init__(self, amount: float, category: str, frequency: str, note: str = "") -> None:
        super().__init__(amount, category, note)  # reuse parent constructor
        self.frequency = frequency

    def describe(self) -> str:
        # Overrides Expense.describe(): same call, different output.
        return f"{self.currency} {self.amount:.2f} {self.category}, repeats {self.frequency}"

    def yearly_cost(self) -> float:
        periods = {"weekly": 52, "monthly": 12, "yearly": 1}
        return self.amount * periods.get(self.frequency, 1)


if __name__ == "__main__":
    recharge = RecurringExpense(899, "recharge", "monthly", "mobile")
    lunch = Expense(150, "food", "thali")
    fuel = Expense(200, "fuel", "fuel cost")

    # Polymorphism: same describe() call, different behaviour per class.
    print(lunch.describe())               # INR 150.00 food
    print(recharge.describe())            # INR 899.00 recharge, repeats monthly
    print("Yearly:", recharge.yearly_cost())   # 10788
    print("Large:", recharge.is_large())       # True (inherited from Expense)
    print(isinstance(recharge, Expense))       # True

    # __eq__: equality by value, not identity.
    print(Expense(150, "food") == lunch)       # True
    print(Expense(200, "food") == lunch)       # False

    january = Budget("January")
    january.add(recharge)
    january.add(lunch)
    january.add(fuel)
    print(january)
    print("By category:", january.by_category())
    print("Large expenses:", january.large_expenses())
