MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def is_number(value):
    """Check whether text can be converted to a number without try/except."""
    if value == "":
        return False

    start = 0
    if value[0] == "-":
        start = 1

    if start == len(value):
        return False

    decimal_count = 0
    digit_count = 0
    i = start

    while i < len(value):
        if value[i] == ".":
            decimal_count = decimal_count + 1
        elif value[i] >= "0" and value[i] <= "9":
            digit_count = digit_count + 1
        else:
            return False

        i = i + 1

    if decimal_count > 1 or digit_count == 0:
        return False

    return True


def is_integer_text(value):
    """Check whether a string contains only digits."""
    if value == "":
        return False

    i = 0
    while i < len(value):
        if value[i] < "0" or value[i] > "9":
            return False
        i = i + 1

    return True


def date_parts(date):
    """Return [year, month, day], or an empty list for an invalid date."""
    pieces = date.split("/")

    if len(pieces) != 3:
        return []

    month_text = pieces[0]
    day_text = pieces[1]
    year_text = pieces[2]

    if not is_integer_text(month_text):
        return []
    if not is_integer_text(day_text):
        return []
    if not is_integer_text(year_text):
        return []

    month = int(month_text)
    day = int(day_text)
    year = int(year_text)

    if year < 1 or month < 1 or month > 12:
        return []

    days_in_month = [31, 28, 31, 30, 31, 30,
                     31, 31, 30, 31, 30, 31]

    if year % 4 == 0:
        if year % 100 != 0 or year % 400 == 0:
            days_in_month[1] = 29

    if day < 1 or day > days_in_month[month - 1]:
        return []

    return [year, month, day]


def date_key(date):
    """Make a number that can be compared to sort dates in calendar order."""
    parts = date_parts(date)
    if len(parts) == 0:
        return -1

    return parts[0] * 10000 + parts[1] * 100 + parts[2]


def money_text(amount):
    """Display an amount with two decimal places."""
    amount = round(amount, 2)
    if amount < 0:
        return "-$" + str(round(-amount, 2))
    return "$" + str(amount)


class Transaction:
    """Stores information about one transaction."""

    def __init__(self, date, description, category, amount):
        self.date = date
        self.description = description
        self.category = category
        self.amount = amount

    def to_line(self):
        return (self.date + "," + self.description + "," +
                self.category + "," + str(round(self.amount, 2)))

    def __str__(self):
        return (self.date + " | " + self.description + " | " +
                self.category + " | " + money_text(self.amount))


class BudgetTracker:
    """Stores transactions and budgets and runs the project features."""

    def __init__(self):
        self.transactions = []
        self.budget_limits = {}

    # MILESTONE 1: load, add, and view transactions

    def load_from_file(self, filename):
        file = open(filename, "r")
        loaded = 0

        for line in file:
            line = line.strip()

            if line != "":
                parts = line.split(",")

                if len(parts) == 4:
                    date = parts[0].strip()
                    description = parts[1].strip()
                    category = parts[2].strip()
                    amount_text = parts[3].strip()

                    if len(date_parts(date)) == 3 and is_number(amount_text):
                        amount = float(amount_text)
                        transaction = Transaction(date, description,
                                                  category, amount)
                        self.transactions.append(transaction)
                        loaded = loaded + 1
                    else:
                        print("Skipped a line with an invalid date or amount.")
                else:
                    print("Skipped a line that did not have four fields.")

        file.close()
        print(loaded, "transactions loaded.")

    def add_transaction(self, date, description, category, amount):
        if len(date_parts(date)) != 3:
            print("That date is not valid. Use MM/DD/YYYY.")
            return

        if description == "" or category == "":
            print("Description and category cannot be blank.")
            return

        transaction = Transaction(date, description, category, amount)
        self.transactions.append(transaction)
        print("Transaction added.")

    def view_all_transactions(self):
        if len(self.transactions) == 0:
            print("There are no transactions.")
            return

        print()
        print("DATE       | DESCRIPTION              | CATEGORY       | AMOUNT")
        print("---------------------------------------------------------------")

        for transaction in self.transactions:
            print(transaction)

    # MILESTONE 2: category dictionary and budget limits

    def category_totals(self):
        totals = {}

        for transaction in self.transactions:
            category = transaction.category

            if category in totals:
                totals[category] = totals[category] + transaction.amount
            else:
                totals[category] = transaction.amount

        return totals

    def set_budget_limit(self, category, limit):
        self.budget_limits[category] = limit
        print("Budget limit saved for", category + ".")

    def print_category_summary(self):
        totals = self.category_totals()

        if len(totals) == 0:
            print("There are no transactions to summarize.")
            return

        print()
        print("CATEGORY SUMMARY")
        for category in totals:
            total = round(totals[category], 2)
            print(category + ":", money_text(total))

            if category in self.budget_limits:
                spending = -total
                limit = self.budget_limits[category]
                print("  Budget limit:", money_text(limit))

                if spending > limit:
                    print("  *** OVER BUDGET ***")
                else:
                    print("  Within budget.")

    # MILESTONE 2: monthly two-dimensional list

    def build_monthly_matrix(self):
        categories = []

        for transaction in self.transactions:
            if transaction.category not in categories:
                categories.append(transaction.category)

        # Sort category names alphabetically using a basic loop.
        i = 0
        while i < len(categories):
            j = 0
            while j < len(categories) - 1:
                if categories[j].lower() > categories[j + 1].lower():
                    temporary = categories[j]
                    categories[j] = categories[j + 1]
                    categories[j + 1] = temporary
                j = j + 1
            i = i + 1

        matrix = []
        i = 0
        while i < len(categories):
            row = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
            matrix.append(row)
            i = i + 1

        for transaction in self.transactions:
            parts = date_parts(transaction.date)
            if len(parts) == 3:
                month_index = parts[1] - 1
                category_index = 0
                while category_index < len(categories):
                    if categories[category_index] == transaction.category:
                        matrix[category_index][month_index] = (
                            matrix[category_index][month_index] + transaction.amount)
                    category_index = category_index + 1

        return categories, matrix

    def print_monthly_matrix(self):
        categories, matrix = self.build_monthly_matrix()

        if len(categories) == 0:
            print("There are no transactions for the monthly matrix.")
            return

        print()
        print("MONTHLY TOTALS (expenses are negative)")
        print("CATEGORY       ", end="")

        for month in MONTHS:
            print(month.rjust(9), end="")
        print()

        i = 0
        while i < len(categories):
            print(categories[i].ljust(15), end="")
            j = 0
            while j < 12:
                print(str(round(matrix[i][j], 2)).rjust(9), end="")
                j = j + 1
            print()
            i = i + 1

    # MILESTONE 3: two-pointer purchase and refund matching

    def find_refund_matches(self):
        sorted_transactions = []
        for transaction in self.transactions:
            sorted_transactions.append(transaction)

        # Sort a copy by amount using a simple bubble sort.
        i = 0
        while i < len(sorted_transactions):
            j = 0
            while j < len(sorted_transactions) - 1:
                if sorted_transactions[j].amount > sorted_transactions[j + 1].amount:
                    temporary = sorted_transactions[j]
                    sorted_transactions[j] = sorted_transactions[j + 1]
                    sorted_transactions[j + 1] = temporary
                j = j + 1
            i = i + 1

        matches = []
        left = 0
        right = len(sorted_transactions) - 1

        while left < right:
            total = (sorted_transactions[left].amount +
                     sorted_transactions[right].amount)

            if total >= -0.01 and total <= 0.01:
                matches.append((sorted_transactions[left],
                                sorted_transactions[right]))
                left = left + 1
                right = right - 1
            elif total < 0:
                left = left + 1
            else:
                right = right - 1

        return matches

    def print_refund_matches(self):
        matches = self.find_refund_matches()

        if len(matches) == 0:
            print("No likely purchase/refund pairs were found.")
            return

        print("LIKELY PURCHASE AND REFUND PAIRS")
        for pair in matches:
            print("First: ", pair[0])
            print("Second:", pair[1])
            print()

    # MILESTONE 2: recursive binary search by date

    def recursive_search(self, sorted_transactions, target, low, high):
        if low > high:
            return -1

        middle = (low + high) // 2
        middle_date = date_key(sorted_transactions[middle].date)

        if middle_date == target:
            return middle
        elif middle_date < target:
            return self.recursive_search(sorted_transactions, target,
                                         middle + 1, high)
        else:
            return self.recursive_search(sorted_transactions, target,
                                         low, middle - 1)

    def search_by_date(self, date):
        target = date_key(date)

        if target == -1:
            print("Invalid date. Use MM/DD/YYYY.")
            return

        sorted_transactions = []
        for transaction in self.transactions:
            sorted_transactions.append(transaction)

        # Sort a copy by date using a simple bubble sort.
        i = 0
        while i < len(sorted_transactions):
            j = 0
            while j < len(sorted_transactions) - 1:
                if date_key(sorted_transactions[j].date) > date_key(sorted_transactions[j + 1].date):
                    temporary = sorted_transactions[j]
                    sorted_transactions[j] = sorted_transactions[j + 1]
                    sorted_transactions[j + 1] = temporary
                j = j + 1
            i = i + 1

        found_index = self.recursive_search(
            sorted_transactions, target, 0, len(sorted_transactions) - 1)

        if found_index == -1:
            print("No transactions found for", date)
            return

        print("Transactions found for", date + ":")
        # Move left to the first matching date.
        first = found_index
        while first > 0 and date_key(sorted_transactions[first - 1].date) == target:
            first = first - 1

        # Print every transaction with the requested date.
        i = first
        while i < len(sorted_transactions):
            if date_key(sorted_transactions[i].date) == target:
                print(sorted_transactions[i])
                i = i + 1
            else:
                break

    # MILESTONE 3: report export and session save/load

    def export_report(self, filename):
        file = open(filename, "w")
        totals = self.category_totals()
        categories, matrix = self.build_monthly_matrix()

        file.write("FINTRACK REPORT\n")
        file.write("================\n\n")
        file.write("CATEGORY SUMMARY\n")

        for category in totals:
            file.write(category + ": " + str(round(totals[category], 2)) + "\n")

        file.write("\nMONTHLY MATRIX\n")
        file.write("Category")
        for month in MONTHS:
            file.write("," + month)
        file.write("\n")

        i = 0
        while i < len(categories):
            file.write(categories[i])
            j = 0
            while j < 12:
                file.write("," + str(round(matrix[i][j], 2)))
                j = j + 1
            file.write("\n")
            i = i + 1

        file.close()
        print("Report saved to", filename)

    def save_session(self, filename):
        file = open(filename, "w")

        for transaction in self.transactions:
            file.write("T|" + transaction.date + "|" +
                       transaction.description + "|" +
                       transaction.category + "|" +
                       str(round(transaction.amount, 2)) + "\n")

        for category in self.budget_limits:
            file.write("B|" + category + "|" +
                       str(round(self.budget_limits[category], 2)) + "\n")

        file.close()
        print("Session saved to", filename)

    def load_session(self, filename):
        file = open(filename, "r")
        new_transactions = []
        new_budgets = {}

        for line in file:
            line = line.strip()
            parts = line.split("|")

            if len(parts) == 5 and parts[0] == "T":
                if len(date_parts(parts[1])) == 3 and is_number(parts[4]):
                    transaction = Transaction(
                        parts[1], parts[2], parts[3], float(parts[4]))
                    new_transactions.append(transaction)

            elif len(parts) == 3 and parts[0] == "B":
                if is_number(parts[2]):
                    new_budgets[parts[1]] = float(parts[2])

        file.close()
        self.transactions = new_transactions
        self.budget_limits = new_budgets
        print("Session loaded.")
        print("Transactions:", len(self.transactions))
        print("Budgets:", len(self.budget_limits))


def get_valid_amount():
    amount_text = input("Enter amount (negative expense, positive income/refund): ")

    while not is_number(amount_text):
        print("Please enter a valid number.")
        amount_text = input("Enter amount: ")

    return float(amount_text)


def get_valid_date():
    date = input("Enter date (MM/DD/YYYY): ")

    while len(date_parts(date)) != 3:
        print("Please enter a real date in MM/DD/YYYY format.")
        date = input("Enter date (MM/DD/YYYY): ")

    return date


def main():
    tracker = BudgetTracker()
    choice = ""

    while choice != "12":
        print()
        print("========== FINTRACK MENU ==========")
        print("1. Load transactions from file")
        print("2. View all transactions")
        print("3. Add a new transaction")
        print("4. Category summary")
        print("5. Monthly spending matrix")
        print("6. Set a budget limit")
        print("7. Find refund/purchase matches")
        print("8. Search for transactions by date")
        print("9. Export report to file")
        print("10. Save session")
        print("11. Load session")
        print("12. Quit")

        choice = input("Choose an option (1-12): ")

        if choice == "1":
            filename = input("File name (press Enter for transactions.txt): ")
            if filename == "":
                filename = "transactions.txt"
            tracker.load_from_file(filename)

        elif choice == "2":
            tracker.view_all_transactions()

        elif choice == "3":
            date = get_valid_date()
            description = input("Description: ")
            category = input("Category: ")
            amount = get_valid_amount()
            tracker.add_transaction(date, description, category, amount)

        elif choice == "4":
            tracker.print_category_summary()

        elif choice == "5":
            tracker.print_monthly_matrix()

        elif choice == "6":
            category = input("Category: ")
            limit = get_valid_amount()
            if limit < 0:
                print("Enter the budget as a positive number.")
            else:
                tracker.set_budget_limit(category, limit)

        elif choice == "7":
            tracker.print_refund_matches()

        elif choice == "8":
            date = get_valid_date()
            tracker.search_by_date(date)

        elif choice == "9":
            filename = input("Report file name (default fintrack_report.txt): ")
            if filename == "":
                filename = "fintrack_report.txt"
            tracker.export_report(filename)

        elif choice == "10":
            filename = input("Save file name (default fintrack_save.txt): ")
            if filename == "":
                filename = "fintrack_save.txt"
            tracker.save_session(filename)

        elif choice == "11":
            filename = input("Save file name (default fintrack_save.txt): ")
            if filename == "":
                filename = "fintrack_save.txt"
            tracker.load_session(filename)

        elif choice == "12":
            print("Thank you for using FinTrack.")

        else:
            print("Please choose a number from 1 to 12.")


if __name__ == "__main__":
    main()
