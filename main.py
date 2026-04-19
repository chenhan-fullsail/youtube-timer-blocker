import ctypes
import sys
import time
from pathlib import Path
from datetime import datetime, timedelta

# ──────────────────────────────────────────────
# Configuration
# ──────────────────────────────────────────────
HOSTS_PATH = Path(r"C:\Windows\System32\drivers\etc\hosts")
REDIRECT_IP = "127.0.0.1"

BEGIN_MARKER = "# >>> YT_BLOCKER_START >>>"
END_MARKER   = "# <<< YT_BLOCKER_END <<<"

YOUTUBE_DOMAINS = [
    "youtube.com",
    "www.youtube.com",
    "m.youtube.com",
    "youtu.be",
    "www.youtu.be",
    "youtube-nocookie.com",
    "www.youtube-nocookie.com",
    "youtubekids.com",
    "www.youtubekids.com",
    "youtube.googleapis.com",
    "accounts.youtube.com",
    "i.ytimg.com",
]

# ──────────────────────────────────────────────
# Admin check
# ──────────────────────────────────────────────
def is_admin() -> bool:
    try:
        return bool(ctypes.windll.shell32.IsUserAnAdmin())
    except Exception:
        return False


def ensure_admin() -> None:
    if not is_admin():
        print("[ERROR] Please run this script as Administrator.")
        sys.exit(1)


# ──────────────────────────────────────────────
# Hosts file helpers
# ──────────────────────────────────────────────
def read_hosts() -> str:
    return HOSTS_PATH.read_text(encoding="utf-8", errors="ignore")


def write_hosts(content: str) -> None:
    HOSTS_PATH.write_text(content, encoding="utf-8")


def build_block_section() -> str:
    lines = [BEGIN_MARKER]
    for domain in YOUTUBE_DOMAINS:
        lines.append(f"{REDIRECT_IP} {domain}")
    lines.append(END_MARKER)
    return "\n".join(lines) + "\n"


def remove_managed_block(content: str) -> str:
    """Strip only the lines we added (between our markers)."""
    start = content.find(BEGIN_MARKER)
    end   = content.find(END_MARKER)
    if start != -1 and end != -1:
        end += len(END_MARKER)
        before = content[:start].rstrip()
        after  = content[end:].lstrip()
        sep = "\n\n" if before and after else ""
        return before + sep + after
    return content


def is_blocked() -> bool:
    return BEGIN_MARKER in read_hosts()


# ──────────────────────────────────────────────
# Block / Unblock
# ──────────────────────────────────────────────
def block_youtube() -> None:
    content = read_hosts()
    content = remove_managed_block(content).rstrip() + "\n\n"
    content += build_block_section()
    write_hosts(content)
    # Flush DNS cache so changes take effect immediately
    import subprocess
    subprocess.run(["ipconfig", "/flushdns"], capture_output=True)
    print("[OK] YouTube is now BLOCKED.")


def unblock_youtube() -> None:
    content = read_hosts()
    new_content = remove_managed_block(content)
    write_hosts(new_content)
    import subprocess
    subprocess.run(["ipconfig", "/flushdns"], capture_output=True)
    print("[OK] YouTube is now UNBLOCKED.")


# ──────────────────────────────────────────────
# Countdown timer
# ──────────────────────────────────────────────
def countdown_until_reblock(minutes: int) -> None:
    """Show a live mm:ss countdown in the console, then return."""
    end_time = datetime.now() + timedelta(minutes=minutes)
    print()
    while True:
        remaining     = end_time - datetime.now()
        total_seconds = int(remaining.total_seconds())
        if total_seconds <= 0:
            print("\rTime remaining: 00:00   ")
            break
        mins, secs = divmod(total_seconds, 60)
        print(f"\rTime remaining: {mins:02d}:{secs:02d}  ", end="", flush=True)
        time.sleep(1)
    print()


# ──────────────────────────────────────────────
# Main menu
# ──────────────────────────────────────────────
def main() -> None:
    ensure_admin()

    while True:
        status = "BLOCKED" if is_blocked() else "UNBLOCKED"
        print(f"\n=== YouTube Timer Blocker === (currently: {status})")
        print("  1) Block YouTube")
        print("  2) Unblock YouTube temporarily (with countdown)")
        print("  3) Check current status")
        print("  4) Exit")
        choice = input("Choose [1-4]: ").strip()

        if choice == "1":
            block_youtube()

        elif choice == "2":
            try:
                minutes = int(input("Allow YouTube for how many minutes? ").strip())
                if minutes <= 0:
                    raise ValueError
            except ValueError:
                print("[ERROR] Please enter a positive integer.")
                continue
            unblock_youtube()
            print(f"YouTube will be re-blocked in {minutes} minute(s).")
            countdown_until_reblock(minutes)
            block_youtube()
            print("Time expired. YouTube has been BLOCKED again.")

        elif choice == "3":
            print(f"[STATUS] YouTube is currently {'BLOCKED' if is_blocked() else 'UNBLOCKED'}.")

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("[ERROR] Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
