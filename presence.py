import json
import subprocess
import time
import platform
import psutil
from pypresence import Presence

CLIENT_ID = "YOUR_APP_ID"

def cpu_temp():
    temps = psutil.sensors_temperatures()
    vals = [e.current for s in temps.values() for e in s if e.current]
    return max(vals) if vals else None

def battery():
    b = psutil.sensors_battery()
    return f"{b.percent}%" if b else "n/a"

def active_window():
    try:
        out = subprocess.run(
            ["mmsg", "get", "focusing-client"],
            capture_output=True, text=True, timeout=2,
        )
        data = json.loads(out.stdout)
        return (data.get("title") or data.get("appid") or "n/a")[:40]
    except Exception:
        return "n/a"

rpc = Presence(CLIENT_ID)
while True:
    try:
        rpc.connect()
        break
    except Exception:
        time.sleep(15)

psutil.cpu_percent()

while True:
    tmp = cpu_temp()
    name = (
        f"OS: {platform.system()} | "
        f"tmp: {f'{tmp * 9 / 5 + 32:.0f}°F' if tmp else 'n/a'} | "
        f"cpu: {psutil.cpu_percent()}% | "
        f"ram: {psutil.virtual_memory().percent}% | "
        f"in: {active_window()} | "
        f"BAT: {battery()}"
    )
    rpc.update(
        details=name,
        start=int(psutil.boot_time()),
        large_image="tux",
        large_text="Linux",
    )
    time.sleep(15)
