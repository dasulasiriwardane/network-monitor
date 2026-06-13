from flask import Flask, render_template, jsonify
import psutil
import subprocess
import time

app = Flask(__name__)

def get_device_uptime():
    try:
        boot_time_timestamp = psutil.boot_time()
        uptime_seconds = time.time() - boot_time_timestamp
        hours = int(uptime_seconds // 3600)
        minutes = int((uptime_seconds % 3600) // 60)
        return f"{hours}h {minutes}m" if hours > 0 else f"{minutes}m"
    except Exception:
        return "Unknown"

def get_network_traffic():
    try:
        # Get total bytes sent and received since boot
        io_counters = psutil.net_io_counters()
        bytes_sent = io_counters.bytes_sent
        bytes_recv = io_counters.bytes_recv
        
        # Convert bytes to Megabytes (MB) for easy reading
        mb_sent = bytes_sent / (1024 * 1024)
        mb_recv = bytes_recv / (1024 * 1024)
        
        # If it gets past 1024 MB, show it in Gigabytes (GB)
        sent_str = f"{mb_sent / 1024:.1f} GB" if mb_sent > 1024 else f"{mb_sent:.1f} MB"
        recv_str = f"{mb_recv / 1024:.1f} GB" if mb_recv > 1024 else f"{mb_recv:.1f} MB"
        
        return f"↑ {sent_str} | ↓ {recv_str}"
    except Exception:
        return "Error"

def get_network_stats():
    try:
        output = subprocess.check_output(["ping", "-c", "3", "-t", "3", "8.8.8.8"]).decode("utf-8")
        latency = "Timeout"
        packet_loss = "0%"
        
        for line in output.split("\n"):
            if "time=" in line:
                latency = line.split("time=")[1].split(" ")[0] + " ms"
            if "packet loss" in line:
                packet_loss = line.split("% packet loss")[0].split(",")[-1].strip() + "%"
                
        return latency, packet_loss
    except Exception:
        return "Error", "100%"

@app.route('/')
def home():
    cpu_usage = psutil.cpu_percent(interval=1)
    ram_usage = psutil.virtual_memory().percent
    ping_status, loss_status = get_network_stats()
    uptime_status = get_device_uptime()
    traffic_status = get_network_traffic()
    
    return render_template('index.html', cpu=cpu_usage, ram=ram_usage, ping=ping_status, loss=loss_status, uptime=uptime_status, traffic=traffic_status)

@app.route('/api/metrics')
def api_metrics():
    cpu_usage = psutil.cpu_percent(interval=None)
    ram_usage = psutil.virtual_memory().percent
    ping_status, loss_status = get_network_stats()
    uptime_status = get_device_uptime()
    traffic_status = get_network_traffic()
    
    return jsonify({
        'cpu': cpu_usage,
        'ram': ram_usage,
        'ping': ping_status,
        'loss': loss_status,
        'uptime': uptime_status,
        'traffic': traffic_status
    })

if __name__ == '__main__':
    app.run(debug=True)
