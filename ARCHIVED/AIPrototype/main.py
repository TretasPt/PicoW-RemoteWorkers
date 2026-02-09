import machine
import sys
import time
import _thread
import uasyncio as asyncio
import network
import config
from worker import RelayWorker
from services import WebServer, dns_server

# 1. Safety Check
safety = machine.Pin(config.SAFETY_PIN, machine.Pin.IN, machine.Pin.PULL_UP)
time.sleep_ms(100)
wrk = None

def irq_clear(_):
  pass

def quitCleanup(_=None):
    print("Dev Mode: Halted.")
    print(bool(wrk))
    if wrk:
        wrk.stop_worker()
    safety.irq(irq_clear)
    print(3)
    time.sleep_ms(1000)
    print(2)
    time.sleep_ms(1000)
    print(1)
    time.sleep_ms(1000)
    print("Reset...")
    time.sleep_ms(1000)
    sys.exit()
safety.irq(quitCleanup)

if safety.value() == 1:
    quitCleanup()

# 2. Setup AP
ap = network.WLAN(network.AP_IF)
ap.config(essid=config.AP_SSID, password=config.AP_PASS)
ap.active(True)
print("WiFi Active at:", ap.ifconfig()[0])

# 3. Initialize Worker on Core 1
wrk = RelayWorker(config.RELAY_PIN)
_thread.start_new_thread(wrk.run, ())

# 4. Initialize Web Server on Core 0
srv = WebServer(wrk)

async def main_loop():
    asyncio.create_task(dns_server())
    server = await asyncio.start_server(srv.handle_client, "0.0.0.0", 80)
    print("Services running...")
    while True:
        await asyncio.sleep(1)

try:
    asyncio.run(main_loop())
except KeyboardInterrupt:
    quitCleanup()