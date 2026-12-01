# Monthly finances and election returns in Python

These two scripts answer different questions with the same tool, Python’s CSV reader.

**PyBank.** The budget file covers 86 months and totals $38,382,578 in net profit and losses. The biggest month-to-month improvement came in February 2012 ($1,926,159). The steepest drop came in September 2013 ($2,196,167). Across the 85 changes between months, the average was −$2,315.12.

**PyPoll.** The election script counts each ballot by candidate, prints the vote shares, and reports the winner or a tie. It reads the file once, so the tally works with any number of candidates.

Run either script with Python 3 from the repository folder. Both use the standard library.

```sh
python PyBankComplete.py
python PyPoll.py
```

[Budget data](budget_data.csv) · [Budget results](out_Budget_dat) · [Election data](election_data.csv)
