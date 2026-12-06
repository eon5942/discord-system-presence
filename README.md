# discord-system-presence

Show live system stats as your Discord activity. Built for the [Mango](https://github.com/mangowm/mango) Wayland compositor.

## What it shows

```
Playing ...  OS: Linux | tmp: 122°F | cpu: 12% | ram: 47% | in: Firefox | BAT: 82%
```
- **Activity name** — OS, CPU temp (°F), CPU %, RAM %, focused app, battery %
- **Logo** — Tux
- **Elapsed timer** — counts up from boot time (your system uptime)

## Requirements

- Linux with the [Mango](https://github.com/mangowm/mango) compositor (for the focused-app line)
- Python 3 and the Discord desktop client running
- `pypresence` and `psutil`:
  ```
  pip install pypresence psutil
  ```

## Setup

1. Create an app at <https://discord.com/developers/applications> and copy the **Application ID**.
2. Paste it into `presence.py`:
   ```python
   CLIENT_ID = "123456789012345678"
   ```
3. In that same Discord app, go to **Rich Presence > Art Assets** and upload a Tux image named `tux` (the key must match `large_image`).
4. Run with Discord open:
   ```
   python3 presence.py
   ```

## Autostart

Add to `~/.config/mango/config.conf`:

```
exec_once=python3 /path/to/presence.py
```

`exec_once` runs it once when Mango starts. The script retries connecting every 15s, so it's fine if Discord opens after login.

## Notes

- The focused-app line uses `mmsg get focusing-client`, so it needs Mango (run from a terminal it spawned).
- Discord rate-limits activity updates to ~1 per 15 seconds, so stats aren't per-second.
- CPU temp and battery show `n/a` when the sensor isn't present (e.g. desktops).
- The logo won't show until you upload an asset with the exact key `tux`.
