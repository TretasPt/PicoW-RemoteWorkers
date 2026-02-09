import _thread
import machine
import time

class RelayWorker:
    def __init__(self, pin_no):
        self.relay = machine.Pin(pin_no, machine.Pin.OUT)
        self.queue = []
        self.lock = _thread.allocate_lock()
        self.abort_current = False
        self.running = True

    def stop_worker(self):
        print("Flagging worker to stop.")
        self.running = False

    def add_to_queue(self, item):
        with self.lock:
            self.queue.append(item)

    def clear_queue(self):
        with self.lock:
            self.queue.clear()
        # This is the "Kill Switch" for the active pulse
        self.abort_current = True 

    def run(self):
        print("Core 1: Relay Worker Started")
        while self.running:

            item = None
            with self.lock:
                if self.queue:
                    item = self.queue.pop(0)
            
            if item:
                self.abort_current = False # Reset flag before starting
                ms = item.get("ms", 500)
                
                self.relay.value(1)
                
                # The "Interruptible Sleep" loop
                end = time.ticks_add(time.ticks_ms(), ms)
                while time.ticks_diff(end, time.ticks_ms()) > 0:
                    if self.abort_current or not self.running: 
                        print("Core 1: Shutter Aborted!")
                        break
                    time.sleep_ms(5)
                
                self.relay.value(0)
            
            time.sleep_ms(20)
        print("Worker process dying...")