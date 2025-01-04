#!/usr/bin/env python3
import subprocess
from datetime import datetime
import os

# Ensure the script runs in the directory where it's located
script_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(script_dir)

def append_date():
    """Append today's date to the file."""
    today = datetime.now().strftime('%Y-%m-%d')
    with open('date.txt', 'a') as f:
        f.write(f"Today's date is {today}\n")

def git_commit():
    """Stage, commit, and push changes to the repository."""
    subprocess.run(['git', 'add', 'date.txt'], check=True)
    date = datetime.now().strftime('%Y-%m-%d')
    commit_message = f"Add date: {date}"
    subprocess.run(['git', 'commit', '-m', commit_message], check=True)

def git_push():
    """Push the changes to the remote repository."""
    subprocess.run(['git', 'push'], check=True)

def main():
    """Main script logic."""
    # Only run on weekdays (Monday=0, ..., Sunday=6)
    if datetime.now().weekday() >= 5:
        print("It's the weekend. Skipping commit.")
        return

    # Append the date, commit, and push
    append_date()
    git_commit()
    git_push()

if __name__ == "__main__":
    main()
