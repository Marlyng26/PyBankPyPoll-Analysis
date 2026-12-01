import csv
from pathlib import Path


def main():
    with Path(__file__).with_name("budget_data.csv").open(newline="") as source:
        rows = list(csv.DictReader(source))

    amounts = [int(row["Profit/Losses"]) for row in rows]
    changes = [
        (row["Date"], current - previous)
        for row, previous, current in zip(rows[1:], amounts, amounts[1:])
    ]
    print(f"Total months: {len(rows)}")
    print(f"Total: ${sum(amounts):,}")
    if changes:
        average = sum(change for _, change in changes) / len(changes)
        print(f"Average change: ${average:,.2f}")
        for label, choose in [("Greatest increase", max), ("Greatest decrease", min)]:
            date, change = choose(changes, key=lambda entry: entry[1])
            print(f"{label}: {date} (${change:,})")


if __name__ == "__main__":
    main()
