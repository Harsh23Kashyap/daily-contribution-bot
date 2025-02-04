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
    """Set up Git user identity locally."""
    subprocess.run(['git', 'config', 'user.name', 'Harsh23Kashyap'], check=True)
    subprocess.run(['git', 'config', 'user.email', 'harsh.kashyap2001@gmail.com'], check=True)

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
    """Main logic to handle weekday commits."""
    # Check if in a Git repository
    if not os.path.isdir(os.path.join(script_dir, '.git')):
        print("This directory is not a Git repository.")
        exit(1)

    # Configure Git user
    configure_git()

    # Skip commits on weekends (Saturday=5, Sunday=6)
    if datetime.now().weekday() >= 5:
        print("It's the weekend. Skipping commit.")
        return

    # Introduce randomness: Only commit if the random number < 8.5
    commit_chance = random.uniform(1, 10)
    if commit_chance >= 8.5:
        print(f"Random chance {commit_chance:.2f} is too high. Skipping today's commit.")
        return
    else:
        print(f"Random chance {commit_chance:.2f} allows committing.")

    # Randomly determine the number of commits for the day (1 to 5)
    num_commits = random.randint(1, 5)
    print(f"Performing {num_commits} commits for the day.")
    
    try:
        for _ in range(num_commits):
            append_date()
            git_commit()
            time.sleep(random.randint(1, 5))  # Random delay between commits
        git_push()
    except subprocess.CalledProcessError as e:
        print(f"Git command failed: {e}")
        exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}")
        exit(1)

if __name__ == "__main__":
    main()
