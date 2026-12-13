import time
import requests

URL = "https://discord.com/api/v9/unique-username/username-attempt-unauthed"
HEADERS = {
    "Content-Type": "application/json",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
}


def check_username(username: str) -> bool | None:
    try:
        response = requests.post(
            URL,
            json={"username": username},
            headers=HEADERS,
            timeout=10,
        )

        if response.status_code == 200:
            data = response.json()
            return not data.get("taken", True)

        if response.status_code == 429:
            retry_after = float(response.json().get("retry_after", 5))
            print(f"[!] Rate limited. Sleeping for {retry_after:.1f}s...")
            time.sleep(retry_after)
            return check_username(username)

        print(f"[?] Unexpected status for '{username}': {response.status_code}")
        return None

    except requests.RequestException as exc:
        print(f"[Error] Request failed for '{username}': {exc}")
        return None


def main() -> None:
    try:
        with open("usernames.txt", "r", encoding="utf-8") as file:
            usernames = [line.strip().lower() for line in file if line.strip()]
    except FileNotFoundError:
        print("[!] 'usernames.txt' not found. Create it and add 3-letter usernames (one per line).")
        return

    if not usernames:
        print("[!] 'usernames.txt' is empty.")
        return

    print(f"[*] Checking {len(usernames)} usernames...\n")

    for name in usernames:
        status = check_username(name)

        if status is True:
            print(f"[+] AVAILABLE : {name}")
            with open("available.txt", "a", encoding="utf-8") as out_file:
                out_file.write(f"{name}\n")
        elif status is False:
            print(f"[-] Taken     : {name}")

        time.sleep(2.5)

    print("\n[*] Done. Available names (if any) are saved in available.txt.")


if __name__ == "__main__":
    main()
