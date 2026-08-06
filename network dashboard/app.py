from flask import Flask, render_template, jsonify
import psutil
import socket
from scapy.all import ARP, Ether, srp
import sqlite3

app = Flask(__name__)

prev_sent = psutil.net_io_counters().bytes_sent
prev_recv = psutil.net_io_counters().bytes_recv


# 🔹 Initialize Database
def init_db():
    conn = sqlite3.connect("network.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS traffic (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ip TEXT,
        upload REAL,
        download REAL,
        alert TEXT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()


init_db()


# 🔹 Get network speed
def get_speed():
    global prev_sent, prev_recv

    current = psutil.net_io_counters()
    sent = current.bytes_sent
    recv = current.bytes_recv

    upload = (sent - prev_sent) / 1024
    download = (recv - prev_recv) / 1024

    prev_sent = sent
    prev_recv = recv

    return round(upload, 2), round(download, 2)


# 🔹 Get IP and hostname
def get_ip():
    hostname = socket.gethostname()
    ip = socket.gethostbyname(hostname)
    return hostname, ip


# 🔹 Device Scanner (SAFE VERSION)
def scan_network():
    devices = []

    try:
        arp = ARP(pdst="10.52.55.0/24")
        ether = Ether(dst="ff:ff:ff:ff:ff:ff")
        packet = ether / arp

        result = srp(packet, timeout=2, verbose=0)[0]

        for sent, received in result:
            devices.append({
                "ip": received.psrc,
                "mac": received.hwsrc
            })

    except Exception as e:
        print("Error in scanning:", e)

        # 🔹 Fallback demo data (if Npcap not installed)
        devices = [
            {"ip": "192.168.1.1", "mac": "aa:bb:cc:dd"},
            {"ip": "192.168.1.5", "mac": "11:22:33:44"}
        ]

    return devices


# 🔹 Home page
@app.route('/')
def index():
    return render_template('index.html')


# 🔹 Data API
@app.route('/data')
def data():
    up, down = get_speed()
    hostname, ip = get_ip()

    alert = "Normal"
    if down > 200:
        alert = "⚠ High Traffic Detected!"

    conn = sqlite3.connect("network.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO traffic (ip, upload, download, alert)
    VALUES (?, ?, ?, ?)
    """, (ip, up, down, alert))

    conn.commit()
    conn.close()

    return jsonify({
        "upload": up,
        "download": down,
        "ip": ip,
        "hostname": hostname,
        "alert": alert
    })


# 🔹 Device API
@app.route('/devices')
def devices():
    data = scan_network()

    print("\nDetected Devices:")
    for d in data:
        print(d)

    return jsonify(data)


# 🔥 START APP (VERY IMPORTANT)
if __name__ == "__main__":
    print("Starting Flask Server...")
    app.run(debug=True)