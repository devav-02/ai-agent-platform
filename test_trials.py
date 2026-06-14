from Database.db import (
    book_trial,
    get_all_trials
)

book_trial(
    "Abhishek",
    "9876543210",
    "2026-06-12"
)

trials = get_all_trials()

for trial in trials:
    print(trial)