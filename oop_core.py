"""Day 2 - OOP core: Expense, Budget, Task.
Day 3 additions: Expense.describe(), Expense.__eq__, Budget.large_expenses().

currency and count are CLASS variables (shared by every Expense).
amount, category, note are INSTANCE variables (each object has its own).
"""


class Expense:
    currency = "INR"  # class variable
    count = 0         # class variable

    def __init__(self, amount: float, category: str, note: str = "") -> None:
        self.amount = amount      # instance variables
        self.category = category
        self.note = note
        Expense.count += 1

    def is_large(self, threshold: float = 500) -> bool:
        return self.amount > threshold

    def describe(self) -> str:
        return f"{self.currency} {self.amount:.2f} {self.category}"

    def __eq__(self, other) -> bool:
        if not isinstance(other, Expense):
            return NotImplemented
        return self.amount == other.amount and self.category == other.category

    def __repr__(self) -> str:
        return f"Expense({self.currency} {self.amount:.2f}, {self.category!r})"


class Budget:
    """Composition: a Budget holds a list of Expense objects."""

    def __init__(self, name: str) -> None:
        self.name = name
        self.expenses = []

    def add(self, expense: Expense) -> None:
        self.expenses.append(expense)

    def total(self) -> float:
        return sum(e.amount for e in self.expenses)

    def by_category(self) -> dict:
        totals = {}
        for e in self.expenses:
            totals[e.category] = totals.get(e.category, 0) + e.amount
        return totals

    def large_expenses(self, threshold: float = 500) -> list:
        return [e for e in self.expenses if e.is_large(threshold)]

    def __repr__(self) -> str:
        return (f"Budget({self.name!r}, {len(self.expenses)} expenses, "
                f"{Expense.currency} {self.total():.2f})")


class Task:
    def __init__(self, title: str, priority: str = "medium") -> None:
        self.title = title
        self.priority = priority
        self.done = False

    def complete(self) -> None:
        self.done = True

    def __repr__(self) -> str:
        status = "done" if self.done else "pending"
        return f"Task({self.title!r}, priority={self.priority!r}, {status})"


if __name__ == "__main__":
    lunch = Expense(150, "food", "thali")
    recharge = Expense(899, "recharge", "mobile")
    fuel = Expense(200, "fuel", "fuel cost")
    print(lunch)
    print(recharge)
    print(f"Expenses created so far: {Expense.count}")
    print("Lunch is large:", lunch.is_large())        # False
    print("Recharge is large:", recharge.is_large())  # True

    december = Budget("December")
    december.add(lunch)
    december.add(recharge)
    december.add(fuel)
    print(december)
    print("Total:", december.total())
    print("By category:", december.by_category())

    task = Task("Finish Day 2 OOP", priority="high")
    print(task)
    task.complete()
    print(task)
