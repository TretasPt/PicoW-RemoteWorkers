import asyncio
from machine import Pin
from logger import safe_print
# import time

# def run():
#     for i in range(10):
#         print("Workers running...")
#         led.toggle()
#         time.sleep(0.5)


led = Pin("LED", Pin.OUT)

async def task_one():
    while True:
        safe_print("Worker Task 1: Toggling LED")
        led.toggle()
        await asyncio.sleep(5)

async def task_two():
    while True:
        safe_print("Worker Task 2: Monitoring Sensors")
        await asyncio.sleep(7)

def run():
    loop = asyncio.new_event_loop()
    loop.create_task(task_one())
    loop.create_task(task_two())
    loop.run_forever()