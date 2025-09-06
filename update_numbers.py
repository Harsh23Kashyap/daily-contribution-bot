#!/usr/bin/env python3
import subprocess
from datetime import datetime
import os
import random
import time

# Ensure the script runs in the directory where it's located
script_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(script_dir)

def configure_git():
    """Set up Git user identity."""
    subprocess.run(['git', 'config', '--global', 'user.name', 'Harsh23Kashyap'], check=True)
    subprocess.run(['git', 'config', '--global', 'user.email', 'harsh.kashyap2001@gmail.com'], check=True)

def append_date():
    """Append today's date to the file."""
    today = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    with open('date.txt', 'a') as f:
        f.write(f"Today's date is {today}\n")

def git_commit():
    """Stage and commit changes."""
    subprocess.run(['git', 'add', 'date.txt'], check=True)
    date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    commit_message = f"Commit at {date}"
    subprocess.run(['git', 'commit', '-m', commit_message], check=True)

def git_push():
    """Push changes to the repository."""
    subprocess.run(['git', 'push'], check=True)

def main():
    """Main logic to handle weekday commits, with rare 'burst' commit days."""
    # Configure Git user
    configure_git()

    # Determine if today is a 'burst' commit day (1-2 times in 30 days)
    burst_chance = random.randint(1, 30)
    if burst_chance in (18, 23):  # You can pick any two numbers between 1 and 30
        num_commits = random.randint(12, 15)
        print(f"🎉 Burst day! Performing {num_commits} commits to look more active.")
    else:
        # Normal commit logic
        commit_chance = random.uniform(1, 10)
        if commit_chance >= 5:
            print(f"Random chance {commit_chance:.2f} is too high. Skipping today's commit.")
            return
        else:
            print(f"Random chance {commit_chance:.2f} allows committing.")
        num_commits = random.randint(1, 5)
        print(f"Performing {num_commits} commits for the day.")

    try:
        for i in range(num_commits):
            append_date()
            git_commit()
            # Add a small random delay between commits for realism
            time.sleep(random.uniform(0.5, 2.0))
        git_push()
    except Exception as e:
        print(f"Error: {str(e)}")
        exit(1)

if __name__ == "__main__":
    main()
