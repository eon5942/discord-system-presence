# discord-system-presence

Discord Rich Presence showing live system stats, tuned for the Mango Wayland compositor.

Shows: OS, CPU temp (°F), CPU %, RAM %, focused app, battery %.

## Setup

1. Install deps:
   ```
   pip install pypresence psutil
   ```
2. Create an app at https://discord.com/developers/applications and copy the **Application ID**.
3. Paste it into `presence.py`: `CLIENT_ID = "123456789012345678"`.
4. Run with Discord open:
   ```
   python presence.py
   ```

Notes:
- Focused app uses `mmsg get focusing-client`, so it requires the Mango compositor (run from a terminal it spawned).
- Discord rate-limits activity updates to ~1 per 15 seconds.
