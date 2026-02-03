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

def has_staged_changes():
    return subprocess.run(
        ["git", "diff", "--cached", "--quiet"]
    ).returncode != 0

# -------------------------------------------------
# Date / Context
# -------------------------------------------------

TODAY = date.today()
MONTH = TODAY.month
WEEKDAY = TODAY.weekday()  # Mon=0

PEAK_MONTHS = {1, 2, 3, 8, 9, 10}

# -------------------------------------------------
# Seasonal + Weekly Skip Logic
# -------------------------------------------------

if MONTH == 12:               # December chill
    base_skip_prob = 0.55
elif MONTH in PEAK_MONTHS:    # grind months
    base_skip_prob = 0.20
else:
    base_skip_prob = 0.35

# Weekly rhythm (randomized, not deterministic)
if WEEKDAY == 0:      # Monday
    base_skip_prob += 0.10
elif WEEKDAY == 4:    # Friday
    base_skip_prob += 0.15

# -------------------------------------------------
# Vacation / Burnout Gap (3–5 days once every 2–3 months)
# -------------------------------------------------

random.seed(TODAY.strftime("%Y-%m"))
vacation_start = random.randint(1, 20)
vacation_length = random.randint(3, 5)

if vacation_start <= TODAY.day <= vacation_start + vacation_length:
    print("🌴 Vacation / burnout window")
    sys.exit(0)

# -------------------------------------------------
# Monthly random zero-activity weekdays
# -------------------------------------------------

if random.random() < 0.15:
    print("Random zero-activity weekday")
    sys.exit(0)

# -------------------------------------------------
# Global probabilistic skip
# -------------------------------------------------

if random.random() < base_skip_prob:
    print("Skipping today (probabilistic)")
    sys.exit(0)

# -------------------------------------------------
# Panic Mode Logic (MONTHLY, PEAK-HEAVY)
# -------------------------------------------------

random.seed(TODAY.strftime("%Y-%m"))
panic_day = random.randint(1, 28)

if MONTH in PEAK_MONTHS:
    panic_today = TODAY.day == panic_day
else:
    # Outside peak months → panic once every ~3 months
    panic_today = TODAY.day == panic_day and random.random() < 0.35

# Panic more likely mid-week
if panic_today and WEEKDAY not in (1, 2, 3):  # Tue–Thu
    panic_today = False

# -------------------------------------------------
# Commit Volume + Timing
# -------------------------------------------------

if panic_today:
    num_commits = random.randint(15, 20)
    delay_range = (10, 25)  # tight timestamps
    commit_messages = ["fix", "temp", "oops"]
    print(f"🚨 PANIC MODE: {num_commits} commits")
else:
    num_commits = random.choices(
        [1, 2, 3],
        weights=[0.6, 0.3, 0.1]
    )[0]
    delay_range = (60, 240)

    months_since_start = (TODAY.year - 2024) * 12 + MONTH

    if months_since_start < 4:
        commit_messages = ["fix", "wip", "temp"]
    else:
        commit_messages = [
            "refactor helper utils",
            "add edge case handling",
            "cleanup",
            "small fix",
            "forgot newline",
            "oops",
        ]

# -------------------------------------------------
# Execute Commits
# -------------------------------------------------

for _ in range(num_commits):
    append_change()
    commit(random.choice(commit_messages))
    if num_commits > 1:
        time.sleep(random.randint(*delay_range))

# -------------------------------------------------
# Push
# -------------------------------------------------

if has_staged_changes():
    run(["git", "push"])
else:
    print("No staged changes to push")
