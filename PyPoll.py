import csv
from collections import Counter
from pathlib import Path


def main():
    with Path(__file__).with_name("election_data.csv").open(newline="") as source:
        counts = Counter(row["Candidate"] for row in csv.DictReader(source))

    total = sum(counts.values())
    print(f"Total votes: {total:,}")
    if total:
        for candidate, votes in counts.most_common():
            print(f"{candidate}: {votes / total:.2%} ({votes:,})")
        highest = max(counts.values())
        winners = [name for name, votes in counts.items() if votes == highest]
        label = "Winner" if len(winners) == 1 else "Tie"
        print(f"{label}: {', '.join(winners)}")


if __name__ == "__main__":
    main()
