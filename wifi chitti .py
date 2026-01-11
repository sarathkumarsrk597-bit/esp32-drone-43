import network
import socket
import time
from motor import car

# --------- MOTOR OBJECT ----------
bot = car()

# --------- WIFI DETAILS ----------
SSID = "YOUR_WIFI_NAME"
PASSWORD = "YOUR_WIFI_PASSWORD"

# --------- WIFI CONNECT ----------
wifi = network.WLAN(network.STA_IF)
wifi.active(True)
wifi.connect(SSID, PASSWORD)

print("Connecting to WiFi...")
while not wifi.isconnected():
    time.sleep(1)

ip = wifi.ifconfig()[0]
print("WiFi connected")
print("Bot IP:", ip)

# --------- SIMPLE WEB SERVER ----------
addr = socket.getaddrinfo("0.0.0.0", 80)[0][-1]
s = socket.socket()
s.bind(addr)
s.listen(1)

print("Web server running...")

# --------- MAIN LOOP ----------
while True:
    cl, addr = s.accept()
    request = cl.recv(1024).decode()
    print("Request:", request)

    # --------- COMMAND CHECK ----------
    if "/forward" in request:
        bot.forward()
    elif "/backward" in request:
        bot.backward()
    elif "/left" in request:
        bot.drift_left()
    elif "/right" in request:
        bot.drift_right()
    elif "/stop" in request:
        bot.stop()

    # --------- WEB PAGE ----------
    response = """\
HTTP/1.1 200 OK

<html>
<head>
<title>WiFi Robot</title>
<style>
button {width:120px; height:60px; font-size:20px; margin:5px;}
</style>
</head>
<body>
<h2>WiFi Robot Control</h2>

<a href="/forward"><button>Forward</button></a><br>
<a href="/left"><button>Left</button></a>
<a href="/stop"><button>Stop</button></a>
<a href="/right"><button>Right</button></a><br>
<a href="/backward"><button>Backward</button></a>

</body>
</html>
"""

    cl.send(response)
    cl.close()
