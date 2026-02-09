# Hardware Pins
# RELAY_PIN = 15
RELAY_PIN = "LED"

SAFETY_PIN = 14

# WiFi Settings
AP_SSID = "Pico-Intervalometer"
AP_PASS = "password123"

ACCEPTED_FILES = ["/404.html","/index.html","/index.js","/index.css","/favicon.ico"]
# HTML Dashboard
HTML_GUI = """<!DOCTYPE html>
<html>
<head>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        body { font-family: sans-serif; text-align: center; background: #1a1a1a; color: white; padding: 20px; }
        .btn { padding: 20px; margin: 10px; width: 80%; font-size: 1.2rem; border: none; border-radius: 8px; cursor: pointer; display: block; margin-left: auto; margin-right: auto; }
        .start { background: #2ecc71; color: white; }
        .stop { background: #e74c3c; color: white; }
        #status { color: #f1c40f; margin: 20px; font-weight: bold; }
    </style>
</head>
<body>
    <h1>Pico Cam</h1>
    <div id="status">Ready</div>
    <button class="btn start" onclick="send('ADD', 500)">Single Shot</button>
    <button class="btn start" onclick="send('ADD', 5000)">5s Long Exposure</button>
    <button class="btn stop" onclick="send('CLEAR', 0)">STOP / CLEAR QUEUE</button>
    <script>
        function send(cmd, ms) {
            document.getElementById('status').innerText = "Sending...";
            fetch('/', {
                method: 'POST',
                body: JSON.stringify({cmd: cmd, payload: {action: 'shutter', ms: ms}})
            }).then(() => {
                document.getElementById('status').innerText = cmd + " sent!";
            });
        }
    </script>
</body>
</html>"""