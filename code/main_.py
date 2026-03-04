from services import service
from workers import worker
import asyncio
import _thread

_thread.start_new_thread(worker.run,())
asyncio.run(service.run())
