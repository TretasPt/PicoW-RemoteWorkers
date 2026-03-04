import asyncio
from logger import safe_print
# async def run():
#     for i in range(5):
#         print("services running...")
#         await asyncio.sleep(0.4)

async def web_server():
    while True:
        safe_print("Service: Web server pulse...")
        await asyncio.sleep(4)

async def api_handler():
    while True:
        safe_print("Service: API handler pulse...")
        await asyncio.sleep(6)

# async def run():
#     # Schedule both and wait
#     await asyncio.gather(web_server(), api_handler())

async def run():
    # 1. Schedule tasks (these start running in the background)
    task1 = asyncio.create_task(api_handler())
    task2 = asyncio.create_task(web_server())

    safe_print("Service Manager: All sub-tasks started.")

    # 2. Keep the manager alive
    # Without a loop here, the 'run' function would finish and 
    # the background tasks would be destroyed.
    while True:
        # This is where you could add logic to check if 
        # task1.done() is True and restart it if it crashed.
        await asyncio.sleep(10)