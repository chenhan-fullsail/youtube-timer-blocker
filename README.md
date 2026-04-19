# youtube-timer-blocker

A Python script to **block** or **temporarily unblock** YouTube on Windows by editing the system `hosts` file, with a live `mm:ss` countdown timer that automatically re-blocks YouTube when time runs out.

---

## Features

- Block YouTube instantly (12 domains covered)
- Unblock YouTube for a chosen number of minutes
- Live countdown timer displayed in the console (`Time remaining: 04:32`)
- Auto re-blocks when the timer hits zero
- Flushes DNS cache automatically after every change (`ipconfig /flushdns`)
- Shows current block status in the menu
- Safe: only edits its own marked section in the hosts file

---

## Requirements

- Windows 10 / 11
- Python 3.8+
- **Must be run as Administrator**

---

## Installation

```bash
git clone https://github.com/chenhan-fullsail/youtube-timer-blocker.git
cd youtube-timer-blocker
```

No external dependencies required - uses only Python standard library.

---

## Usage

Right-click your terminal and choose **Run as Administrator**, then:

```bash
python main.py
```

You will see a menu:

```
=== YouTube Timer Blocker === (currently: UNBLOCKED)
  1) Block YouTube
  2) Unblock YouTube temporarily (with countdown)
  3) Check current status
  4) Exit
Choose [1-4]:
```

### Option 2 - Temporary unblock with countdown

```
Allow YouTube for how many minutes? 10
[OK] YouTube is now UNBLOCKED.
YouTube will be re-blocked in 10 minute(s).

Time remaining: 09:47
```

When the timer expires:

```
Time remaining: 00:00
[OK] YouTube is now BLOCKED.
Time expired. YouTube has been BLOCKED again.
```

---

## How It Works

The script adds entries to `C:\Windows\System32\drivers\etc\hosts` that redirect YouTube domains to `127.0.0.1`, making them unreachable. The block section is wrapped in markers so only its own entries are ever removed:

```
# >>> YT_BLOCKER_START >>>
127.0.0.1 youtube.com
127.0.0.1 www.youtube.com
...
# <<< YT_BLOCKER_END <<<
```

---

## Blocked Domains

| Domain |
|--------|
| youtube.com |
| www.youtube.com |
| m.youtube.com |
| youtu.be |
| www.youtu.be |
| youtube-nocookie.com |
| www.youtube-nocookie.com |
| youtubekids.com |
| www.youtubekids.com |
| youtube.googleapis.com |
| accounts.youtube.com |
| i.ytimg.com |

---

## License

MIT License - see [LICENSE](LICENSE) for details.
