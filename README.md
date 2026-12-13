# Discord 3-Letter Username Checker

A lightweight Python CLI tool that checks Discord availability for up to 400 three-character usernames listed in `usernames.txt`.

## Requirements
- **Python 3.10+** installed (on Windows, tick **"Add Python to PATH"** when installing).
- Active internet connection.

## Step-by-Step Setup & Run

### 1. Download the Repository
Click **Code > Download ZIP** on GitHub and extract the folder, or clone it with Git:
```bash
git clone [https://github.com/2005s/discord-username-checker.git](https://github.com/2005s/discord-username-checker.git)
cd discord-username-checker

### 2. Open Terminal Inside the Folder
- **Windows:** Open the project folder, click the address bar, type `cmd`, and press `Enter`.
- **macOS / Linux:** Open Terminal and `cd` into the project folder.

### 3. Install Dependencies
- **Windows:** `python -m pip install requests`
- **macOS / Linux:** `pip install requests`

### 4. Run the Checker
- **Windows:** `python checker.py`
- **macOS / Linux:** `python3 checker.py`

## How It Works
- Reads up to 400 usernames line-by-line from `usernames.txt`.
- Prints live status in the terminal (`AVAILABLE` or `Taken`).
- Saves any available names to `available.txt`.
- Pauses automatically on HTTP `429` rate limits before retrying.

## Disclaimer
For educational and research purposes only. High-frequency or automated requests to Discord's API may violate Discord's Terms of Service and cause temporary IP rate limits.
