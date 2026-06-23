#!/usr/bin/env python3

import subprocess
from datetime import datetime, date
import random
import os
import sys
import time

# -------------------------------------------------
# Setup
# -------------------------------------------------

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
os.chdir(SCRIPT_DIR)


def run(cmd):
    subprocess.run(cmd, check=True)


def append_change():
    with open("date.txt", "a") as f:
        f.write(f"update at {datetime.now()}\n")


def commit(message):
    run(["git", "add", "date.txt"])
    run(["git", "commit", "-m", message])


# -------------------------------------------------
# Date
# -------------------------------------------------

TODAY = date.today()
MONTH = TODAY.month
DAY = TODAY.day
WEEKDAY = TODAY.weekday()

PEAK_MONTHS = {1, 2, 3, 8, 9, 10}

print(f"Date: {TODAY}")

# -------------------------------------------------
# Separate RNGs
# -------------------------------------------------

# Stable within a month
monthly_rng = random.Random(TODAY.strftime("%Y-%m"))

# Different every workflow run
daily_rng = random.Random()

# -------------------------------------------------
# Skip Probability
# -------------------------------------------------

if MONTH == 12:
    base_skip_prob = 0.55
elif MONTH in PEAK_MONTHS:
    base_skip_prob = 0.20
else:
    base_skip_prob = 0.35

if WEEKDAY == 0:
    base_skip_prob += 0.10
elif WEEKDAY == 4:
    base_skip_prob += 0.15

print(f"Skip probability = {base_skip_prob:.2f}")

# -------------------------------------------------
# Vacation Window
# -------------------------------------------------

vacation_length = monthly_rng.randint(3, 5)
vacation_start = monthly_rng.randint(1, 28 - vacation_length)

if vacation_start <= DAY <= vacation_start + vacation_length:
    print("Vacation window")
    sys.exit(0)

# -------------------------------------------------
# Monthly Panic Day
# -------------------------------------------------

panic_day = monthly_rng.randint(1, 28)

if MONTH in PEAK_MONTHS:
    panic_today = DAY == panic_day
else:
    panic_today = DAY == panic_day and monthly_rng.random() < 0.35

if panic_today and WEEKDAY not in (1, 2, 3):
    panic_today = False

# -------------------------------------------------
# Daily Random Skips
# -------------------------------------------------

if daily_rng.random() < 0.15:
    print("Random zero activity day")
    sys.exit(0)

if daily_rng.random() < base_skip_prob:
    print("Probabilistic skip")
    sys.exit(0)

# -------------------------------------------------
# Commit Count
# -------------------------------------------------

if panic_today:
    num_commits = daily_rng.randint(15, 20)
    delay_range = (1, 3)

    commit_messages = [
        "fix",
        "temp",
        "oops",
    ]

    print(f"PANIC MODE ({num_commits} commits)")

else:
    num_commits = daily_rng.choices(
        [1, 2, 3],
        weights=[0.6, 0.3, 0.1],
    )[0]

    delay_range = (1, 2)

    months_since_start = (TODAY.year - 2024) * 12 + MONTH

    if months_since_start < 4:
        commit_messages = [
            "fix",
            "wip",
            "temp",
        ]
    else:
        commit_messages = [
            "fix",
            "cleanup",
            "refactor",
            "small fix",
            "update",
            "minor changes",
            "oops",
        ]

print(f"Creating {num_commits} commit(s)")

# -------------------------------------------------
# Commit
# -------------------------------------------------

for i in range(num_commits):
    append_change()
    commit(daily_rng.choice(commit_messages))
    print(f"Committed {i+1}/{num_commits}")

    if i != num_commits - 1:
        time.sleep(daily_rng.randint(*delay_range))

# -------------------------------------------------
# Push
# -------------------------------------------------

print("Pushing...")
run(["git", "push"])
print("Done.")
