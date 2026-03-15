import qrcode
import socket

hostname = socket.gethostname()
ip = socket.gethostbyname(hostname)

url = f"http://{ip}:5000"

img = qrcode.make(url)

img.save("static/server_qr.png")

print("QR Code generated:", url)