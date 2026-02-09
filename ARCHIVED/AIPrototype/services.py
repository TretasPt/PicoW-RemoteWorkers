import network
import socket
import uasyncio as asyncio
import json
import gc
import config

async def dns_server():
    """Captive Portal redirector using standard non-blocking socket"""
    udps = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    udps.setblocking(False)
    udps.bind(('0.0.0.0', 53))
    
    print("DNS Server started...")
    
    while True:
        try:
            # Use a simple poll to see if data is ready
            data, addr = udps.recvfrom(1024)
            
            # Standard 'redirect everything to 192.168.4.1' DNS response
            # Transaction ID (2 bytes) + Flags (Standard response, no error)
            packet = data[:2] + b'\x81\x80\x00\x01\x00\x01\x00\x00\x00\x00'
            # Questions section
            packet += data[12:]
            # Answer section (Points to 192.168.4.1)
            packet += b'\xc0\x0c\x00\x01\x00\x01\x00\x00\x00\x3c\x00\x04\xc0\xa8\x04\x01'
            
            udps.sendto(packet, addr)
        except OSError:
            # No data available yet, yield control back to the loop
            await asyncio.sleep_ms(100)
        except Exception as e:
            print("DNS Error:", e)
            await asyncio.sleep_ms(100)

class WebServer:
    def __init__(self, worker):
        self.worker = worker

    def handlePath(self,path:str)->str:
        if path == "/":
            print('redirecting "/" to "/index.html"')
            path = "/index.html"
        output = "HTTP/1.1 "
        if path not in config.ACCEPTED_FILES:
            print('redirecting "'+path+'" to "/404.html"')
            path = "/404.html"
            output += "404 NOT FOUND"
        else:
            output += "200 OK"
        output += "\r\nContent-Type: "

        fileExtension = path.split(".")[-1] if len(path.split("."))>0 else ""
        if fileExtension=="html":
            output += "text/html"
        elif fileExtension=="css":
            output += "text/css"
        elif fileExtension=="js":
            output += "text/javascript"
        else:
            output += "text/html"
        output += '\r\n\r\n'
        try:
            with open("."+path, 'r') as file:
                output += file.read()
        except:
            print('redirecting "'+path+'" to "/404.html"...')
            return self.handlePath("/404.html")
        print('answering to "'+path+'"' )
        return  output

    async def handle_client(self, reader, writer):
        raw_request = await reader.read(1024)
        request = raw_request.decode()
        
        if "POST" in request:
            try:
                body = request.split('\r\n\r\n')[1]
                data = json.loads(body)
                print('handling post with data :\n', data)
                cmd = data.get('cmd')
                
                if cmd == 'CLEAR':
                    # Empty queue AND stop the current shutter pulse
                    self.worker.clear_queue()
                
                elif cmd == 'SKIP':
                    # Just stop the current pulse, but keep the rest of the queue
                    self.worker.abort_current = True
                    
                elif cmd == 'ADD':
                    self.worker.add_to_queue(data['payload'])
                    
                writer.write('HTTP/1.1 200 OK\r\n\r\n{"status":"ok"}')
            except Exception as e:
                print("Server Error:", e)
                writer.write('HTTP/1.1 400 Bad Request\r\n\r\n')
        else:
            # print(request)
            requestedPath = request.split(' ')[1]
            writer.write(self.handlePath(requestedPath))
        
        await writer.drain()
        writer.close()
        await writer.wait_closed()
        gc.collect()